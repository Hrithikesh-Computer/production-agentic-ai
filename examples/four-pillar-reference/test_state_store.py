from __future__ import annotations

import pytest

from state_store import (
    ApprovalAlreadyDecidedError,
    IdempotencyConflictError,
    StateStore,
)


def approved_store(tmp_path):
    store = StateStore(tmp_path / "state.sqlite3")
    approval_id = store.create_approval(
        "crm:update:status",
        {"account_id": "synthetic-1", "status": "reviewed"},
        requester="demo-agent",
    )
    store.decide_approval(
        approval_id,
        reviewer="reviewer@example.test",
        decision="approved",
        reason="Synthetic test approval",
    )
    return store, approval_id


def test_approval_decision_is_single_use_and_audited(tmp_path):
    store, approval_id = approved_store(tmp_path)

    with pytest.raises(ApprovalAlreadyDecidedError):
        store.decide_approval(
            approval_id,
            reviewer="second@example.test",
            decision="rejected",
            reason="Conflicting decision",
        )

    assert [event["event_type"] for event in store.audit_events(approval_id)] == [
        "approval.requested",
        "approval.approved",
    ]


def test_execution_is_idempotent_and_survives_store_reopen(tmp_path):
    store, approval_id = approved_store(tmp_path)
    payload = {"account_id": "synthetic-1", "status": "reviewed"}

    first = store.execute_once(
        approval_id=approval_id,
        idempotency_key="request-001",
        payload=payload,
        authority_allowed=True,
    )
    reopened = StateStore(tmp_path / "state.sqlite3")
    replay = reopened.execute_once(
        approval_id=approval_id,
        idempotency_key="request-001",
        payload=payload,
        authority_allowed=True,
    )

    assert first["idempotent_replay"] is False
    assert replay["idempotent_replay"] is True
    assert replay["mutation"] == payload


def test_idempotency_key_cannot_be_reused_for_different_payload(tmp_path):
    store, approval_id = approved_store(tmp_path)
    store.execute_once(
        approval_id=approval_id,
        idempotency_key="request-002",
        payload={"account_id": "synthetic-1", "status": "reviewed"},
        authority_allowed=True,
    )

    with pytest.raises(IdempotencyConflictError):
        store.execute_once(
            approval_id=approval_id,
            idempotency_key="request-002",
            payload={"account_id": "synthetic-1", "status": "closed"},
            authority_allowed=True,
        )


def test_replay_rechecks_current_authority(tmp_path):
    store, approval_id = approved_store(tmp_path)
    payload = {"account_id": "synthetic-1", "status": "reviewed"}
    store.execute_once(
        approval_id=approval_id,
        idempotency_key="request-003",
        payload=payload,
        authority_allowed=True,
    )

    with pytest.raises(PermissionError, match="authority check denied"):
        store.execute_once(
            approval_id=approval_id,
            idempotency_key="request-003",
            payload=payload,
            authority_allowed=False,
        )

    assert [event["event_type"] for event in store.audit_events(approval_id)][-1] == (
        "execution.denied"
    )
