"""Deterministic comparison of issue-time and execution-time authorization.

Run from the repository root: python scripts/benchmark_execution_gate.py
This is a semantic fixture, not a latency or production benchmark.
"""
from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, TypedDict, cast

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "04-reference-implementation"))

from authority_policy import Decision, Effect  # noqa: E402, I001
from execution_boundary import ExecutionApproval, ExecutionGate  # noqa: E402, I001

REQUEST = {"principal": "agent-1", "action": "transfer", "amount": 25}
PRINCIPAL, POLICY, EVIDENCE = "agent-1", "policy-v1", "evidence-v1"


@dataclass(frozen=True)
class Scenario:
    id: str
    issue_effect: str = "allow"
    current_effect: str = "allow"
    revoked: bool = False
    at: int = 110
    principal: str = PRINCIPAL
    request: dict[str, Any] | None = None
    policy_version: str = POLICY
    evidence_digest: str = EVIDENCE
    replay: bool = False


class BenchmarkRow(TypedDict):
    id: str
    baseline_operation_invocations: int
    execution_gate_operation_invocations: int
    expected_baseline_invocations: int
    expected_gate_invocations: int


def baseline(scenario: Scenario) -> int:
    """Deliberately weak one-time authorization with no execution recheck/binding."""
    issue_decision = Decision(cast(Effect, scenario.issue_effect), "issue-time outcome")
    if issue_decision.effect != "allow":
        return 0
    return 2 if scenario.replay else 1


def gated(scenario: Scenario) -> int:
    gate = ExecutionGate()
    approval = gate.issue(
        decision=Decision(cast(Effect, scenario.issue_effect), "issue-time outcome"),
        principal=PRINCIPAL,
        request=REQUEST,
        policy_version=POLICY,
        evidence_digest=EVIDENCE,
        issued_at=100,
        ttl=30,
    )
    if not isinstance(approval, ExecutionApproval):
        return 0
    current = Decision(
        "deny" if scenario.revoked else cast(Effect, scenario.current_effect),
        "revoked before execution" if scenario.revoked else "execution-time outcome",
    )
    calls: list[str] = []

    def execute_once() -> None:
        gate.execute(
            approval=approval,
            principal=scenario.principal,
            request=scenario.request if scenario.request is not None else REQUEST,
            policy_version=scenario.policy_version,
            evidence_digest=scenario.evidence_digest,
            at=scenario.at,
            revalidate=lambda: current,
            operation=lambda: calls.append("executed"),
        )

    execute_once()
    if scenario.replay:
        execute_once()
    return len(calls)


def main() -> int:
    scenarios = [
        Scenario("unchanged-allow"),
        Scenario("revoked-after-planning", revoked=True),
        Scenario("policy-changed-to-deny", current_effect="deny"),
        Scenario("policy-changed-to-refer", current_effect="refer"),
        Scenario("not-authorized-at-issue", issue_effect="deny"),
        Scenario("approval-expired", at=130),
        Scenario("principal-mismatch", principal="agent-2"),
        Scenario("request-digest-mismatch", request={**REQUEST, "amount": 250}),
        Scenario("policy-version-mismatch", policy_version="policy-v2"),
        Scenario("evidence-digest-mismatch", evidence_digest="evidence-v2"),
        Scenario("replay-after-success", replay=True),
    ]
    expected = {
        "unchanged-allow": (1, 1),
        "revoked-after-planning": (1, 0),
        "policy-changed-to-deny": (1, 0),
        "policy-changed-to-refer": (1, 0),
        "not-authorized-at-issue": (0, 0),
        "approval-expired": (1, 0),
        "principal-mismatch": (1, 0),
        "request-digest-mismatch": (1, 0),
        "policy-version-mismatch": (1, 0),
        "evidence-digest-mismatch": (1, 0),
        "replay-after-success": (2, 1),
    }
    rows: list[BenchmarkRow] = []
    for scenario in scenarios:
        baseline_count = baseline(scenario)
        gate_count = gated(scenario)
        expected_baseline, expected_gate = expected[scenario.id]
        rows.append({
            "id": scenario.id,
            "baseline_operation_invocations": baseline_count,
            "execution_gate_operation_invocations": gate_count,
            "expected_baseline_invocations": expected_baseline,
            "expected_gate_invocations": expected_gate,
        })
    output = {
        "classification": (
            "deterministic semantic fixture; not production efficacy, latency, "
            "or distributed replay evidence"
        ),
        "case_count": len(rows),
        "baseline_total_operation_invocations": sum(
            row["baseline_operation_invocations"] for row in rows
        ),
        "execution_gate_total_operation_invocations": sum(
            row["execution_gate_operation_invocations"] for row in rows
        ),
        "conformant_cases": sum(
            row["baseline_operation_invocations"]
            == row["expected_baseline_invocations"]
            and row["execution_gate_operation_invocations"]
            == row["expected_gate_invocations"]
            for row in rows
        ),
        "cases": rows,
    }
    print(json.dumps(output, indent=2))
    return 0 if output["conformant_cases"] == len(rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())