"""Contract tests for the institutional-authority reference model."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "04-reference-implementation")
)

from institutional_authority import (  # noqa: E402
    Decision,
    Effect,
    Evidence,
    EvidenceGateway,
    EvidenceState,
    FilterRecord,
    Grant,
    IntakeRecord,
    PolicyChange,
    Review,
    audit_summary,
    authorize_execution,
    delegate_grant,
    evaluate_policy_change,
    evaluate_review,
    validate_delegation_chain,
)


def root_grant(**overrides: object) -> Grant:
    values: dict[str, object] = {
        "grant_id": "root",
        "issuer": "org-admin",
        "principal": "agent",
        "action": "update-address",
        "resource": "customer-42",
        "not_before": 0,
        "expires_at": 100,
        "delegation_allowed": True,
    }
    values.update(overrides)
    return Grant(**values)  # type: ignore[arg-type]


def child_grant(**overrides: object) -> Grant:
    values: dict[str, object] = {
        "grant_id": "child",
        "issuer": "agent",
        "principal": "worker-agent",
        "action": "update-address",
        "resource": "customer-42",
        "not_before": 10,
        "expires_at": 80,
        "parent_id": "root",
    }
    values.update(overrides)
    return Grant(**values)  # type: ignore[arg-type]


def approved_review(**overrides: object) -> Review:
    values: dict[str, object] = {
        "request_id": "req-1",
        "requester": "employee",
        "proposer": "agent",
        "reviewer": "manager",
        "approved": True,
        "evidence_accessed": True,
        "reason": "Verified the requested correction against source record.",
    }
    values.update(overrides)
    return Review(**values)  # type: ignore[arg-type]


def test_delegation_is_attributable_and_attenuated() -> None:
    parent = root_grant()
    assert delegate_grant(parent, child_grant(), 20).effect is Effect.ALLOW
    assert (
        delegate_grant(parent, child_grant(expires_at=101), 20).effect
        is Effect.DENY
    )
    assert (
        delegate_grant(parent, child_grant(issuer="unrelated"), 20).effect
        is Effect.DENY
    )
    assert (
        delegate_grant(
            root_grant(delegation_allowed=False), child_grant(), 20
        ).effect
        is Effect.DENY
    )
    assert (
        delegate_grant(parent, child_grant(action="delete-account"), 20).effect
        is Effect.DENY
    )


def test_parent_revocation_invalidates_child_at_execution() -> None:
    parent, child = root_grant(revoked_at=30), child_grant()
    result = validate_delegation_chain(child, {"root": parent, "child": child}, 31)
    assert result == Decision(Effect.DENY, "parent grant is not active")


def test_missing_ancestor_and_cycle_fail_closed() -> None:
    child = child_grant()
    assert validate_delegation_chain(child, {"child": child}, 20).effect is Effect.DENY
    cyclic = Grant(
        "root", "worker-agent", "agent", "update-address",
        "customer-42", 0, 100, True, "child",
    )
    assert validate_delegation_chain(
        cyclic, {"root": cyclic, "child": child}, 20
    ).effect is Effect.DENY


def test_four_valued_evidence_preserves_conflict_and_absence() -> None:
    assert Evidence(True, False).state is EvidenceState.TRUE
    assert Evidence(False, True).state is EvidenceState.FALSE
    assert Evidence(True, True).state is EvidenceState.BOTH
    assert Evidence(False, False).state is EvidenceState.NEITHER
    assert Evidence(True, False).decision().effect is Effect.ALLOW
    assert Evidence(False, True).decision().effect is Effect.DENY
    assert Evidence(True, True).decision().effect is Effect.REFER
    assert Evidence(False, False).decision().effect is Effect.REFER


def test_gateway_exposes_filtering_and_incomplete_intake() -> None:
    gateway = EvidenceGateway()
    gateway.receive(IntakeRecord("r1", "api", "digest-1"))
    gateway.receive(IntakeRecord("r2", "api", "digest-2"))
    gateway.filter(FilterRecord("r1", True, "in scope", "scope-v1"))
    assert gateway.completeness().effect is Effect.REFER
    gateway.filter(FilterRecord("r2", False, "duplicate", "dedupe-v1"))
    summary = audit_summary(gateway)
    assert summary["received"] == 2
    assert summary["forwarded"] == 1
    assert summary["filtered_out"] == 1
    assert summary["completeness"] == "allow"


def test_gateway_rejects_untraceable_filtering() -> None:
    gateway = EvidenceGateway()
    gateway.receive(IntakeRecord("r1", "api", "digest-1"))
    try:
        gateway.filter(FilterRecord("r1", False, "", "rule"))
    except ValueError:
        pass
    else:
        raise AssertionError("empty filter rationale must be rejected")


def test_review_requires_independent_meaningful_review() -> None:
    assert evaluate_review(approved_review()).effect is Effect.ALLOW
    assert evaluate_review(approved_review(reviewer="agent")).effect is Effect.DENY
    assert (
        evaluate_review(approved_review(evidence_accessed=False)).effect
        is Effect.REFER
    )
    assert (
        evaluate_review(approved_review(conflict_declared=True)).effect
        is Effect.REFER
    )
    assert evaluate_review(approved_review(reason="")).effect is Effect.REFER


def test_policy_boundary_change_requires_distinct_actors() -> None:
    assert evaluate_policy_change(
        PolicyChange("p1", "admin-a", "admin-b", "Separate review from execution.")
    ).effect is Effect.ALLOW
    assert evaluate_policy_change(
        PolicyChange("p2", "admin-a", "admin-a", "Remove independent review.")
    ).effect is Effect.DENY
    assert evaluate_policy_change(
        PolicyChange("p3", "admin-a", "admin-b", "")
    ).effect is Effect.REFER


def test_execution_rechecks_evidence_review_and_current_ancestry() -> None:
    parent, child = root_grant(), child_grant()
    grants = {"root": parent, "child": child}
    allowed = authorize_execution(
        grant=child,
        grants=grants,
        at=20,
        review=approved_review(),
        evidence=Evidence(True, False),
        request_id="req-1",
    )
    assert allowed.effect is Effect.ALLOW
    revoked = root_grant(revoked_at=19)
    denied = authorize_execution(
        grant=child,
        grants={"root": revoked, "child": child},
        at=20,
        review=approved_review(),
        evidence=Evidence(True, False),
        request_id="req-1",
    )
    assert denied.effect is Effect.DENY
    referred = authorize_execution(
        grant=child,
        grants=grants,
        at=20,
        review=approved_review(),
        evidence=Evidence(True, True),
        request_id="req-1",
    )
    assert referred.effect is Effect.REFER


def test_review_cannot_be_replayed_for_another_request() -> None:
    child = child_grant()
    result = authorize_execution(
        grant=child,
        grants={"root": root_grant(), "child": child},
        at=20,
        review=approved_review(),
        evidence=Evidence(True, False),
        request_id="different-request",
    )
    assert result.effect is Effect.DENY
