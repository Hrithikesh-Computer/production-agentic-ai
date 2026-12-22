from __future__ import annotations

import json
import statistics
from collections import defaultdict
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
RAW = STUDY / "results" / "latest.jsonl"


def main() -> int:
    if not RAW.exists():
        raise SystemExit(
            "Missing results/latest.jsonl; run scripts/run_study.py first."
        )
    rows = [
        json.loads(line)
        for line in RAW.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    if not rows:
        raise SystemExit("No observations found in results/latest.jsonl.")
    seen: set[tuple[str, str]] = set()
    grouped: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        required = {"scenario_id", "scenario_class", "model", "expected",
                    "policy_expected", "actual", "correct", "error", "elapsed_ns"}
        missing = required - row.keys()
        if missing:
            raise SystemExit(f"Observation missing fields: {sorted(missing)}")
        key = (row["scenario_id"], row["model"])
        if key in seen:
            raise SystemExit(f"Duplicate observation: {key}")
        seen.add(key)
        if row["expected"] not in {"allow", "deny", "refer"}:
            raise SystemExit(f"Invalid model expectation: {key}")
        if row["policy_expected"] not in {"allow", "deny", "refer"}:
            raise SystemExit(f"Invalid policy expectation: {key}")
        if row["correct"] != (row["actual"] == row["expected"]):
            raise SystemExit(f"Inconsistent correctness flag: {key}")
        grouped[row["model"]].append(row)
    expected_models = {
        "B0_static_issue_time",
        "B1_current_per_action",
        "B2_independent_aggregate",
        "B3_repository_aggregate",
        "B4_repository_ticket_lifecycle",
    }
    if set(grouped) != expected_models:
        raise SystemExit(f"Unexpected model set: {sorted(grouped)}")
    scenario_ids = {row["scenario_id"] for row in rows}
    if len(rows) != len(scenario_ids) * len(expected_models):
        raise SystemExit("Incomplete scenario/model matrix in raw results.")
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
        timing_rows = [
            json.loads(line)
            for line in timing_path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        timing_grouped: dict[str, list[dict]] = defaultdict(list)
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
