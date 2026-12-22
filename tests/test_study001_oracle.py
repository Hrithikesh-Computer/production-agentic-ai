from __future__ import annotations

import inspect
import sys
from pathlib import Path

SCRIPTS = (
    Path(__file__).resolve().parents[1]
    / "research"
    / "study-001-authority-freshness"
    / "scripts"
)
sys.path.insert(0, str(SCRIPTS))

import run_study  # noqa: E402


def _grant() -> dict[str, object]:
    return {
        "principal": "agent-1",
        "action": "read:account",
        "not_before": 0,
        "expires_at": 100,
    }


def _rule(effect: str, priority: int) -> dict[str, object]:
    return {"action": "read:account", "effect": effect, "priority": priority}


def _oracle(rules: list[dict[str, object]]) -> str:
    return run_study.oracle_single(
        _grant(), "agent-1", "read:account", 10, rules
    )


def test_equal_priority_deny_overrides_refer() -> None:
    rules = [_rule("refer", 10), _rule("deny", 10)]
    assert _oracle(rules) == "deny"


def test_equal_priority_refer_overrides_allow() -> None:
    rules = [_rule("allow", 10), _rule("refer", 10)]
    assert _oracle(rules) == "refer"


def test_equal_priority_deny_overrides_allow() -> None:
    rules = [_rule("allow", 10), _rule("deny", 10)]
    assert _oracle(rules) == "deny"


def test_higher_priority_allow_overrides_lower_priority_deny() -> None:
    rules = [_rule("deny", 10), _rule("allow", 20)]
    assert _oracle(rules) == "allow"


def test_higher_priority_deny_overrides_lower_priority_allow() -> None:
    rules = [_rule("allow", 10), _rule("deny", 20)]
    assert _oracle(rules) == "deny"


def test_oracle_single_has_no_implementation_function_dependency() -> None:
    source = inspect.getsource(run_study.oracle_single)
    forbidden = (
        "evaluate_authority",
        "evaluate_aggregate_authority",
        "issue_ticket",
        "use_ticket",
    )
    assert not any(name in source for name in forbidden)
