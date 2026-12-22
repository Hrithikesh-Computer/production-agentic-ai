"""Request-bound, one-shot execution boundary for the authority reference model.

This module is an in-process teaching reference. It is not a distributed lock,
durable replay store, cryptographic identity system, or transactional executor.
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from hashlib import sha256
from threading import RLock
from typing import Any, Callable, Mapping
from uuid import uuid4

from authority_policy import Decision


def canonical_request_digest(request: Mapping[str, Any]) -> str:
    """Hash a JSON-compatible request using deterministic serialization."""
    try:
        encoded = json.dumps(
            request,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise ValueError("request must be finite JSON-compatible data") from exc
    return sha256(encoded).hexdigest()


@dataclass(frozen=True)
class ExecutionApproval:
    approval_id: str
    principal: str
    request_digest: str
    policy_version: str
    evidence_digest: str
    issued_at: int
    expires_at: int


@dataclass(frozen=True)
class ExecutionResult:
    decision: Decision
    executed: bool
    approval_id: str | None = None
    result: Any = None


class ExecutionGate:
    """In-process gate that consumes approvals before invoking a callback.

    A denied/referred request never invokes the callback. A successful
    authorization consumes the approval before callback invocation, providing
    at-most-once *attempt* semantics within this process. If the callback raises,
    the approval remains consumed. Durable exactly-once effects require an
    idempotent downstream operation and transactional persistence.
    """

    def __init__(self) -> None:
        self._lock = RLock()
        self._consumed: set[str] = set()

    def issue(
        self,
        *,
        decision: Decision,
        principal: str,
        request: Mapping[str, Any],
        policy_version: str,
        evidence_digest: str,
        issued_at: int,
        ttl: int,
    ) -> ExecutionApproval | Decision:
        if decision.effect != "allow":
            return decision
        for name, value in (
            ("principal", principal),
            ("policy_version", policy_version),
            ("evidence_digest", evidence_digest),
        ):
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be non-empty")
        if isinstance(issued_at, bool) or not isinstance(issued_at, int):
            raise TypeError("issued_at must be an integer")
        if isinstance(ttl, bool) or not isinstance(ttl, int) or ttl <= 0:
            raise ValueError("ttl must be a positive integer")
        return ExecutionApproval(
            approval_id=str(uuid4()),
            principal=principal,
            request_digest=canonical_request_digest(request),
            policy_version=policy_version,
            evidence_digest=evidence_digest,
            issued_at=issued_at,
            expires_at=issued_at + ttl,
        )

    def execute(
        self,
        *,
        approval: ExecutionApproval,
        principal: str,
        request: Mapping[str, Any],
        policy_version: str,
        evidence_digest: str,
        at: int,
        revalidate: Callable[[], Decision],
        operation: Callable[[], Any],
    ) -> ExecutionResult:
        """Revalidate and invoke operation only for a matching current ALLOW."""
        if isinstance(at, bool) or not isinstance(at, int):
            raise TypeError("at must be an integer")
        with self._lock:
            if approval.approval_id in self._consumed:
                return ExecutionResult(
                    Decision("deny", "approval already consumed"),
                    False,
                    approval.approval_id,
                )
            if approval.principal != principal:
                return ExecutionResult(
                    Decision("deny", "approval principal mismatch"),
                    False,
                    approval.approval_id,
                )
            if approval.request_digest != canonical_request_digest(request):
                return ExecutionResult(
                    Decision("deny", "request digest mismatch"),
                    False,
                    approval.approval_id,
                )
            if approval.policy_version != policy_version:
                return ExecutionResult(
                    Decision("deny", "policy version mismatch"),
                    False,
                    approval.approval_id,
                )
            if approval.evidence_digest != evidence_digest:
                return ExecutionResult(
                    Decision("deny", "evidence digest mismatch"),
                    False,
                    approval.approval_id,
                )
            if at < approval.issued_at or at >= approval.expires_at:
                return ExecutionResult(
                    Decision("deny", "approval outside validity interval"),
                    False,
                    approval.approval_id,
                )

            current = revalidate()
            if current.effect != "allow":
                return ExecutionResult(current, False, approval.approval_id)

            # Consume before calling external code: failures do not permit replay.
            self._consumed.add(approval.approval_id)
            result = operation()
            return ExecutionResult(current, True, approval.approval_id, result)
