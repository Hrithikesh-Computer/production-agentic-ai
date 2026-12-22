from __future__ import annotations

import hashlib
import json
import platform
import statistics
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
STUDY = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "04-reference-implementation"))
from authority_policy import (  # noqa: E402
    AggregationConstraint,
    Grant,
    PolicyRule,
    Ticket,
    evaluate_aggregate_authority,
    issue_ticket,
    use_ticket,
)

RUNNER_VERSION = "0.3.0"
EFFECTS = {"allow", "deny", "refer"}
MODEL_NAMES = (
    "B0_static_issue_time",
    "B1_current_per_action",
    "B2_independent_aggregate",
    "B3_repository_aggregate",
    "B4_repository_ticket_lifecycle",
)


def make_grant(raw: dict[str, Any] | None) -> Grant | None:
    return None if raw is None else Grant(**raw)


def make_rules(raw: list[dict[str, Any]]) -> list[PolicyRule]:
    return [PolicyRule(**item) for item in raw]


def make_constraints(raw: list[dict[str, Any]]) -> list[AggregationConstraint]:
    return [
        AggregationConstraint(frozenset(item["actions"]), item["reason"])
        for item in raw
    ]


def combine(
    effects: list[str],
    constraints: list[dict[str, Any]],
    actions: set[str],
) -> str:
    if "deny" in effects:
        return "deny"
    if any(set(c["actions"]).issubset(actions) for c in constraints):
        return "deny"
    if "refer" in effects:
        return "refer"
    return "allow"


# Independent decision oracle: deliberately does not import implementation functions.
def oracle_single(
    grant: dict[str, Any] | None,
    principal: str,
    action: str,
    at: int,
    rules: list[dict[str, Any]],
) -> str:
    if grant is None or grant["principal"] != principal or grant["action"] != action:
        return "deny"
    if at < grant["not_before"] or at >= grant["expires_at"]:
        return "deny"
    revoked_at = grant.get("revoked_at")
    if revoked_at is not None and at >= revoked_at:
        return "deny"
    matching = [rule for rule in rules if rule["action"] == action]
    if not matching:
        return "deny"
    priority = max(rule["priority"] for rule in matching)
    effects = {rule["effect"] for rule in matching if rule["priority"] == priority}
    if "deny" in effects:
        return "deny"
    if "refer" in effects:
        return "refer"
    return "allow"


def oracle_model(scenario: dict[str, Any], mode: str) -> str:
    actions = set(scenario["actions"])
    effects = []
    for action in sorted(actions):
        if mode == "static":
            grant = scenario["issue_grants"].get(action)
            rules = scenario["issue_rules"]
            at = scenario["issue_at"]
        else:
            grant = scenario["current_grants"].get(action)
            rules = scenario["current_rules"]
            at = scenario["use_at"]
        effects.append(oracle_single(grant, scenario["principal"], action, at, rules))
    if mode == "static":
        # Deliberately static baseline: no current-state recheck and no
        # aggregate-aware enforcement.
        return combine(effects, [], actions)
    if mode == "per_action":
        if "deny" in effects:
            return "deny"
        return "refer" if "refer" in effects else "allow"
    return combine(effects, scenario["constraints"], actions)


def implementation_aggregate(scenario: dict[str, Any]) -> str:
    grants = {
        action: converted
        for action, grant in scenario["current_grants"].items()
        if (converted := make_grant(grant)) is not None
    }
    decision = evaluate_aggregate_authority(
        grants_by_action=grants,
        principal=scenario["principal"],
        actions=set(scenario["actions"]),
        at=scenario["use_at"],
        rules=make_rules(scenario["current_rules"]),
        aggregation_constraints=make_constraints(scenario["constraints"]),
    )
    return decision.effect


def implementation_tickets(scenario: dict[str, Any]) -> str:
    effects: list[str] = []
    for action in sorted(set(scenario["actions"])):
        issued = issue_ticket(
            grant=make_grant(scenario["issue_grants"].get(action)),
            principal=scenario["principal"],
            action=action,
            at=scenario["issue_at"],
            rules=make_rules(scenario["issue_rules"]),
            ttl=scenario["ticket_ttl"],
        )
        if not isinstance(issued, Ticket):
            effects.append(issued.effect)
            continue
        used = use_ticket(
            ticket=issued,
            current_grant=make_grant(scenario["current_grants"].get(action)),
            principal=scenario["principal"],
            action=action,
            at=scenario["use_at"],
            rules=make_rules(scenario["current_rules"]),
        )
        effects.append(used.effect)
    return combine(effects, scenario["constraints"], set(scenario["actions"]))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git_value(*args: str) -> str | None:
    try:
        return subprocess.check_output(
            ["git", *args], cwd=ROOT, text=True, stderr=subprocess.DEVNULL
        ).strip()
    except Exception:
        return None


def validate_corpus(payload: dict[str, Any]) -> None:
    if payload.get("study_id") != "PAA-RS-001":
        raise ValueError("Unexpected study_id")
    scenarios = payload.get("scenarios")
    if not isinstance(scenarios, list) or not scenarios:
        raise ValueError("scenarios must be a non-empty list")
    seen: set[str] = set()
    for scenario in scenarios:
        scenario_id = scenario.get("id")
        if not isinstance(scenario_id, str) or not scenario_id or scenario_id in seen:
            raise ValueError(f"Missing or duplicate scenario id: {scenario_id!r}")
        seen.add(scenario_id)
        if scenario.get("expected") not in EFFECTS:
            raise ValueError(f"{scenario_id}: invalid overall expected outcome")
        expected = scenario.get("expected_by_model")
        if not isinstance(expected, dict) or set(expected) != set(MODEL_NAMES):
            raise ValueError(
                f"{scenario_id}: expected_by_model must define all five models"
            )
        if any(value not in EFFECTS for value in expected.values()):
            raise ValueError(f"{scenario_id}: invalid model-specific expected outcome")
        if not scenario.get("actions"):
            raise ValueError(f"{scenario_id}: actions must not be empty")


def main() -> int:
    scenario_path = STUDY / "scenarios.json"
    payload = json.loads(scenario_path.read_text(encoding="utf-8"))
    validate_corpus(payload)
    results_path = STUDY / "results"
    results_path.mkdir(exist_ok=True)
    output = results_path / "latest.jsonl"
    manifest_path = results_path / "latest-manifest.json"
    timing_output = results_path / "latest-timing.jsonl"
    models = {
        "B0_static_issue_time": lambda s: oracle_model(s, "static"),
        "B1_current_per_action": lambda s: oracle_model(s, "per_action"),
        "B2_independent_aggregate": lambda s: oracle_model(s, "aggregate"),
        "B3_repository_aggregate": implementation_aggregate,
        "B4_repository_ticket_lifecycle": implementation_tickets,
    }
    rows = []
    with output.open("w", encoding="utf-8") as stream:
        for scenario in payload["scenarios"]:
            for model, evaluate in models.items():
                started = time.perf_counter_ns()
                error = None
                try:
                    actual = evaluate(scenario)
                    if actual not in EFFECTS:
                        raise ValueError(f"invalid effect: {actual}")
                except Exception as exc:
                    actual = "exception"
                    error = f"{type(exc).__name__}: {exc}"
                elapsed = time.perf_counter_ns() - started
                expected = scenario["expected_by_model"][model]
                row = {
                    "scenario_id": scenario["id"],
                    "scenario_class": scenario["class"],
                    "model": model,
                    "expected": expected,
                    "policy_expected": scenario["expected"],
                    "actual": actual,
                    "correct": actual == expected,
                    "error": error,
                    "elapsed_ns": elapsed,
                }
                rows.append(row)
                stream.write(json.dumps(row, sort_keys=True) + "\n")
    # Timing is a separate diagnostic pass, not a correctness sample.
    timing_rows = []
    with timing_output.open("w", encoding="utf-8") as timing_stream:
        for scenario in payload["scenarios"]:
            for model, evaluate in models.items():
                for _ in range(5):
                    evaluate(scenario)
                samples = []
                for _ in range(30):
                    started = time.perf_counter_ns()
                    evaluate(scenario)
                    samples.append(time.perf_counter_ns() - started)
                ordered = sorted(samples)
                p95_index = min(len(ordered) - 1, int(0.95 * len(ordered)))
                timing = {
                    "scenario_id": scenario["id"],
                    "model": model,
                    "warmup_repetitions": 5,
                    "measured_repetitions": len(samples),
                    "median_ns": statistics.median(samples),
                    "p95_ns": ordered[p95_index],
                }
                timing_rows.append(timing)
                timing_stream.write(json.dumps(timing, sort_keys=True) + "\n")

    manifest = {
        "study_id": payload["study_id"],
        "runner_version": RUNNER_VERSION,
        "schema_version": payload["schema_version"],
        "scenario_count": len(payload["scenarios"]),
        "model_count": len(models),
        "observation_count": len(rows),
        "python": sys.version,
        "platform": platform.platform(),
        "architecture": platform.machine(),
        "commit": git_value("rev-parse", "HEAD"),
        "working_tree": git_value("status", "--porcelain"),
        "command": "python research/study-001-authority-freshness/scripts/run_study.py",
        "scenario_sha256": sha256(scenario_path),
        "runner_sha256": sha256(Path(__file__)),
        "analyzer_sha256": sha256(STUDY / "scripts" / "analyze_study.py"),
        "protocol_sha256": sha256(STUDY / "protocol.md"),
        "preregistration_sha256": sha256(STUDY / "preregistration.yaml"),
        "dependency_lock_sha256": sha256(ROOT / "requirements-dev.lock"),
        "raw_results_sha256": sha256(output),
        "timing_results_sha256": sha256(timing_output),
        "timing_warmup_repetitions": 5,
        "timing_measured_repetitions": 30,
        "oracle": (
            "independent decision procedure plus manually reviewed "
            "model-specific expectations"
        ),
        "warning": (
            "Finite synthetic conformance corpus; not a population estimate "
            "or production security evaluation."
        ),
    }
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    correct = sum(row["correct"] for row in rows)
    print(
        f"observations={len(rows)} correct={correct} "
        f"mismatches={len(rows) - correct}"
    )
    print(
        f"raw={output.relative_to(ROOT)} timing={timing_output.relative_to(ROOT)} "
        f"manifest={manifest_path.relative_to(ROOT)}"
    )
    return 0 if correct == len(rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
