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


def test_expired_approval_cannot_be_decided(tmp_path):
    import time

    store = StateStore(tmp_path / "expired.sqlite3")
    approval_id = store.create_approval(
        "crm:update:status",
        {"account_id": "synthetic-expired", "status": "reviewed"},
        requester="demo-agent",
        ttl_seconds=1,
    )
    time.sleep(1.05)
    with pytest.raises(ApprovalAlreadyDecidedError, match="approval expired"):
        store.decide_approval(
            approval_id,
            reviewer="reviewer@example.test",
            decision="approved",
            reason="Too late",
        )
    assert store.get_approval(approval_id)["status"] == "rejected"


def test_policy_version_change_invalidates_approval(tmp_path):
    store = StateStore(tmp_path / "policy.sqlite3")
    approval_id = store.create_approval(
        "crm:update:status",
        {"account_id": "synthetic-policy", "status": "reviewed"},
        requester="demo-agent",
        policy_version="policy-2026-01",
    )
    store.decide_approval(
        approval_id,
        reviewer="reviewer@example.test",
        decision="approved",
        reason="Approved under current policy",
    )
    with pytest.raises(PermissionError, match="policy version is stale"):
        store.execute_once(
            approval_id=approval_id,
            idempotency_key="policy-stale",
            payload={"account_id": "synthetic-policy", "status": "reviewed"},
            authority_allowed=True,
            current_policy_version="policy-2026-02",
        )


def test_execution_writes_transactional_outbox_and_dispatch_is_idempotent(tmp_path):
    store, approval_id = approved_store(tmp_path)
    store.execute_once(
        approval_id=approval_id,
        idempotency_key="outbox-001",
        payload={"account_id": "synthetic-1", "status": "reviewed"},
        authority_allowed=True,
    )
    events = store.pending_outbox_events()
    assert len(events) == 1
    assert events[0]["event_type"] == "synthetic.resource.updated"
    store.mark_outbox_dispatched(events[0]["event_id"])
    assert store.pending_outbox_events() == []
    with pytest.raises(ValueError, match="pending outbox event not found"):
        store.mark_outbox_dispatched(events[0]["event_id"])


def test_approved_action_expiry_revokes_execution(tmp_path):
    import time

    store = StateStore(tmp_path / "approved-expiry.sqlite3")
    approval_id = store.create_approval(
        "crm:update:status",
        {"account_id": "synthetic-expired", "status": "reviewed"},
        requester="demo-agent",
        ttl_seconds=1,
    )
    store.decide_approval(
        approval_id,
        reviewer="reviewer@example.test",
        decision="approved",
        reason="Approved, but short-lived",
    )
    time.sleep(1.05)
    with pytest.raises(PermissionError, match="approval expired"):
        store.execute_once(
            approval_id=approval_id,
            idempotency_key="expired-execution",
            payload={"account_id": "synthetic-expired", "status": "reviewed"},
            authority_allowed=True,
        )
    assert store.get_approval(approval_id)["status"] == "rejected"


def test_pending_approval_listing_expires_stale_records(tmp_path):
    store = StateStore(tmp_path / "pending-expiry.sqlite3")
    approval_id = store.create_approval(
        "crm:update:status",
        {"account_id": "synthetic-expired", "status": "reviewed"},
        requester="demo-agent",
        ttl_seconds=1,
    )
    time.sleep(1.05)
    assert store.pending_approvals() == []
    assert store.get_approval(approval_id)["status"] == "rejected"


def test_outbox_failed_event_can_be_retried(tmp_path):
    store, approval_id = approved_store(tmp_path)
    store.execute_once(
        approval_id=approval_id,
        idempotency_key="outbox-retry",
        payload={"account_id": "synthetic-1", "status": "reviewed"},
        authority_allowed=True,
    )
    event = store.pending_outbox_events()[0]
    store.mark_outbox_failed(event["event_id"], "temporary downstream error")
    assert store.pending_outbox_events() == []
    store.retry_outbox_event(event["event_id"])
    assert len(store.pending_outbox_events()) == 1
