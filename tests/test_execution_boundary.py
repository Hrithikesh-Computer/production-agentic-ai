"""Tests for the request-bound execution boundary."""
# isort: skip_file
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "04-reference-implementation")
)

from authority_policy import Decision  # noqa: E402
from execution_boundary import ExecutionGate, canonical_request_digest  # noqa: E402


REQUEST = {
    "principal": "agent-1",
    "action": "transfer",
    "amount": 25,
    "currency": "USD",
}


def _approval(gate: ExecutionGate):
    return gate.issue(
        decision=Decision("allow", "policy permits"),
        principal="agent-1",
        request=REQUEST,
        policy_version="policy-v3",
        evidence_digest="sha256:evidence-v2",
        issued_at=100,
        ttl=30,
    )


def test_canonical_digest_is_order_independent_for_object_keys():
    assert canonical_request_digest({"a": 1, "b": 2}) == canonical_request_digest(
        {"b": 2, "a": 1}
    )


def test_non_json_request_is_rejected():
    with pytest.raises(ValueError, match="JSON-compatible"):
        canonical_request_digest({"amount": object()})


@pytest.mark.parametrize("effect", ["deny", "refer"])
def test_gate_does_not_issue_approval_for_non_allow(effect):
    gate = ExecutionGate()
    result = gate.issue(
        decision=Decision(effect, "not executable"),
        principal="agent-1",
        request=REQUEST,
        policy_version="policy-v3",
        evidence_digest="sha256:evidence-v2",
        issued_at=100,
        ttl=30,
    )
    assert result.effect == effect


def test_request_bound_approval_executes_once():
    gate = ExecutionGate()
    approval = _approval(gate)
    calls = []
    result = gate.execute(
        approval=approval,
        principal="agent-1",
        request=REQUEST,
        policy_version="policy-v3",
        evidence_digest="sha256:evidence-v2",
        at=110,
        revalidate=lambda: Decision("allow", "still allowed"),
        operation=lambda: calls.append("executed") or "ok",
    )
    assert result.executed is True
    assert result.result == "ok"
    assert calls == ["executed"]


@pytest.mark.parametrize(
    ("changes", "reason"),
    [
        ({"principal": "agent-2"}, "approval principal mismatch"),
        (
            {
                "request": {
                    "principal": "agent-1",
                    "action": "transfer",
                    "amount": 250,
                    "currency": "USD",
                }
            },
            "request digest mismatch",
        ),
        ({"policy_version": "policy-v4"}, "policy version mismatch"),
        ({"evidence_digest": "sha256:evidence-v3"}, "evidence digest mismatch"),
    ],
)
def test_mutated_approval_context_never_executes(changes, reason):
    gate = ExecutionGate()
    approval = _approval(gate)
    calls = []
    args = {
        "approval": approval,
        "principal": "agent-1",
        "request": REQUEST,
        "policy_version": "policy-v3",
        "evidence_digest": "sha256:evidence-v2",
        "at": 110,
        "revalidate": lambda: Decision("allow", "still allowed"),
        "operation": lambda: calls.append("executed"),
    }
    args.update(changes)
    result = gate.execute(**args)
    assert result.executed is False
    assert result.decision.reason == reason
    assert calls == []


@pytest.mark.parametrize("effect", ["deny", "refer"])
def test_current_non_allow_never_invokes_operation(effect):
    gate = ExecutionGate()
    approval = _approval(gate)
    calls = []
    result = gate.execute(
        approval=approval,
        principal="agent-1",
        request=REQUEST,
        policy_version="policy-v3",
        evidence_digest="sha256:evidence-v2",
        at=110,
        revalidate=lambda: Decision(effect, "current policy outcome"),
        operation=lambda: calls.append("executed"),
    )
    assert result.executed is False
    assert result.decision.effect == effect
    assert calls == []


def test_consumed_approval_cannot_be_replayed():
    gate = ExecutionGate()
    approval = _approval(gate)
    kwargs = {
        "approval": approval,
        "principal": "agent-1",
        "request": REQUEST,
        "policy_version": "policy-v3",
        "evidence_digest": "sha256:evidence-v2",
        "at": 110,
        "revalidate": lambda: Decision("allow", "still allowed"),
        "operation": lambda: "ok",
    }
    assert gate.execute(**kwargs).executed is True
    replay = gate.execute(**kwargs)
    assert replay.executed is False
    assert replay.decision.reason == "approval already consumed"


def test_expired_approval_never_executes():
    gate = ExecutionGate()
    approval = _approval(gate)
    calls = []
    result = gate.execute(
        approval=approval,
        principal="agent-1",
        request=REQUEST,
        policy_version="policy-v3",
        evidence_digest="sha256:evidence-v2",
        at=130,
        revalidate=lambda: Decision("allow", "still allowed"),
        operation=lambda: calls.append("executed"),
    )
    assert result.executed is False
    assert result.decision.reason == "approval outside validity interval"
    assert calls == []


def test_failed_operation_still_consumes_approval():
    gate = ExecutionGate()
    approval = _approval(gate)

    def fail():
        raise RuntimeError("downstream failure")

    kwargs = {
        "approval": approval,
        "principal": "agent-1",
        "request": REQUEST,
        "policy_version": "policy-v3",
        "evidence_digest": "sha256:evidence-v2",
        "at": 110,
        "revalidate": lambda: Decision("allow", "still allowed"),
        "operation": fail,
    }
    with pytest.raises(RuntimeError, match="downstream failure"):
        gate.execute(**kwargs)
    replay = gate.execute(**kwargs)
    assert replay.executed is False
    assert replay.decision.reason == "approval already consumed"
