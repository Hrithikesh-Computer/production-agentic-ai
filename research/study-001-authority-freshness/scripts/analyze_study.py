from __future__ import annotations

import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

STUDY = Path(__file__).resolve().parents[1]
RAW = STUDY / "results" / "latest.jsonl"
sys.path.insert(0, str(STUDY / "scripts"))
from validate_corpus import validate_corpus  # noqa: E402

EXPECTED_MODELS = {
    "B0_static_issue_time",
    "B1_current_per_action",
    "B2_independent_aggregate",
    "B3_repository_aggregate",
    "B4_repository_ticket_lifecycle",
}
EFFECTS = {"allow", "deny", "refer"}


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    try:
        return [
            json.loads(line)
            for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Cannot read valid JSONL from {path}: {exc}") from exc


def main() -> int:
    if not RAW.exists():
        raise SystemExit(
            "Missing results/latest.jsonl; run scripts/run_study.py first."
        )

    corpus_path = STUDY / "scenarios.json"
    try:
        corpus = json.loads(corpus_path.read_text(encoding="utf-8"))
        validate_corpus(corpus)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        raise SystemExit(f"Invalid scenario corpus: {exc}") from exc

    scenarios = {scenario["id"]: scenario for scenario in corpus["scenarios"]}
    expected_pairs = {
        (scenario_id, model)
        for scenario_id in scenarios
        for model in EXPECTED_MODELS
    }
    rows = read_jsonl(RAW)
    if len(rows) != len(expected_pairs):
        raise SystemExit(
            f"Expected {len(expected_pairs)} raw observations, found {len(rows)}."
        )

    seen: set[tuple[str, str]] = set()
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        required = {
            "scenario_id",
            "scenario_class",
            "model",
            "expected",
            "policy_expected",
            "actual",
            "correct",
            "error",
            "elapsed_ns",
        }
        missing = required - row.keys()
        if missing:
            raise SystemExit(f"Observation missing fields: {sorted(missing)}")
        key = (row["scenario_id"], row["model"])
        if key in seen:
            raise SystemExit(f"Duplicate observation: {key}")
        seen.add(key)
        if key not in expected_pairs:
            raise SystemExit(f"Unexpected scenario/model pair: {key}")
        scenario = scenarios[row["scenario_id"]]
        if row["scenario_class"] != scenario["class"]:
            raise SystemExit(f"Scenario class mismatch: {key}")
        if row["expected"] != scenario["expected_by_model"][row["model"]]:
            raise SystemExit(f"Model expectation differs from corpus: {key}")
        if row["policy_expected"] != scenario["expected"]:
            raise SystemExit(f"Policy expectation differs from corpus: {key}")
        if row["actual"] not in EFFECTS | {"exception"}:
            raise SystemExit(f"Invalid actual outcome: {key}")
        if not isinstance(row["correct"], bool):
            raise SystemExit(f"Correctness flag must be boolean: {key}")
        if row["correct"] != (row["actual"] == row["expected"]):
            raise SystemExit(f"Inconsistent correctness flag: {key}")
        if not isinstance(row["elapsed_ns"], int) or row["elapsed_ns"] < 0:
            raise SystemExit(f"Invalid elapsed_ns: {key}")
        if row["actual"] == "exception" and not row["error"]:
            raise SystemExit(f"Exception outcome missing error detail: {key}")
        grouped[row["model"]].append(row)

    if seen != expected_pairs:
        missing_pairs = sorted(expected_pairs - seen)
        raise SystemExit(f"Incomplete scenario/model matrix: {missing_pairs}")
    if set(grouped) != EXPECTED_MODELS:
        raise SystemExit(f"Unexpected model set: {sorted(grouped)}")

    print(
        "| Model | Model-contract matches | Policy matches | Total | Unsafe allows "
        "| Valid-control rejections | Referral mismatches |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|")
    for model, items in grouped.items():
        correct = sum(item["correct"] for item in items)
        policy_correct = sum(
            item["actual"] == item["policy_expected"] for item in items
        )
        unsafe = sum(
            item["actual"] == "allow" and item["policy_expected"] == "deny"
            for item in items
        )
        valid_rejections = sum(
            item["actual"] != "allow" and item["policy_expected"] == "allow"
            for item in items
        )
        referral = sum(
            item["actual"] != "refer" and item["policy_expected"] == "refer"
            for item in items
        )
        print(
            f"| {model} | {correct}/{len(items)} | {policy_correct}/{len(items)} "
            f"| {len(items)} | {unsafe} | {valid_rejections} | {referral} |"
        )
        for item in items:
            if not item["correct"]:
                print(
                    f"  MISMATCH {item['scenario_id']}: expected={item['expected']} "
                    f"actual={item['actual']} error={item['error']}"
                )

    timing_path = STUDY / "results" / "latest-timing.jsonl"
    if timing_path.exists():
        timing_rows = read_jsonl(timing_path)
        timing_seen: set[tuple[str, str]] = set()
        for row in timing_rows:
            required_timing_fields = {
                "scenario_id",
                "model",
                "warmup_repetitions",
                "measured_repetitions",
                "median_ns",
                "p95_ns",
            }
            missing_timing_fields = required_timing_fields - row.keys()
            if missing_timing_fields:
                missing = sorted(missing_timing_fields)
                raise SystemExit(
                    f"Timing observation missing fields: {missing}"
                )
            if not isinstance(row["scenario_id"], str) or not isinstance(
                row["model"], str
            ):
                raise SystemExit("Timing scenario_id and model must be strings.")
            key = (row["scenario_id"], row["model"])
            if key in timing_seen:
                raise SystemExit(f"Duplicate timing observation: {key}")
            timing_seen.add(key)
            if key not in expected_pairs:
                raise SystemExit(f"Unexpected timing scenario/model pair: {key}")
            required_timing = {
                "warmup_repetitions",
                "measured_repetitions",
                "median_ns",
                "p95_ns",
            }
            if required_timing - row.keys():
                raise SystemExit(f"Incomplete timing observation: {key}")
            for field, expected_count in (
                ("warmup_repetitions", 5),
                ("measured_repetitions", 30),
            ):
                value = row[field]
                if (
                    not isinstance(value, int)
                    or isinstance(value, bool)
                    or value != expected_count
                ):
                    raise SystemExit(f"Invalid {field}: {key}")
            for field in ("median_ns", "p95_ns"):
                value = row[field]
                if (
                    not isinstance(value, (int, float))
                    or isinstance(value, bool)
                    or not statistics.isfinite(value)
                    or value < 0
                ):
                    raise SystemExit(f"Invalid {field}: {key}")
        if timing_seen != expected_pairs or len(timing_rows) != len(expected_pairs):
            raise SystemExit("Incomplete timing scenario/model matrix.")

        timing_grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for row in timing_rows:
            timing_grouped[row["model"]].append(row)
        print("\nTiming diagnostics (nanoseconds; 5 warm-ups, 30 repetitions):")
        print("| Model | Scenario runs | Median of medians | Worst scenario p95 |")
        print("|---|---:|---:|---:|")
        for model, items in timing_grouped.items():
            medians = [item["median_ns"] for item in items]
            p95s = [item["p95_ns"] for item in items]
            print(
                f"| {model} | {len(items)} | "
                f"{statistics.median(medians):.0f} | {max(p95s):.0f} |"
            )

    print(
        "\nInterpretation: descriptive counts over a finite synthetic corpus only; "
        "no population or production-security inference."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
