"""Minimal contestability/appeal state machine for the authority reference model.

Identity fields are labels, not authenticated principals. Persistence, notification,
legal deadlines, independent adjudication, and remedies are outside this module.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from enum import Enum


class AppealStatus(str, Enum):
    OPEN = "open"
    UNDER_REVIEW = "under_review"
    UPHELD = "upheld"
    REVERSED = "reversed"
    CLOSED = "closed"


@dataclass(frozen=True)
class Appeal:
    appeal_id: str
    request_id: str
    appellant: str
    reason: str
    status: AppealStatus = AppealStatus.OPEN
    assigned_reviewer: str | None = None
    disposition_reason: str | None = None
    remedy: str | None = None

    def __post_init__(self) -> None:
        for field_name in ("appeal_id", "request_id", "appellant", "reason"):
            value = getattr(self, field_name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field_name} must be non-empty")


@dataclass(frozen=True)
class AppealDecision:
    allowed_to_execute: bool
    appeal: Appeal
    reason: str


def open_appeal(
    *, appeal_id: str, request_id: str, appellant: str, reason: str
) -> Appeal:
    """Open a challenge; callers must place the associated action on hold."""
    return Appeal(appeal_id, request_id, appellant, reason)


def assign_reviewer(appeal: Appeal, reviewer: str) -> AppealDecision:
    if appeal.status is not AppealStatus.OPEN:
        return AppealDecision(False, appeal, "only open appeals can be assigned")
    if not isinstance(reviewer, str) or not reviewer.strip():
        return AppealDecision(False, appeal, "reviewer identity is required")
    if reviewer == appeal.appellant:
        return AppealDecision(False, appeal, "appellant cannot review own appeal")
    updated = replace(
        appeal,
        status=AppealStatus.UNDER_REVIEW,
        assigned_reviewer=reviewer,
    )
    return AppealDecision(
        False, updated, "appeal assigned; execution remains on hold"
    )


def decide_appeal(
    appeal: Appeal,
    *,
    reviewer: str,
    uphold: bool,
    reason: str,
    remedy: str | None = None,
) -> AppealDecision:
    if appeal.status is not AppealStatus.UNDER_REVIEW:
        return AppealDecision(False, appeal, "appeal is not under review")
    if reviewer != appeal.assigned_reviewer:
        return AppealDecision(
            False, appeal, "decision-maker does not match assigned reviewer"
        )
    if not isinstance(reason, str) or not reason.strip():
        return AppealDecision(False, appeal, "reasoned disposition is required")
    if remedy is not None and (not isinstance(remedy, str) or not remedy.strip()):
        return AppealDecision(
            False, appeal, "remedy must be non-empty when provided"
        )
    status = AppealStatus.UPHELD if uphold else AppealStatus.REVERSED
    updated = replace(
        appeal,
        status=status,
        disposition_reason=reason,
        remedy=remedy,
    )
    return AppealDecision(
        False, updated, "appeal resolved; fresh authorization required"
    )


def close_appeal(appeal: Appeal, *, closure_reason: str) -> AppealDecision:
    if appeal.status not in {AppealStatus.UPHELD, AppealStatus.REVERSED}:
        return AppealDecision(False, appeal, "only resolved appeals can be closed")
    if not isinstance(closure_reason, str) or not closure_reason.strip():
        return AppealDecision(False, appeal, "closure reason is required")
    updated = replace(appeal, status=AppealStatus.CLOSED)
    return AppealDecision(
        False, updated, "appeal closed; no execution authority is created"
    )
