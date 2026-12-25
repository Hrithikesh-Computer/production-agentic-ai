# ruff: noqa: I001
from __future__ import annotations

import pytest

from four_pillar_demo import run_demo


def test_default_run_generates_advisory_but_does_not_mutate() -> None:
    result = run_demo()

    assert result["provider_mode"] == "deterministic-mock"
    assert result["authority"] == "allow"
    assert result["approval"] == "pending"
    assert result["execution"] == "not_executed"
    assert result["mutation"] is None
    assert result["evaluation"]["provider_calls"] == 1


def test_approved_run_rechecks_authority_then_applies_synthetic_mutation() -> None:
    result = run_demo(approved=True)

    assert result["approval"] == "approved_for_synthetic_demo"
    assert result["execution"] == "allow"
    assert result["mutation"] == {
        "account_id": "synthetic-account-001",
        "status": "reviewed",
    }


def test_revoked_authority_blocks_execution_after_approval() -> None:
    result = run_demo(approved=True, revoke_before_execution=True)

    assert result["approval"] == "approved_for_synthetic_demo"
    assert result["execution"] == "deny"
    assert result["execution_reason"] == "grant revoked"
    assert result["mutation"] is None


def test_telemetry_is_low_cardinality_and_does_not_record_prompt_content() -> None:
    result = run_demo()

    assert result["evaluation"]["spans"] == 1
    assert result["evaluation"]["prompt_recorded_in_span"] is False


def test_revocation_scenario_requires_approval_flag() -> None:
    with pytest.raises(ValueError, match="--revoke requires --approve"):
        run_demo(revoke_before_execution=True)


def test_review_matrix_replays_all_expected_authority_outcomes() -> None:
    from four_pillar_demo import run_review_matrix

    matrix = run_review_matrix()

    assert set(matrix) == {"pending", "approved", "revoked_after_approval"}
    assert matrix["pending"]["approval"] == "pending"
    assert matrix["pending"]["mutation"] is None
    assert matrix["approved"]["execution"] == "allow"
    assert matrix["approved"]["mutation"] is not None
    assert matrix["revoked_after_approval"]["execution"] == "deny"
    assert matrix["revoked_after_approval"]["mutation"] is None
