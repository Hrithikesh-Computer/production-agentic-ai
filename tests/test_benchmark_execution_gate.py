from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


def test_execution_gate_benchmark_emits_expected_semantic_matrix() -> None:
    root = Path(__file__).resolve().parents[1]
    completed = subprocess.run(
        [sys.executable, "scripts/benchmark_execution_gate.py"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    )
    result = json.loads(completed.stdout)
    assert result["classification"].startswith("deterministic semantic fixture")
    assert result["case_count"] == 11
    assert result["conformant_cases"] == 11
    cases = {row["id"]: row for row in result["cases"]}
    assert cases["revoked-after-planning"]["baseline_operation_invocations"] == 1
    assert cases["revoked-after-planning"]["execution_gate_operation_invocations"] == 0
    assert cases["approval-expired"]["execution_gate_operation_invocations"] == 0
    assert cases["request-digest-mismatch"]["execution_gate_operation_invocations"] == 0
    assert cases["replay-after-success"]["baseline_operation_invocations"] == 2
    assert cases["replay-after-success"]["execution_gate_operation_invocations"] == 1