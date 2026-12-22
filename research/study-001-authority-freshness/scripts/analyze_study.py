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
    grouped: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        grouped[row["model"]].append(row)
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
