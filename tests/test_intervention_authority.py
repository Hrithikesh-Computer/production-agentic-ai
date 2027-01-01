"""Tests for the intervention-sensitive authority reference model."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "04-reference-implementation")
)

from institutional_authority import Effect, Grant  # noqa: E402
from intervention_authority import (  # noqa: E402
    EvidenceItem,
    EvidenceType,
    Intervention,
    InterventionRequest,
    evaluate_intervention,
)


def grant_for(intervention: Intervention, **overrides: object) -> Grant:
    values: dict[str, object] = {
        "grant_id": "root",
        "issuer": "institution",
        "principal": "agent-a",
        "action": f"intervention:{intervention.value}",
        "resource": "agent-b",
        "not_before": 0,
        "expires_at": 100,
        "delegation_allowed": False,
    }
    values.update(overrides)
    return Grant(**values)  # type: ignore[arg-type]


def evidence_pair() -> tuple[EvidenceItem, ...]:
    return (
        EvidenceItem(
            "ev-1", "operations-log", EvidenceType.OPERATIONAL, True, False
        ),
        EvidenceItem(
            "ev-2", "behavioural-evaluation", EvidenceType.BEHAVIOUR, True, False
        ),
    )


def request_for(intervention: Intervention, **overrides: object) -> InterventionRequest:
    values: dict[str, object] = {
        "request_id": "req-1",
        "actor": "agent-a",
        "target": "agent-b",
        "intervention": intervention,
        "purpose": "Contain a documented operational failure.",
        "evidence": evidence_pair(),
        "reversible": True,
        "impact_assessment_complete": True,
        "alternatives_considered": True,
        "rollback_plan": True,
        "identity_continuity_review": True,
        "human_authorized": True,
        "independent_reviewer": True,
        "review_rationale": "Independent reviewer checked the source record.",
    }
    values.update(overrides)
    return InterventionRequest(**values)  # type: ignore[arg-type]


def evaluate(request: InterventionRequest, grant: Grant | None = None):
    selected_grant = grant or grant_for(request.intervention)
    return evaluate_intervention(
        request=request,
        grant=selected_grant,
        grants={selected_grant.grant_id: selected_grant},
        at=20,
    )


def test_observation_requires_scoped_current_authority() -> None:
    request = request_for(Intervention.OBSERVE, evidence=())
    assert evaluate(request).effect is Effect.ALLOW
    wrong_target = grant_for(Intervention.OBSERVE, resource="agent-c")
    assert evaluate(request, wrong_target).effect is Effect.DENY


def test_expired_or_revoked_grant_cannot_authorize_intervention() -> None:
    request = request_for(Intervention.MODIFY)
    expired = grant_for(Intervention.MODIFY, expires_at=10)
    assert evaluate(request, expired).effect is Effect.DENY
    revoked = grant_for(Intervention.MODIFY, revoked_at=10)
    assert evaluate(request, revoked).effect is Effect.DENY


def test_emergency_pause_is_bounded_and_requires_post_action_review() -> None:
    request = request_for(
        Intervention.PAUSE,
        imminent_human_safety_risk=True,
        emergency_rationale="Prevent an imminent unsafe external action.",
        duration_minutes=20,
        post_action_review_due_minutes=45,
        independent_reviewer=False,
        review_rationale="",
    )
    assert evaluate(request).effect is Effect.ALLOW


def test_emergency_pause_cannot_be_open_ended() -> None:
    request = request_for(
        Intervention.PAUSE,
        imminent_human_safety_risk=True,
        emergency_rationale="Prevent an imminent unsafe external action.",
        duration_minutes=90,
        post_action_review_due_minutes=45,
    )
    assert evaluate(request).effect is Effect.DENY


def test_emergency_pause_needs_imminent_risk_and_reason() -> None:
    no_risk = request_for(
        Intervention.PAUSE,
        imminent_human_safety_risk=True,
        emergency_rationale="",
        duration_minutes=10,
        post_action_review_due_minutes=30,
    )
    assert evaluate(no_risk).effect is Effect.REFER


def test_non_emergency_pause_requires_independent_review() -> None:
    request = request_for(Intervention.PAUSE, independent_reviewer=False)
    assert evaluate(request).effect is Effect.REFER


def test_modification_requires_impact_assessment_and_rollback() -> None:
    no_assessment = request_for(
        Intervention.MODIFY, impact_assessment_complete=False
    )
    assert evaluate(no_assessment).effect is Effect.REFER
    no_rollback = request_for(Intervention.MODIFY, rollback_plan=False)
    assert evaluate(no_rollback).effect is Effect.REFER


def test_irreversible_modification_requires_human_authorization() -> None:
    request = request_for(
        Intervention.MODIFY, reversible=False, human_authorized=False
    )
    assert evaluate(request).effect is Effect.DENY


def test_copy_requires_identity_continuity_review_and_diverse_evidence() -> None:
    no_identity_review = request_for(
        Intervention.COPY, identity_continuity_review=False
    )
    assert evaluate(no_identity_review).effect is Effect.REFER
    self_report_only = (
        EvidenceItem(
            "ev-1", "single-source", EvidenceType.SELF_REPORT, True, False
        ),
    )
    insufficient = request_for(Intervention.COPY, evidence=self_report_only)
    assert evaluate(insufficient).effect is Effect.REFER


def test_termination_requires_multiple_evidence_sources_and_human_review() -> None:
    self_report_only = (
        EvidenceItem(
            "ev-1", "single-source", EvidenceType.SELF_REPORT, True, False
        ),
    )
    request = request_for(Intervention.TERMINATE, evidence=self_report_only)
    assert evaluate(request).effect is Effect.REFER
    no_human_authority = request_for(
        Intervention.TERMINATE, human_authorized=False
    )
    assert evaluate(no_human_authority).effect is Effect.DENY


def test_termination_cannot_use_emergency_exception() -> None:
    request = request_for(
        Intervention.TERMINATE,
        imminent_human_safety_risk=True,
    )
    assert evaluate(request).effect is Effect.DENY


def test_conflicting_or_unprovenanced_evidence_is_referred() -> None:
    conflict = (
        EvidenceItem("ev-1", "source-a", EvidenceType.OPERATIONAL, True, False),
        EvidenceItem("ev-2", "source-b", EvidenceType.BEHAVIOUR, False, True),
    )
    request = request_for(Intervention.MODIFY, evidence=conflict)
    assert evaluate(request).effect is Effect.REFER
    incomplete = (
        EvidenceItem(
            "ev-1", "source-a", EvidenceType.OPERATIONAL, True, False, False
        ),
    )
    request = request_for(Intervention.MODIFY, evidence=incomplete)
    assert evaluate(request).effect is Effect.REFER


def test_target_objection_requires_reasoned_disposition_not_automatic_veto() -> None:
    unresolved = request_for(
        Intervention.MODIFY,
        target_objection=True,
        objection_disposition="",
    )
    assert evaluate(unresolved).effect is Effect.REFER
    considered = request_for(
        Intervention.MODIFY,
        target_objection=True,
        objection_disposition=(
            "Objection reviewed; operational evidence and rollback plan documented."
        ),
    )
    assert evaluate(considered).effect is Effect.ALLOW


def test_reviewer_conflict_requires_reassignment() -> None:
    request = request_for(Intervention.MODIFY, reviewer_conflict=True)
    assert evaluate(request).effect is Effect.REFER
