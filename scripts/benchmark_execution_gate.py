"""Deterministic comparison of one-time authorization and execution-time revalidation.

Run from the repository root: python scripts/benchmark_execution_gate.py
This is a semantic fixture, not a latency or production benchmark.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import TypedDict, cast

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "04-reference-implementation"))

from authority_policy import Decision, Effect  # noqa: E402, I001
from execution_boundary import ExecutionApproval, ExecutionGate  # noqa: E402, I001

class BenchmarkRow(TypedDict):
    id: str
    baseline_operation_invoked: bool
    execution_gate_operation_invoked: bool


REQUEST = {"principal": "agent-1", "action": "transfer", "amount": 25}
PRINCIPAL, POLICY, EVIDENCE = "agent-1", "policy-v1", "evidence-v1"


def baseline(issue_effect: str, current_effect: str, revoked: bool) -> bool:
    """One-time authorization: deliberately does not re-check current state."""
    if Decision(cast(Effect, issue_effect), "issue-time outcome").effect != "allow":
        return False
    _ = current_effect, revoked
    return True


def gated(issue_effect: str, current_effect: str, revoked: bool) -> bool:
    gate = ExecutionGate()
    approval = gate.issue(
        decision=Decision(cast(Effect, issue_effect), "issue-time outcome"),
        principal=PRINCIPAL,
        request=REQUEST,
        policy_version=POLICY,
        evidence_digest=EVIDENCE,
        issued_at=100,
        ttl=30,
    )
    if not isinstance(approval, ExecutionApproval):
        return False
    if revoked:
        current = Decision("deny", "grant revoked before execution")
    else:
        current = Decision(cast(Effect, current_effect), "execution-time outcome")
    calls: list[str] = []
    result = gate.execute(
        approval=approval,
        principal=PRINCIPAL,
        request=REQUEST,
        policy_version=POLICY,
        evidence_digest=EVIDENCE,
        at=110,
        revalidate=lambda: current,
        operation=lambda: calls.append("executed"),
    )
    return result.executed and calls == ["executed"]


def main() -> int:
    cases = [
        ("unchanged-allow", "allow", "allow", False),
        ("revoked-after-planning", "allow", "allow", True),
        ("policy-changed-to-deny", "allow", "deny", False),
        ("policy-changed-to-refer", "allow", "refer", False),
        ("not-authorized-at-issue", "deny", "allow", False),
    ]
    rows: list[BenchmarkRow] = [
        {
            "id": name,
            "baseline_operation_invoked": baseline(issue, current, revoked),
            "execution_gate_operation_invoked": gated(issue, current, revoked),
        }
        for name, issue, current, revoked in cases
    ]
    output = {
        "classification": (
            "deterministic semantic fixture; not production efficacy or latency"
        ),
        "case_count": len(rows),
        "baseline_invocations": sum(
            row["baseline_operation_invoked"] for row in rows
        ),
        "gate_invocations": sum(
            row["execution_gate_operation_invoked"] for row in rows
        ),
        "cases": rows,
    }
    print(json.dumps(output, indent=2))
    expected = {
        "unchanged-allow": (True, True),
        "revoked-after-planning": (True, False),
        "policy-changed-to-deny": (True, False),
        "policy-changed-to-refer": (True, False),
        "not-authorized-at-issue": (False, False),
    }
    actual = {
        row["id"]: (
            row["baseline_operation_invoked"],
            row["execution_gate_operation_invoked"],
        )
        for row in rows
    }
    return 0 if actual == expected else 1


if __name__ == "__main__":
    raise SystemExit(main())
