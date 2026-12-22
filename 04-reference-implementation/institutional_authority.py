"""Bounded institutional-authority reference model; local teaching artifact only."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Effect(str, Enum):
    ALLOW = "allow"
    DENY = "deny"
    REFER = "refer"


class EvidenceState(str, Enum):
    TRUE = "true"
    FALSE = "false"
    BOTH = "both"
    NEITHER = "neither"


@dataclass(frozen=True)
class Decision:
    effect: Effect
    reason: str


@dataclass(frozen=True)
class Grant:
    grant_id: str
    issuer: str
    principal: str
    action: str
    resource: str
    not_before: int
    expires_at: int
    delegation_allowed: bool = False
    parent_id: str | None = None
    revoked_at: int | None = None

    def __post_init__(self) -> None:
        for name in ("grant_id", "issuer", "principal", "action", "resource"):
            value = getattr(self, name)
            if not value or not isinstance(value, str):
                raise ValueError(f"{name} must be a non-empty string")
        if self.not_before < 0 or self.expires_at <= self.not_before:
            raise ValueError("grant validity interval is invalid")
        if self.revoked_at is not None and self.revoked_at < 0:
            raise ValueError("revoked_at must be non-negative")

    def active_at(self, at: int) -> bool:
        return (
            self.not_before <= at < self.expires_at
            and (self.revoked_at is None or at < self.revoked_at)
        )


def delegate_grant(parent: Grant, child: Grant, at: int) -> Decision:
    """Validate one exact-scope attenuation step."""
    if not parent.active_at(at):
        return Decision(Effect.DENY, "parent grant is not active")
    if not parent.delegation_allowed:
        return Decision(Effect.DENY, "parent grant forbids delegation")
    if child.parent_id != parent.grant_id:
        return Decision(Effect.DENY, "delegation parent reference mismatch")
    if child.issuer != parent.principal:
        return Decision(Effect.DENY, "child issuer is not the parent principal")
    if child.not_before < parent.not_before or child.expires_at > parent.expires_at:
        return Decision(Effect.DENY, "child validity exceeds parent validity")
    if child.action != parent.action or child.resource != parent.resource:
        return Decision(Effect.DENY, "child scope exceeds or changes parent scope")
    if child.principal == child.issuer:
        return Decision(Effect.DENY, "delegate must differ from issuer")
    return Decision(Effect.ALLOW, "delegation is attenuated within parent scope")


def validate_delegation_chain(
    grant: Grant, grants: dict[str, Grant], at: int
) -> Decision:
    """Revalidate every ancestor, including revocation, at execution time."""
    current = grant
    seen: set[str] = set()
    while True:
        if current.grant_id in seen:
            return Decision(Effect.DENY, "delegation cycle detected")
        seen.add(current.grant_id)
        if not current.active_at(at):
            return Decision(Effect.DENY, f"grant {current.grant_id} is inactive")
        if current.parent_id is None:
            return Decision(Effect.ALLOW, "delegation chain is active")
        parent = grants.get(current.parent_id)
        if parent is None:
            return Decision(Effect.DENY, "delegation ancestor is missing")
        edge = delegate_grant(parent, current, at)
        if edge.effect is not Effect.ALLOW:
            return edge
        current = parent


@dataclass(frozen=True)
class Evidence:
    supports: bool = False
    contradicts: bool = False

    @property
    def state(self) -> EvidenceState:
        if self.supports and self.contradicts:
            return EvidenceState.BOTH
        if self.supports:
            return EvidenceState.TRUE
        if self.contradicts:
            return EvidenceState.FALSE
        return EvidenceState.NEITHER

    def decision(self) -> Decision:
        state = self.state
        if state is EvidenceState.TRUE:
            return Decision(Effect.ALLOW, "supporting evidence only")
        if state is EvidenceState.FALSE:
            return Decision(Effect.DENY, "contradictory evidence only")
        if state is EvidenceState.BOTH:
            return Decision(Effect.REFER, "supporting and contradictory evidence")
        return Decision(Effect.REFER, "no adequate evidence")


@dataclass(frozen=True)
class IntakeRecord:
    request_id: str
    source: str
    payload_digest: str


@dataclass(frozen=True)
class FilterRecord:
    request_id: str
    forwarded: bool
    reason: str
    rule_id: str


@dataclass
class EvidenceGateway:
    """Local intake/filter ledger; append-only by convention, not by enforcement."""
    intake: dict[str, IntakeRecord] = field(default_factory=dict)
    filters: dict[str, FilterRecord] = field(default_factory=dict)

    def receive(self, record: IntakeRecord) -> None:
        if record.request_id in self.intake:
            raise ValueError("duplicate intake request_id")
        self.intake[record.request_id] = record

    def filter(self, record: FilterRecord) -> None:
        if record.request_id not in self.intake:
            raise ValueError("cannot filter a request absent from intake")
        if record.request_id in self.filters:
            raise ValueError("request already has a filter decision")
        if not record.reason.strip() or not record.rule_id.strip():
            raise ValueError("filter reason and rule_id are required")
        self.filters[record.request_id] = record

    def completeness(self) -> Decision:
        missing = set(self.intake) - set(self.filters)
        orphaned = set(self.filters) - set(self.intake)
        if missing or orphaned:
            return Decision(
                Effect.REFER,
                f"intake/filter mismatch: missing={len(missing)}, "
                f"orphaned={len(orphaned)}",
            )
        return Decision(Effect.ALLOW, "all intake records have filter decisions")

    def filtered_out(self) -> tuple[str, ...]:
        return tuple(
            request_id for request_id, item in sorted(self.filters.items())
            if not item.forwarded
        )


@dataclass(frozen=True)
class Review:
    request_id: str
    requester: str
    proposer: str
    reviewer: str
    approved: bool
    evidence_accessed: bool
    reason: str
    conflict_declared: bool = False


def evaluate_review(review: Review) -> Decision:
    """Procedural review gate; not a detector of reviewer intent."""
    if review.reviewer in {review.requester, review.proposer}:
        return Decision(Effect.DENY, "reviewer cannot approve their own request")
    if review.conflict_declared:
        return Decision(Effect.REFER, "reviewer conflict requires reassignment")
    if not review.evidence_accessed:
        return Decision(Effect.REFER, "reviewer did not access the evidence")
    if not review.reason.strip():
        return Decision(Effect.REFER, "review rationale is missing")
    if not review.approved:
        return Decision(Effect.DENY, "reviewer rejected the request")
    return Decision(Effect.ALLOW, "independent review requirements satisfied")


@dataclass(frozen=True)
class PolicyChange:
    change_id: str
    proposer: str
    approver: str
    rationale: str
    affects_authority_boundary: bool = True


def evaluate_policy_change(change: PolicyChange) -> Decision:
    if not change.rationale.strip():
        return Decision(Effect.REFER, "policy change rationale is required")
    if change.proposer == change.approver:
        return Decision(Effect.DENY, "policy proposer cannot approve the same change")
    return Decision(Effect.ALLOW, "two distinct actors approved policy change")


def authorize_execution(
    *,
    grant: Grant,
    grants: dict[str, Grant],
    at: int,
    review: Review,
    evidence: Evidence,
    request_id: str,
) -> Decision:
    """Allow only after request binding, evidence, review, and ancestry checks."""
    if review.request_id != request_id:
        return Decision(Effect.DENY, "review is bound to a different request")
    evidence_decision = evidence.decision()
    if evidence_decision.effect is not Effect.ALLOW:
        return evidence_decision
    review_decision = evaluate_review(review)
    if review_decision.effect is not Effect.ALLOW:
        return review_decision
    return validate_delegation_chain(grant, grants, at)


def audit_summary(gateway: EvidenceGateway) -> dict[str, object]:
    """Bounded counts; not tamper-evident or independently stored."""
    completeness = gateway.completeness()
    return {
        "received": len(gateway.intake),
        "filter_decisions": len(gateway.filters),
        "forwarded": sum(item.forwarded for item in gateway.filters.values()),
        "filtered_out": len(gateway.filtered_out()),
        "completeness": completeness.effect.value,
        "completeness_reason": completeness.reason,
    }
