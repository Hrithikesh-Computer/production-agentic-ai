"""Contract tests for contestability and appeal lifecycle."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "04-reference-implementation")
)

from contestability import (  # noqa: E402
    AppealStatus,
    assign_reviewer,
    close_appeal,
    decide_appeal,
    open_appeal,
)


def _appeal():
    return open_appeal(
        appeal_id="appeal-1",
        request_id="request-1",
        appellant="affected-party",
        reason="Evidence was omitted",
    )


def test_open_appeal_starts_open_and_requires_hold():
    appeal = _appeal()
    assert appeal.status is AppealStatus.OPEN
    assigned = assign_reviewer(appeal, "reviewer-2")
    assert assigned.appeal.status is AppealStatus.UNDER_REVIEW
    assert assigned.allowed_to_execute is False


def test_appellant_cannot_review_own_appeal():
    result = assign_reviewer(_appeal(), "affected-party")
    assert result.appeal.status is AppealStatus.OPEN
    assert "cannot review" in result.reason


def test_only_assigned_reviewer_can_dispose_appeal():
    appeal = assign_reviewer(_appeal(), "reviewer-2").appeal
    result = decide_appeal(
        appeal,
        reviewer="reviewer-3",
        uphold=False,
        reason="Independent assessment",
    )
    assert result.appeal.status is AppealStatus.UNDER_REVIEW
    assert "does not match" in result.reason


def test_reversal_requires_fresh_authorization_not_automatic_execution():
    appeal = assign_reviewer(_appeal(), "reviewer-2").appeal
    result = decide_appeal(
        appeal,
        reviewer="reviewer-2",
        uphold=False,
        reason="Material source was excluded",
        remedy="Reassess with full evidence",
    )
    assert result.appeal.status is AppealStatus.REVERSED
    assert result.appeal.remedy == "Reassess with full evidence"
    assert result.allowed_to_execute is False


def test_upheld_appeal_does_not_create_execution_authority():
    appeal = assign_reviewer(_appeal(), "reviewer-2").appeal
    result = decide_appeal(
        appeal,
        reviewer="reviewer-2",
        uphold=True,
        reason="Original process was valid",
    )
    assert result.appeal.status is AppealStatus.UPHELD
    assert result.allowed_to_execute is False


def test_closed_appeal_still_does_not_create_execution_authority():
    appeal = assign_reviewer(_appeal(), "reviewer-2").appeal
    resolved = decide_appeal(
        appeal,
        reviewer="reviewer-2",
        uphold=False,
        reason="Decision reversed",
    ).appeal
    closed = close_appeal(resolved, closure_reason="Remedy delivered")
    assert closed.appeal.status is AppealStatus.CLOSED
    assert closed.allowed_to_execute is False
