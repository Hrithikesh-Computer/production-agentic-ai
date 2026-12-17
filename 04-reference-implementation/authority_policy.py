from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

Effect = Literal["allow", "deny", "refer"]


def _validate_identifier(value: str, name: str) -> None:
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a string")
    if not value.strip():
        raise ValueError(f"{name} must be non-empty")


def _validate_timestamp(value: int, name: str) -> None:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer")


@dataclass(frozen=True)
class Grant:
    principal: str
    action: str
    not_before: int
    expires_at: int
    revoked_at: int | None = None

    def __post_init__(self) -> None:
        _validate_identifier(self.principal, "principal")
        _validate_identifier(self.action, "action")
        _validate_timestamp(self.not_before, "not_before")
        _validate_timestamp(self.expires_at, "expires_at")
        if self.expires_at <= self.not_before:
            raise ValueError("expires_at must be later than not_before")
        if self.revoked_at is not None:
            _validate_timestamp(self.revoked_at, "revoked_at")


@dataclass(frozen=True)
class PolicyRule:
    action: str
    effect: Effect
    priority: int

    def __post_init__(self) -> None:
        _validate_identifier(self.action, "action")
        if self.effect not in ("allow", "deny", "refer"):
            raise ValueError(f"invalid policy effect: {self.effect!r}")
        if isinstance(self.priority, bool) or not isinstance(self.priority, int):
            raise TypeError("priority must be an integer")


@dataclass(frozen=True)
class Decision:
    effect: Effect
    reason: str

    def __post_init__(self) -> None:
        if self.effect not in ("allow", "deny", "refer"):
            raise ValueError(f"invalid decision effect: {self.effect!r}")
        _validate_identifier(self.reason, "reason")


@dataclass(frozen=True)
class AggregationConstraint:
    actions: frozenset[str]
    reason: str

    def __post_init__(self) -> None:
        if not isinstance(self.actions, frozenset):
            raise TypeError("actions must be a frozenset")
        if not self.actions:
            raise ValueError("actions must not be empty")
        for action in self.actions:
            _validate_identifier(action, "action")
        _validate_identifier(self.reason, "reason")


def _validate_request(*, principal: str, action: str, at: int) -> None:
    _validate_identifier(principal, "principal")
    _validate_identifier(action, "action")
    _validate_timestamp(at, "at")


def evaluate_authority(
    *,
    grant: Grant | None,
    principal: str,
    action: str,
    at: int,
    rules: list[PolicyRule],
) -> Decision:
    """Evaluate a time-bounded grant using the highest-priority matching rules.

    At equal priority, deny takes precedence over refer, which takes precedence
    over allow. Lower-priority rules do not override the highest-priority set.
    """
    _validate_request(principal=principal, action=action, at=at)
    if grant is None:
        return Decision("deny", "no grant")
    if grant.principal != principal:
        return Decision("deny", "principal mismatch")
    if grant.action != action:
        return Decision("deny", "action mismatch")
    if at < grant.not_before:
        return Decision("deny", "grant not yet valid")
    if at >= grant.expires_at:
        return Decision("deny", "grant expired")
    if grant.revoked_at is not None and at >= grant.revoked_at:
        return Decision("deny", "grant revoked")

    applicable = [rule for rule in rules if rule.action == action]
    if not applicable:
        return Decision("deny", "no applicable policy")

    highest_priority = max(rule.priority for rule in applicable)
    winning_effects = {
        rule.effect for rule in applicable if rule.priority == highest_priority
    }
    if "deny" in winning_effects:
        return Decision("deny", f"priority {highest_priority} policy denies")
    if "refer" in winning_effects:
        return Decision(
            "refer", f"priority {highest_priority} policy refers for review"
        )
    return Decision("allow", f"priority {highest_priority} policy allows")


def evaluate_aggregate_authority(
    *,
    grants_by_action: dict[str, Grant],
    principal: str,
    actions: set[str],
    at: int,
    rules: list[PolicyRule],
    aggregation_constraints: list[AggregationConstraint],
) -> Decision:
    """Require each action decision and deny prohibited action combinations.

    A refer decision propagates to the caller unless a denial or aggregation
    constraint requires a stronger fail-closed result.
    """
    _validate_identifier(principal, "principal")
    _validate_timestamp(at, "at")
    if not actions:
        return Decision("deny", "no actions requested")
    for action in actions:
        _validate_identifier(action, "action")

    referral: Decision | None = None
    for action in sorted(actions):
        decision = evaluate_authority(
            grant=grants_by_action.get(action),
            principal=principal,
            action=action,
            at=at,
            rules=rules,
        )
        if decision.effect == "deny":
            return decision
        if decision.effect == "refer":
            referral = decision

    for constraint in aggregation_constraints:
        if constraint.actions.issubset(actions):
            return Decision("deny", constraint.reason)

    if referral is not None:
        return referral

    return Decision("allow", "all action grants and aggregation constraints allow")


@dataclass(frozen=True)
class Ticket:
    """A time-limited record that an action was allowed at issue time.

    A ticket is evidence of a past decision, not authority. It never grants
    anything by itself: use_ticket() re-evaluates against *current* grant state.
    Tickets are reusable until expiry; this stateless reference does not consume
    a ticket or prevent repeated authorized executions.
    """

    principal: str
    action: str
    issued_at: int
    expires_at: int

    def __post_init__(self) -> None:
        _validate_identifier(self.principal, "principal")
        _validate_identifier(self.action, "action")
        _validate_timestamp(self.issued_at, "issued_at")
        _validate_timestamp(self.expires_at, "expires_at")
        if self.expires_at <= self.issued_at:
            raise ValueError("expires_at must be later than issued_at")


def issue_ticket(
    *,
    grant: Grant | None,
    principal: str,
    action: str,
    at: int,
    rules: list[PolicyRule],
    ttl: int,
) -> Ticket | Decision:
    """Return a Ticket only for allow; return deny or refer decisions unchanged."""
    if isinstance(ttl, bool) or not isinstance(ttl, int):
        raise TypeError("ttl must be an integer")
    if ttl <= 0:
        raise ValueError("ttl must be positive")
    decision = evaluate_authority(
        grant=grant, principal=principal, action=action, at=at, rules=rules
    )
    if decision.effect != "allow":
        return decision
    return Ticket(principal, action, issued_at=at, expires_at=at + ttl)


def use_ticket(
    *,
    ticket: Ticket,
    current_grant: Grant | None,
    principal: str,
    action: str,
    at: int,
    rules: list[PolicyRule],
) -> Decision:
    """Authorize execution: bind the ticket, then re-check current state."""
    _validate_request(principal=principal, action=action, at=at)
    if ticket.principal != principal or ticket.action != action:
        return Decision("deny", "ticket does not match request")
    if at < ticket.issued_at:
        return Decision("deny", "ticket used before issue time")

    current_decision = evaluate_authority(
        grant=current_grant, principal=principal, action=action, at=at, rules=rules
    )
    if current_decision.effect == "deny":
        return current_decision
    if at >= ticket.expires_at:
        return Decision("deny", "ticket expired")
    return current_decision


def evaluate_in_session(
    *,
    grant: Grant | None,
    principal: str,
    action: str,
    at: int,
    rules: list[PolicyRule],
    prior_actions: frozenset[str],
    aggregation_constraints: list[AggregationConstraint],
) -> Decision:
    """Evaluate one step given the actions already performed in this session.

    Each step can be individually allowed while the accumulated set is not.
    A step is denied when it completes a prohibited combination. A refer
    decision remains a referral and must not be treated as execution authority.
    """
    _validate_request(principal=principal, action=action, at=at)
    if not isinstance(prior_actions, frozenset):
        raise TypeError("prior_actions must be a frozenset")
    for prior_action in prior_actions:
        _validate_identifier(prior_action, "prior_action")

    decision = evaluate_authority(
        grant=grant, principal=principal, action=action, at=at, rules=rules
    )
    if decision.effect == "deny":
        return decision
    combined = prior_actions | {action}
    for constraint in aggregation_constraints:
        if action in constraint.actions and constraint.actions <= combined:
            return Decision("deny", constraint.reason)
    return decision
