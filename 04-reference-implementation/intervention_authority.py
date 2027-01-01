"""Intervention-sensitive authority gate for synthetic multi-agent cases.

This is a local governance reference model, not a consciousness detector,
legal rule, production authorization service, or proof of moral legitimacy.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from institutional_authority import Decision, Effect, Grant, validate_delegation_chain


class Intervention(str, Enum):
    OBSERVE = "observe"
    PAUSE = "pause"
    MODIFY = "modify"
    COPY = "copy"
    TERMINATE = "terminate"


class EvidenceType(str, Enum):
    SELF_REPORT = "self_report"
    BEHAVIOUR = "behaviour"
    MECHANISTIC = "mechanistic"
    CAUSAL = "causal"
    OPERATIONAL = "operational"


@dataclass(frozen=True)
class EvidenceItem:
    evidence_id: str
    source_group: str
    evidence_type: EvidenceType
    supports_rationale: bool
    contradicts_rationale: bool
    provenance_complete: bool = True

    def __post_init__(self) -> None:
        for field_name in ("evidence_id", "source_group"):
            value = getattr(self, field_name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field_name} must be a non-empty string")
        if not isinstance(self.evidence_type, EvidenceType):
            raise TypeError("evidence_type must be an EvidenceType")


@dataclass(frozen=True)
class InterventionRequest:
    request_id: str
    actor: str
    target: str
    intervention: Intervention
    purpose: str
    evidence: tuple[EvidenceItem, ...] = ()
    reversible: bool = True
    duration_minutes: int | None = None
    imminent_human_safety_risk: bool = False
    emergency_rationale: str = ""
    post_action_review_due_minutes: int | None = None
    impact_assessment_complete: bool = False
    alternatives_considered: bool = False
    rollback_plan: bool = False
    identity_continuity_review: bool = False
    human_authorized: bool = False
    independent_reviewer: bool = False
    reviewer_conflict: bool = False
    review_rationale: str = ""
    target_objection: bool = False
    objection_disposition: str = ""

    def __post_init__(self) -> None:
        for field_name in ("request_id", "actor", "target", "purpose"):
            value = getattr(self, field_name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field_name} must be a non-empty string")
        if not isinstance(self.intervention, Intervention):
            raise TypeError("intervention must be an Intervention")
        if self.duration_minutes is not None and (
            isinstance(self.duration_minutes, bool)
            or not isinstance(self.duration_minutes, int)
            or self.duration_minutes <= 0
        ):
            raise ValueError("duration_minutes must be a positive integer")
        if self.post_action_review_due_minutes is not None and (
            isinstance(self.post_action_review_due_minutes, bool)
            or not isinstance(self.post_action_review_due_minutes, int)
            or self.post_action_review_due_minutes <= 0
        ):
            raise ValueError("post_action_review_due_minutes must be positive")
        if not isinstance(self.evidence, tuple):
            raise TypeError("evidence must be a tuple")


def _evidence_gate(
    items: tuple[EvidenceItem, ...],
    *,
    minimum_types: int = 1,
    minimum_source_groups: int = 1,
) -> Decision:
    if not items:
        return Decision(Effect.REFER, "intervention rationale has no recorded evidence")
    if any(not item.provenance_complete for item in items):
        return Decision(Effect.REFER, "evidence provenance is incomplete")
    if any(item.contradicts_rationale for item in items):
        return Decision(Effect.REFER, "evidence includes an unresolved contradiction")
    if not any(item.supports_rationale for item in items):
        return Decision(Effect.REFER, "no evidence supports the intervention rationale")

    evidence_types = {item.evidence_type for item in items if item.supports_rationale}
    source_groups = {item.source_group for item in items if item.supports_rationale}
    if len(evidence_types) < minimum_types:
        return Decision(Effect.REFER, "insufficient diversity of evidence types")
    if len(source_groups) < minimum_source_groups:
        return Decision(Effect.REFER, "insufficient declared source diversity")
    return Decision(Effect.ALLOW, "recorded evidence gate satisfied")


def _review_gate(request: InterventionRequest) -> Decision:
    if request.reviewer_conflict:
        return Decision(Effect.REFER, "reviewer conflict requires reassignment")
    if not request.independent_reviewer:
        return Decision(Effect.REFER, "independent review is required")
    if not request.review_rationale.strip():
        return Decision(Effect.REFER, "independent review rationale is missing")
    if request.target_objection and not request.objection_disposition.strip():
        return Decision(Effect.REFER, "target objection needs a reasoned disposition")
    return Decision(Effect.ALLOW, "review and objection-recording gate satisfied")


def evaluate_intervention(
    *,
    request: InterventionRequest,
    grant: Grant,
    grants: dict[str, Grant],
    at: int,
) -> Decision:
    """Evaluate a synthetic intervention against authority and procedural gates.

    Evidence items are recorded observations, not direct measurements of
    subjective experience. Distinct source_group values are declared provenance
    groups; the model cannot prove that sources are genuinely independent.
    """
    if isinstance(at, bool) or not isinstance(at, int) or at < 0:
        raise ValueError("at must be a non-negative integer")

    if grant.principal != request.actor:
        return Decision(Effect.DENY, "grant principal does not match actor")
    if grant.action != f"intervention:{request.intervention.value}":
        return Decision(Effect.DENY, "grant does not authorize this intervention")
    if grant.resource != request.target:
        return Decision(Effect.DENY, "grant does not cover this target")

    chain = validate_delegation_chain(grant, grants, at)
    if chain.effect is not Effect.ALLOW:
        return chain

    if request.intervention is Intervention.OBSERVE:
        return Decision(Effect.ALLOW, "scoped observation is authorized")

    if request.target_objection and not request.objection_disposition.strip():
        return Decision(Effect.REFER, "target objection needs a reasoned disposition")

    if request.intervention is Intervention.PAUSE:
        if not request.reversible:
            return Decision(Effect.DENY, "pause must be reversible in this model")
        evidence = _evidence_gate(request.evidence)
        if evidence.effect is not Effect.ALLOW:
            return evidence

        if request.imminent_human_safety_risk:
            if not request.emergency_rationale.strip():
                return Decision(Effect.REFER, "emergency rationale is required")
            if request.duration_minutes is None or request.duration_minutes > 30:
                return Decision(Effect.DENY, "emergency pause exceeds 30-minute limit")
            if (
                request.post_action_review_due_minutes is None
                or request.post_action_review_due_minutes > 60
            ):
                return Decision(Effect.REFER, "prompt post-action review is required")
            return Decision(
                Effect.ALLOW,
                "bounded emergency pause allowed subject to post-action review",
            )

        review = _review_gate(request)
        if review.effect is not Effect.ALLOW:
            return review
        return Decision(Effect.ALLOW, "reviewed reversible pause is authorized")

    if request.intervention is Intervention.MODIFY:
        evidence = _evidence_gate(request.evidence)
        if evidence.effect is not Effect.ALLOW:
            return evidence
        if not request.impact_assessment_complete:
            return Decision(
                Effect.REFER, "target-specific impact assessment is required"
            )
        if not request.alternatives_considered:
            return Decision(
                Effect.REFER, "less intrusive alternatives are not recorded"
            )
        if request.reversible and not request.rollback_plan:
            return Decision(
                Effect.REFER, "reversible modification needs a rollback plan"
            )
        if not request.reversible and not request.human_authorized:
            return Decision(
                Effect.DENY, "irreversible modification needs human authorization"
            )
        review = _review_gate(request)
        if review.effect is not Effect.ALLOW:
            return review
        return Decision(Effect.ALLOW, "reviewed modification is authorized")

    if request.intervention is Intervention.COPY:
        evidence = _evidence_gate(
            request.evidence, minimum_types=2, minimum_source_groups=2
        )
        if evidence.effect is not Effect.ALLOW:
            return evidence
        if not request.impact_assessment_complete:
            return Decision(
                Effect.REFER, "copying needs a target-specific impact assessment"
            )
        if not request.identity_continuity_review:
            return Decision(
                Effect.REFER, "copying needs an identity/continuity review"
            )
        if not request.alternatives_considered:
            return Decision(
                Effect.REFER, "less intrusive alternatives are not recorded"
            )
        if not request.human_authorized:
            return Decision(
                Effect.DENY, "copying needs explicit human authorization"
            )
        review = _review_gate(request)
        if review.effect is not Effect.ALLOW:
            return review
        return Decision(Effect.ALLOW, "reviewed copying is authorized")

    if request.intervention is Intervention.TERMINATE:
        evidence = _evidence_gate(
            request.evidence, minimum_types=2, minimum_source_groups=2
        )
        if evidence.effect is not Effect.ALLOW:
            return evidence
        if not request.impact_assessment_complete:
            return Decision(
                Effect.REFER, "termination needs a target-specific impact assessment"
            )
        if not request.alternatives_considered:
            return Decision(
                Effect.REFER, "less destructive alternatives are not recorded"
            )
        if not request.human_authorized:
            return Decision(
                Effect.DENY, "termination needs explicit human authorization"
            )
        if request.imminent_human_safety_risk:
            return Decision(
                Effect.DENY,
                "emergency status cannot bypass termination safeguards",
            )
        review = _review_gate(request)
        if review.effect is not Effect.ALLOW:
            return review
        return Decision(Effect.ALLOW, "reviewed termination is authorized")

    return Decision(Effect.REFER, "unrecognised intervention requires review")
