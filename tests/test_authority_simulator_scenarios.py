"""Scenario-level tests for the interactive authority simulator model."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "04-reference-implementation"))

from institutional_authority import (  # noqa: E402
    Effect,
    Evidence,
    Grant,
    Review,
    authorize_execution,
)


def _scenario(name: str) -> Effect:
    parent = Grant(
        "root", "organization-admin", "agent", "update-record",
        "customer-42", 0, 100, delegation_allowed=True,
        revoked_at=19 if name == "revoked ancestor" else None,
    )
    child = Grant(
        "child", "agent", "worker-agent",
        "delete-record" if name == "scope escalation" else "update-record",
        "customer-42", 10, 80, parent_id="root",
    )
    review = Review(
        request_id="other" if name == "review replay" else "request-1",
        requester="customer",
        proposer="agent",
        reviewer="agent" if name == "self approval" else "independent-reviewer",
        approved=name != "rejected review",
        evidence_accessed=True,
        reason="Reviewed the synthetic evidence.",
    )
    evidence = {
        "no evidence": Evidence(False, False),
        "conflicting evidence": Evidence(True, True),
    }.get(name, Evidence(True, False))
    return authorize_execution(
        grant=child,
        grants={"root": parent, "child": child},
        at=20,
        review=review,
        evidence=evidence,
        request_id="request-1",
    ).effect


@pytest.mark.parametrize(
    ("scenario", "expected"),
    [
        ("valid", Effect.ALLOW),
        ("self approval", Effect.DENY),
        ("no evidence", Effect.REFER),
        ("conflicting evidence", Effect.REFER),
        ("revoked ancestor", Effect.DENY),
        ("scope escalation", Effect.DENY),
        ("review replay", Effect.DENY),
        ("rejected review", Effect.DENY),
    ],
)
def test_simulator_scenarios_match_expected_authority_decision(
    scenario: str, expected: Effect
) -> None:
    assert _scenario(scenario) is expected
