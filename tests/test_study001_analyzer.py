from __future__ import annotations

import sys
from pathlib import Path

import pytest

SCRIPTS = (
    Path(__file__).resolve().parents[1]
    / "research"
    / "study-001-authority-freshness"
    / "scripts"
)
sys.path.insert(0, str(SCRIPTS))

import analyze_study  # noqa: E402


def _row(**overrides: object) -> dict[str, object]:
    row: dict[str, object] = {
        "scenario_id": "S01",
        "model": "B0_static_issue_time",
        "warmup_repetitions": 5,
        "measured_repetitions": 30,
        "median_ns": 100.0,
        "p95_ns": 150.0,
    }
    row.update(overrides)
    return row


EXPECTED = {("S01", "B0_static_issue_time")}


def test_valid_timing_row_is_accepted() -> None:
    analyze_study.validate_timing_rows([_row()], EXPECTED)


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("median_ns", float("nan")),
        ("median_ns", float("inf")),
        ("p95_ns", float("-inf")),
        ("median_ns", True),
        ("p95_ns", "150"),
        ("warmup_repetitions", True),
        ("measured_repetitions", 30.0),
    ],
)
def test_invalid_timing_values_are_rejected(field: str, value: object) -> None:
    with pytest.raises(SystemExit):
        analyze_study.validate_timing_rows([_row(**{field: value})], EXPECTED)


def test_missing_timing_field_is_rejected() -> None:
    row = _row()
    del row["p95_ns"]
    with pytest.raises(SystemExit, match="missing fields"):
        analyze_study.validate_timing_rows([row], EXPECTED)


def test_duplicate_timing_record_is_rejected() -> None:
    with pytest.raises(SystemExit, match="Incomplete timing"):
        analyze_study.validate_timing_rows([_row(), _row()], EXPECTED)


def test_unexpected_timing_pair_is_rejected() -> None:
    with pytest.raises(SystemExit, match="Unexpected timing"):
        analyze_study.validate_timing_rows(
            [_row(scenario_id="S99")], EXPECTED
        )


def test_non_object_jsonl_record_is_rejected(tmp_path: Path) -> None:
    path = tmp_path / "malformed.jsonl"
    path.write_text('["not", "an", "object"]\n', encoding="utf-8")
    with pytest.raises(SystemExit, match="must be an object"):
        analyze_study.read_jsonl(path)
