from __future__ import annotations

import pytest
from approvals_store import Approval, ApprovalsStore
from audit_store import AuditStore
from authority_policy import AggregationConstraint, Grant, PolicyRule
from crm_store import CRMStore
from execution_service import CRMExecutionService
from identity_provider import Identity, LocalIdentityProvider
from policy_snapshot import policy_hash

ACTION = "write:accounts"
REQUESTER_SCOPE = "write:accounts"
REVIEWER_SCOPE = "approve:crm-writes"
REQUESTER = "requester"
REVIEWER = "reviewer"


def _ready_system(
    tmp_path, *, request: pytest.FixtureRequest, expires_at: int = 200
):
    tmp_path.mkdir(parents=True, exist_ok=True)
    at = 150
    constraints = [
        AggregationConstraint(
            frozenset({"write:accounts", "export"}), "restricted pair"
        )
    ]
    rules = [PolicyRule(ACTION, "allow", 10)]
    requester_grant = Grant(REQUESTER, ACTION, 0, 300)
    reviewer_grant = Grant(REVIEWER, ACTION, 0, 300)
    grant_map = {
        (REQUESTER, ACTION): requester_grant,
        (REVIEWER, ACTION): reviewer_grant,
    }
    digest = policy_hash(
        action=ACTION,
        requester_grant=requester_grant,
        reviewer_grant=reviewer_grant,
        rules=rules,
        aggregation_constraints=constraints,
    )
    provider = LocalIdentityProvider(
        [
            Identity(REQUESTER, "tenant-a", frozenset({REQUESTER_SCOPE})),
            Identity(REVIEWER, "tenant-a", frozenset({REVIEWER_SCOPE})),
        ],
        clock=lambda: at,
    )
    approvals = ApprovalsStore(tmp_path / "approvals.sqlite")
    request.addfinalizer(approvals.close)
    crm = CRMStore(tmp_path / "crm.sqlite")
    request.addfinalizer(crm.close)
    audit = AuditStore(tmp_path / "audit.sqlite")
    request.addfinalizer(audit.close)
    crm.seed("CUST-1", "account_owner", "A. Singh", 100)
    approvals.create(
        Approval(
            approval_id="approval-1",
            proposal_id="proposal-1",
            requester_id=REQUESTER,
            reviewer_id=REVIEWER,
            requester_tenant="tenant-a",
            reviewer_tenant="tenant-a",
            customer_id="CUST-1",
            field_name="account_owner",
            proposed_value="M. Chen",
            previous_value="A. Singh",
            record_version=1,
            policy_hash=digest,
            created_at=100,
            expires_at=expires_at,
            approved_at=120,
            state="APPROVED",
        )
    )
    service = CRMExecutionService(
        identities=provider,
        approvals=approvals,
        crm=crm,
        audit=audit,
        rules=rules,
        grants=grant_map,
        aggregation_constraints=constraints,
        clock=lambda: at,
        execution_id_factory=lambda: "execution-1",
        audit_id_factory=lambda: f"audit-{audit.count() + 1}",
    )
    return service, approvals, crm, audit, provider, rules, grant_map, constraints


def _execute(service):
    return service.execute(
        "approval-1",
        requester_id=REQUESTER,
        reviewer_id=REVIEWER,
        action=ACTION,
        requester_scope=REQUESTER_SCOPE,
        reviewer_scope=REVIEWER_SCOPE,
    )


def test_successful_execution_binds_approval_crm_ledger_and_audit(
    tmp_path, request: pytest.FixtureRequest
) -> None:
    service, approvals, crm, audit, *_ = _ready_system(tmp_path, request=request)
    result = _execute(service)

    assert result.status == "completed"
    assert result.reason == "executed"
    approval = approvals.get("approval-1")
    record = crm.get_record("CUST-1")
    assert approval is not None and approval.state == "COMPLETED"
    assert record is not None and record.record_version == 2
    assert len(crm.ledger_rows()) == 1
    events = audit.events_for_approval("approval-1")
    assert len(events) == 2
    success = next(
        event for event in events if event.event_type == "execution_succeeded"
    )
    assert success.execution_id == approval.execution_id
    assert success.crm_record_version == record.record_version


def test_missing_and_pending_approval_do_not_change_any_state(
    tmp_path, request: pytest.FixtureRequest
) -> None:
    service, approvals, crm, audit, *_ = _ready_system(tmp_path, request=request)
    missing = service.execute(
        "missing",
        requester_id=REQUESTER,
        reviewer_id=REVIEWER,
        action=ACTION,
        requester_scope=REQUESTER_SCOPE,
        reviewer_scope=REVIEWER_SCOPE,
    )
    assert missing.status == "missing"
    assert approvals.get("approval-1").state == "APPROVED"
    assert crm.get_record("CUST-1").record_version == 1
    assert audit.count() == 0

    approvals.set_state("approval-1", "PENDING")
    pending = _execute(service)
    assert pending.status == "pending"
    assert approvals.get("approval-1").state == "PENDING"
    assert crm.get_record("CUST-1").record_version == 1
    assert audit.count() == 0


def test_execution_checks_live_scope_and_denial_audit_failure_does_not_change_result(
    tmp_path, request: pytest.FixtureRequest
) -> None:
    service, approvals, crm, audit, provider, *_ = _ready_system(
        tmp_path, request=request
    )
    provider.put(Identity(REQUESTER, "tenant-a", frozenset()))
    audit.fail_next_write = True

    result = _execute(service)

    assert result.status == "invalidated"
    assert result.reason == "scope"
    assert result.audit_error == (
        "audit_store_failure:injected audit-store write failure"
    )
    approval = approvals.get("approval-1")
    assert approval is not None and approval.state == "INVALIDATED"
    assert approval.reason == "scope"
    assert crm.get_record("CUST-1").record_version == 1
    assert audit.count() == 0


def test_execution_does_not_accept_same_principal_from_another_tenant(
    tmp_path, request: pytest.FixtureRequest
):
    service, approvals, crm, audit, *_ = _ready_system(tmp_path, request=request)
    service.identities = LocalIdentityProvider(
        [
            Identity(REQUESTER, "tenant-b", frozenset({REQUESTER_SCOPE})),
            Identity(REVIEWER, "tenant-a", frozenset({REVIEWER_SCOPE})),
        ],
        clock=lambda: 150,
    )

    result = _execute(service)

    assert result.status == "invalidated"
    assert result.reason == "scope"
    assert approvals.get("approval-1").state == "INVALIDATED"
    assert crm.get_record("CUST-1").record_version == 1
    assert crm.ledger_rows() == []
    assert audit.count() == 1


def test_execution_invalidates_expired_stale_and_policy_changed_approvals(
    tmp_path, request: pytest.FixtureRequest
) -> None:
    service, approvals, crm, _audit, *_ = _ready_system(
        tmp_path / "expired", request=request, expires_at=149
    )
    assert _execute(service).reason == "expired"
    assert approvals.get("approval-1").reason == "expired"

    service, approvals, crm, _audit, *_ = _ready_system(
        tmp_path / "stale", request=request
    )
    crm.seed("CUST-1", "other", "x", 100)
    crm.execute_write(
        execution_id="external",
        approval_id="external-approval",
        customer_id="CUST-1",
        field_name="account_owner",
        proposed_value="S. Lee",
        expected_version=1,
        at=140,
        approval_state="COMPLETED",
    )
    assert _execute(service).reason == "stale"
    assert approvals.get("approval-1").reason == "stale"

    service, approvals, *_rest = _ready_system(
        tmp_path / "policy", request=request
    )
    service.rules[:] = [PolicyRule(ACTION, "deny", 10)]
    assert _execute(service).reason == "policy_changed"
    assert approvals.get("approval-1").reason == "policy_changed"


def test_audit_failure_after_crm_write_returns_unresolved_not_success(
    tmp_path, request: pytest.FixtureRequest
) -> None:
    service, approvals, crm, audit, *_ = _ready_system(tmp_path, request=request)
    original_write = audit.write

    def fail_success_event(event):
        if event.event_type == "execution_succeeded":
            raise OSError("injected audit-store write failure")
        original_write(event)

    audit.write = fail_success_event

    result = _execute(service)
    audit.write = original_write

    assert result.status == "unresolved"
    assert result.reason == "audit_pending"
    assert approvals.get("approval-1").state == "AUDIT_PENDING"
    assert crm.get_record("CUST-1").record_version == 2
    assert len(crm.ledger_rows()) == 1
    assert audit.count() == 1


def test_review_audit_failure_keeps_approval_blocked_until_recovery(
    tmp_path, request: pytest.FixtureRequest
) -> None:
    service, approvals, crm, audit, *_ = _ready_system(tmp_path, request=request)
    assert approvals.set_state("approval-1", "PENDING")
    audit.fail_next_write = True

    result = service.review(
        "approval-1",
        reviewer_id=REVIEWER,
        approve=True,
        reviewer_scope=REVIEWER_SCOPE,
    )

    assert result.status == "unresolved"
    approval = approvals.get("approval-1")
    assert approval is not None and approval.state == "AUDIT_PENDING"
    assert audit.count("approval-1") == 0
    assert _execute(service).status == "unresolved"
    assert crm.get_record("CUST-1").record_version == 1

    recovered = service.recover()

    approval = approvals.get("approval-1")
    events = audit.events_for_approval("approval-1")
    assert recovered[0].status == "completed"
    assert approval is not None and approval.state == "APPROVED"
    assert len(events) == 1 and events[0].event_type == "approval_approved"
    assert events[0].event_ts == 150
    assert crm.get_record("CUST-1").record_version == 1

    service.audit_id_factory = iter(("audit-2", "audit-3")).__next__
    assert _execute(service).status == "completed"
    assert approvals.get("approval-1").state == "COMPLETED"


def test_rejection_audit_failure_recovers_rejected_decision(
    tmp_path, request: pytest.FixtureRequest
) -> None:
    service, approvals, crm, audit, *_ = _ready_system(tmp_path, request=request)
    assert approvals.set_state("approval-1", "PENDING")
    audit.fail_next_write = True

    result = service.review(
        "approval-1",
        reviewer_id=REVIEWER,
        approve=False,
        reviewer_scope=REVIEWER_SCOPE,
    )

    assert result.status == "unresolved"
    approval = approvals.get("approval-1")
    assert approval is not None and approval.state == "AUDIT_PENDING"
    assert approval.reviewed_at == 150
    assert approval.approved_at is None

    recovered = service.recover()

    approval = approvals.get("approval-1")
    events = audit.events_for_approval("approval-1")
    assert recovered[0].status == "rejected"
    assert approval is not None and approval.state == "REJECTED"
    assert len(events) == 1
    assert events[0].event_type == "approval_rejected"
    assert events[0].reason == "reviewer_denied"
    assert events[0].event_ts == 150
    assert crm.get_record("CUST-1").record_version == 1


def test_review_finalization_failure_recovers_without_duplicate_audit(
    tmp_path, monkeypatch, request: pytest.FixtureRequest
) -> None:
    service, approvals, _crm, audit, *_ = _ready_system(tmp_path, request=request)
    assert approvals.set_state("approval-1", "PENDING")
    finalize_review = approvals.finalize_review

    def fail_finalization(approval_id: str, approve: bool) -> bool:
        raise OSError("injected approvals-store failure")

    monkeypatch.setattr(approvals, "finalize_review", fail_finalization)
    result = service.review(
        "approval-1",
        reviewer_id=REVIEWER,
        approve=True,
        reviewer_scope=REVIEWER_SCOPE,
    )

    assert result.status == "unresolved"
    assert result.reason == "approval_review_finalize_pending"
    assert approvals.get("approval-1").state == "AUDIT_PENDING"
    assert audit.count("approval-1") == 1

    monkeypatch.setattr(approvals, "finalize_review", finalize_review)
    recovered = service.recover()

    events = audit.events_for_approval("approval-1")
    assert recovered[0].status == "completed"
    assert approvals.get("approval-1").state == "APPROVED"
    assert len(events) == 1 and events[0].reconciled


def test_recover_returns_executing_approval_to_approved_without_ledger(
    tmp_path, request: pytest.FixtureRequest
) -> None:
    service, approvals, crm, audit, *_ = _ready_system(tmp_path, request=request)
    assert approvals.claim("approval-1", "execution-crashed", 150)

    results = service.recover()

    approval = approvals.get("approval-1")
    assert len(results) == 1
    assert results[0].status == "pending"
    assert results[0].reason == "recovered_without_crm_write"
    assert approval is not None and approval.state == "APPROVED"
    assert approval.execution_id is None
    assert crm.ledger_rows() == []
    assert audit.count() == 1
    assert audit.events_for_approval("approval-1")[0].event_type == "execution_aborted"


def test_recover_rebuilds_missing_audit_from_matching_crm_ledger(
    tmp_path, request: pytest.FixtureRequest
) -> None:
    service, approvals, crm, audit, *_ = _ready_system(tmp_path, request=request)
    assert approvals.claim("approval-1", "execution-committed", 150)
    ledger = crm.execute_write(
        execution_id="execution-committed",
        approval_id="approval-1",
        customer_id="CUST-1",
        field_name="account_owner",
        proposed_value="M. Chen",
        expected_version=1,
        at=150,
        approval_state="EXECUTING",
    )
    assert ledger is not None

    results = service.recover()

    approval = approvals.get("approval-1")
    events = audit.for_execution("execution-committed")
    assert len(results) == 1 and results[0].status == "completed"
    assert approval is not None and approval.state == "COMPLETED"
    assert len(events) == 1
    assert events[0].reconciled
    assert events[0].crm_record_version == ledger.record_version
    assert events[0].approval_id == ledger.approval_id


def test_recover_audit_failure_remains_unresolved_then_completes(
    tmp_path, request: pytest.FixtureRequest
) -> None:
    service, approvals, crm, audit, *_ = _ready_system(tmp_path, request=request)
    assert approvals.claim("approval-1", "execution-audit-fails", 150)
    ledger = crm.execute_write(
        execution_id="execution-audit-fails",
        approval_id="approval-1",
        customer_id="CUST-1",
        field_name="account_owner",
        proposed_value="M. Chen",
        expected_version=1,
        at=150,
        approval_state="EXECUTING",
    )
    assert ledger is not None
    audit.fail_next_write = True

    failed = service.recover()
    approval = approvals.get("approval-1")
    assert failed[0].status == "unresolved"
    assert approval is not None and approval.state == "AUDIT_PENDING"
    assert crm.get_record("CUST-1").record_version == 2
    assert audit.count() == 0

    recovered = service.recover()
    approval = approvals.get("approval-1")
    events = audit.for_execution("execution-audit-fails")
    assert recovered[0].status == "completed"
    assert approval is not None and approval.state == "COMPLETED"
    assert len(events) == 1 and events[0].reconciled
