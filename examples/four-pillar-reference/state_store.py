# ruff: noqa: E501
"""SQLite persistence for approvals, audit events, and idempotent demo actions.

The store is a local reference implementation. A single SQLite database is the
transaction boundary; external side effects must use an outbox/consumer pattern.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
import time
import uuid
from pathlib import Path
from typing import Any


class IdempotencyConflictError(ValueError):
    """An idempotency key was reused with a different request payload."""


class ApprovalNotFoundError(LookupError):
    pass


class ApprovalAlreadyDecidedError(ValueError):
    pass


class StateStore:
    def __init__(self, path: str | Path = "demo-state.sqlite3") -> None:
        self.path = str(path)
        if self.path != ":memory:":
            Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as db:
            db.executescript(
                """
                PRAGMA journal_mode=WAL;
                CREATE TABLE IF NOT EXISTS approvals (
                    approval_id TEXT PRIMARY KEY,
                    action TEXT NOT NULL,
                    payload_json TEXT NOT NULL,
                    status TEXT NOT NULL CHECK(status IN ('pending','approved','rejected')),
                    reviewer TEXT,
                    reason TEXT,
                    created_at REAL NOT NULL,
                    decided_at REAL,
                    expires_at REAL NOT NULL DEFAULT 0,
                    policy_version TEXT NOT NULL DEFAULT 'v1'
                );
                CREATE TABLE IF NOT EXISTS outbox_events (event_id TEXT PRIMARY KEY, idempotency_key TEXT NOT NULL UNIQUE, event_type TEXT NOT NULL, payload_json TEXT NOT NULL, status TEXT NOT NULL CHECK(status IN ('pending','dispatched','failed')), attempts INTEGER NOT NULL DEFAULT 0, created_at REAL NOT NULL, dispatched_at REAL, last_error TEXT);
                CREATE INDEX IF NOT EXISTS idx_outbox_pending ON outbox_events(status, created_at);
                CREATE TABLE IF NOT EXISTS audit_events (
                    event_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    event_type TEXT NOT NULL,
                    subject_id TEXT NOT NULL,
                    actor TEXT NOT NULL,
                    details_json TEXT NOT NULL,
                    occurred_at REAL NOT NULL
                );
                CREATE TABLE IF NOT EXISTS executions (
                    idempotency_key TEXT PRIMARY KEY,
                    payload_hash TEXT NOT NULL,
                    status TEXT NOT NULL CHECK(status IN ('completed')),
                    result_json TEXT NOT NULL,
                    created_at REAL NOT NULL
                );
                CREATE TABLE IF NOT EXISTS synthetic_resources (
                    resource_id TEXT PRIMARY KEY,
                    status TEXT NOT NULL,
                    updated_at REAL NOT NULL
                );
                """
            )
            columns = {row['name'] for row in db.execute('PRAGMA table_info(approvals)')}
            if 'expires_at' not in columns:
                db.execute('ALTER TABLE approvals ADD COLUMN expires_at REAL NOT NULL DEFAULT 0')
            if 'policy_version' not in columns:
                db.execute("ALTER TABLE approvals ADD COLUMN policy_version TEXT NOT NULL DEFAULT 'v1'")
            db.execute('UPDATE approvals SET expires_at=created_at+900 WHERE expires_at=0')

    def _connect(self) -> sqlite3.Connection:
        db = sqlite3.connect(self.path, timeout=10, isolation_level=None)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys=ON")
        db.execute("PRAGMA busy_timeout=10000")
        return db

    @staticmethod
    def _json(value: Any) -> str:
        return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)

    def _audit(
        self, db: sqlite3.Connection, event_type: str, subject_id: str,
        actor: str, details: dict[str, Any]
    ) -> None:
        db.execute(
            "INSERT INTO audit_events(event_type,subject_id,actor,details_json,occurred_at) "
            "VALUES(?,?,?,?,?)",
            (event_type, subject_id, actor, self._json(details), time.time()),
        )

    def create_approval(self, action: str, payload: dict[str, Any], requester: str, *, ttl_seconds: int = 900, policy_version: str = 'v1') -> str:
        if not action.strip() or not requester.strip():
            raise ValueError('action and requester must be non-empty')
        if not 1 <= ttl_seconds <= 86400:
            raise ValueError('ttl_seconds must be between 1 and 86400')
        if not policy_version.strip():
            raise ValueError('policy_version must be non-empty')
        approval_id = str(uuid.uuid4())
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            db.execute(
                "INSERT INTO approvals(approval_id,action,payload_json,status,reviewer,reason,created_at,decided_at,expires_at,policy_version) VALUES(?,?,?,'pending',NULL,NULL,?,NULL,?,?)",
                (approval_id, action, self._json(payload), time.time(), time.time() + ttl_seconds, policy_version),
            )
            self._audit(db, "approval.requested", approval_id, requester, {"action": action})
            db.commit()
        return approval_id

    def decide_approval(
        self, approval_id: str, *, reviewer: str, decision: str, reason: str
    ) -> dict[str, Any]:
        if not reviewer.strip() or not reason.strip():
            raise ValueError("reviewer identity and decision reason are required")
        if decision not in {"approved", "rejected"}:
            raise ValueError("decision must be approved or rejected")
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute(
                "SELECT * FROM approvals WHERE approval_id=?", (approval_id,)
            ).fetchone()
            if row is None:
                db.rollback()
                raise ApprovalNotFoundError(approval_id)
            if row["status"] != "pending":
                db.rollback()
                raise ApprovalAlreadyDecidedError(approval_id)
            decided_at = time.time()
            if decided_at >= row["expires_at"]:
                db.execute("UPDATE approvals SET status='rejected',reviewer='system:expiry',reason='approval expired',decided_at=? WHERE approval_id=? AND status='pending'", (decided_at, approval_id))
                self._audit(db, "approval.expired", approval_id, "system:expiry", {"action": row["action"]})
                db.commit()
                raise ApprovalAlreadyDecidedError("approval expired: " + approval_id)
            db.execute(
                "UPDATE approvals SET status=?,reviewer=?,reason=?,decided_at=? "
                "WHERE approval_id=? AND status='pending'",
                (decision, reviewer, reason, decided_at, approval_id),
            )
            self._audit(
                db, "approval." + decision, approval_id, reviewer,
                {"reason": reason, "action": row["action"]},
            )
            db.commit()
        return self.get_approval(approval_id)

    def get_approval(self, approval_id: str) -> dict[str, Any]:
        with self._connect() as db:
            row = db.execute(
                "SELECT * FROM approvals WHERE approval_id=?", (approval_id,)
            ).fetchone()
        if row is None:
            raise ApprovalNotFoundError(approval_id)
        result = dict(row)
        result["payload"] = json.loads(result.pop("payload_json"))
        return result

    def pending_approvals(self) -> list[dict[str, Any]]:
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            now = time.time()
            expired = db.execute(
                "SELECT approval_id,action FROM approvals WHERE status='pending' AND expires_at<=?",
                (now,),
            ).fetchall()
            for item in expired:
                db.execute(
                    "UPDATE approvals SET status='rejected',reviewer='system:expiry',reason='approval expired',decided_at=? WHERE approval_id=? AND status='pending'",
                    (now, item["approval_id"]),
                )
                self._audit(db, "approval.expired", item["approval_id"], "system:expiry", {"action": item["action"]})
            rows = db.execute(
                "SELECT approval_id,action,status,created_at FROM approvals "
                "WHERE status='pending' AND expires_at>? ORDER BY created_at",
                (now,),
            ).fetchall()
            db.commit()
        return [dict(row) for row in rows]

    def execute_once(
        self, *, approval_id: str, idempotency_key: str, payload: dict[str, Any],
        authority_allowed: bool, current_policy_version: str = 'v1'
    ) -> dict[str, Any]:
        if not idempotency_key.strip():
            raise ValueError("idempotency_key must be non-empty")
        payload_json = self._json(payload)
        payload_hash = hashlib.sha256(payload_json.encode("utf-8")).hexdigest()
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            approval = db.execute(
                "SELECT status,reviewer,action,expires_at,policy_version FROM approvals WHERE approval_id=?",
                (approval_id,),
            ).fetchone()
            if approval is None:
                db.rollback()
                raise ApprovalNotFoundError(approval_id)
            if approval["status"] != "approved" or not approval["reviewer"]:
                db.rollback()
                raise PermissionError("a recorded human approval is required")
            if time.time() >= approval["expires_at"]:
                db.execute("UPDATE approvals SET status='rejected',reviewer='system:expiry',reason='approval expired',decided_at=? WHERE approval_id=? AND status='approved'", (time.time(), approval_id))
                self._audit(db, "approval.expired", approval_id, "system:expiry", {"action": approval["action"]})
                self._audit(db, "execution.denied", approval_id, "policy", {"reason": "approval expired"})
                db.commit()
                raise PermissionError("approval expired; a new approval is required")
            if current_policy_version != approval["policy_version"]:
                self._audit(db, "execution.denied", approval_id, "policy", {"reason": "policy version changed"})
                db.commit()
                raise PermissionError("approval policy version is stale")
            if not authority_allowed:
                self._audit(
                    db, "execution.denied", approval_id, "policy",
                    {"reason": "authority recheck denied"},
                )
                db.commit()
                raise PermissionError("current authority check denied execution")

            existing = db.execute(
                "SELECT payload_hash,result_json FROM executions WHERE idempotency_key=?",
                (idempotency_key,),
            ).fetchone()
            if existing is not None:
                previous = json.loads(existing["result_json"])
                if existing["payload_hash"] != payload_hash:
                    db.rollback()
                    raise IdempotencyConflictError(
                        "idempotency key reused with different payload"
                    )
                if previous["approval_id"] != approval_id:
                    db.rollback()
                    raise IdempotencyConflictError(
                        "idempotency key belongs to a different approval"
                    )
                db.commit()
                return {**previous, "idempotent_replay": True}
            db.execute(
                "INSERT INTO synthetic_resources(resource_id,status,updated_at) VALUES(?,?,?) "
                "ON CONFLICT(resource_id) DO UPDATE SET status=excluded.status,updated_at=excluded.updated_at",
                (payload["account_id"], payload["status"], time.time()),
            )
            result = {
                "approval_id": approval_id,
                "reviewer": approval["reviewer"],
                "action": approval["action"],
                "mutation": payload,
                "idempotent_replay": False,
            }
            db.execute(
                "INSERT INTO executions VALUES(?,?,'completed',?,?)",
                (idempotency_key, payload_hash, self._json(result), time.time()),
            )
            db.execute("INSERT INTO outbox_events(event_id,idempotency_key,event_type,payload_json,status,attempts,created_at) VALUES(?,?,?,?,'pending',0,?)", (str(uuid.uuid4()), idempotency_key, 'synthetic.resource.updated', self._json({'approval_id': approval_id, 'mutation': payload}), time.time()))
            self._audit(
                db, "execution.completed", approval_id, approval["reviewer"],
                {"idempotency_key": idempotency_key, "payload_hash": payload_hash},
            )
            db.commit()
            return result

    def pending_outbox_events(self, limit: int = 100) -> list[dict[str, Any]]:
        if not 1 <= limit <= 1000:
            raise ValueError('limit must be between 1 and 1000')
        with self._connect() as db:
            rows = db.execute("SELECT * FROM outbox_events WHERE status='pending' ORDER BY created_at LIMIT ?", (limit,)).fetchall()
        return [{**dict(row), 'payload': json.loads(row['payload_json'])} for row in rows]

    def mark_outbox_dispatched(self, event_id: str) -> None:
        with self._connect() as db:
            db.execute('BEGIN IMMEDIATE')
            cur = db.execute("UPDATE outbox_events SET status='dispatched',dispatched_at=?,attempts=attempts+1,last_error=NULL WHERE event_id=? AND status='pending'", (time.time(), event_id))
            if cur.rowcount != 1:
                db.rollback()
                raise ValueError('pending outbox event not found')
            db.commit()

    def mark_outbox_failed(self, event_id: str, error: str) -> None:
        with self._connect() as db:
            db.execute('BEGIN IMMEDIATE')
            cur = db.execute("UPDATE outbox_events SET status='failed',attempts=attempts+1,last_error=? WHERE event_id=? AND status='pending'", (error[:500], event_id))
            if cur.rowcount != 1:
                db.rollback()
                raise ValueError('pending outbox event not found')
            db.commit()

    def retry_outbox_event(self, event_id: str) -> None:
        """Requeue a failed event; consumers must still deduplicate delivery."""
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            cursor = db.execute(
                "UPDATE outbox_events SET status='pending',last_error=NULL WHERE event_id=? AND status='failed'",
                (event_id,),
            )
            if cursor.rowcount != 1:
                db.rollback()
                raise ValueError("failed outbox event not found")
            db.commit()

    def audit_events(self, subject_id: str | None = None) -> list[dict[str, Any]]:
        query = "SELECT * FROM audit_events"
        args: tuple[Any, ...] = ()
        if subject_id is not None:
            query += " WHERE subject_id=?"
            args = (subject_id,)
        query += " ORDER BY event_id"
        with self._connect() as db:
            rows = db.execute(query, args).fetchall()
        result = []
        for row in rows:
            item = dict(row)
            item["details"] = json.loads(item.pop("details_json"))
            result.append(item)
        return result
