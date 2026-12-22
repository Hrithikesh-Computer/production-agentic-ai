from __future__ import annotations

import json
from pathlib import Path
from typing import Any

EFFECTS = {"allow", "deny", "refer"}
MODEL_NAMES = {
    "B0_static_issue_time",
    "B1_current_per_action",
    "B2_independent_aggregate",
    "B3_repository_aggregate",
    "B4_repository_ticket_lifecycle",
}
SCENARIO_FIELDS = {
    "id",
    "class",
    "principal",
    "actions",
    "issue_at",
    "use_at",
    "ticket_ttl",
    "issue_grants",
    "current_grants",
    "issue_rules",
    "current_rules",
    "constraints",
    "expected",
    "expected_by_model",
}
GRANT_FIELDS = {"principal", "action", "not_before", "expires_at"}
RULE_FIELDS = {"action", "effect", "priority"}
CONSTRAINT_FIELDS = {"actions", "reason"}


def is_integer(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def validate_grant(
    scenario_id: str, action: str, grant: Any, label: str
) -> None:
    if not isinstance(grant, dict) or not GRANT_FIELDS <= set(grant):
        raise ValueError(
            f"{scenario_id}: {label}[{action}] missing required grant fields"
        )
    for key in ("principal", "action"):
        if not isinstance(grant[key], str) or not grant[key].strip():
            raise ValueError(
                f"{scenario_id}: {label}[{action}] {key} must be non-empty"
            )
    if grant["action"] != action:
        raise ValueError(f"{scenario_id}: {label}[{action}] action mismatch")
    if not is_integer(grant["not_before"]) or not is_integer(
        grant["expires_at"]
    ):
        raise ValueError(f"{scenario_id}: {label}[{action}] invalid timestamps")
    if grant["expires_at"] <= grant["not_before"]:
        raise ValueError(f"{scenario_id}: {label}[{action}] invalid interval")
    revoked_at = grant.get("revoked_at")
    if revoked_at is not None and not is_integer(revoked_at):
        raise ValueError(f"{scenario_id}: {label}[{action}] invalid revoked_at")


def validate_corpus(payload: dict[str, Any]) -> None:
    if payload.get("study_id") != "PAA-RS-001":
        raise ValueError("unexpected study_id")
    if payload.get("protocol_version") != "0.4.0":
        raise ValueError("expected protocol_version 0.4.0")

    scenarios = payload.get("scenarios")
    if not isinstance(scenarios, list) or len(scenarios) != 18:
        raise ValueError("version 0.4.0 requires exactly 18 scenarios")

    seen: set[str] = set()
    for index, scenario in enumerate(scenarios):
        if not isinstance(scenario, dict):
            raise ValueError(f"scenario[{index}] must be an object")
        scenario_id = scenario.get("id")
        if (
            not isinstance(scenario_id, str)
            or not scenario_id.strip()
            or scenario_id in seen
        ):
            raise ValueError(f"missing or duplicate scenario id: {scenario_id!r}")
        seen.add(scenario_id)

        missing = SCENARIO_FIELDS - set(scenario)
        if missing:
            raise ValueError(
                f"{scenario_id}: missing fields {sorted(missing)}"
            )
        for key in ("class", "principal"):
            if not isinstance(scenario[key], str) or not scenario[key].strip():
                raise ValueError(f"{scenario_id}: {key} must be non-empty")

        actions = scenario["actions"]
        if (
            not isinstance(actions, list)
            or not actions
            or any(not isinstance(action, str) or not action.strip()
                   for action in actions)
            or len(actions) != len(set(actions))
        ):
            raise ValueError(
                f"{scenario_id}: actions must be a unique string list"
            )

        for key in ("issue_at", "use_at", "ticket_ttl"):
            if not is_integer(scenario[key]):
                raise ValueError(f"{scenario_id}: {key} must be an integer")
        if scenario["ticket_ttl"] <= 0:
            raise ValueError(f"{scenario_id}: ticket_ttl must be positive")

        for label in ("issue_grants", "current_grants"):
            grants = scenario[label]
            if not isinstance(grants, dict) or not set(grants) <= set(actions):
                raise ValueError(f"{scenario_id}: invalid {label} keys")
            for action, grant in grants.items():
                validate_grant(scenario_id, action, grant, label)

        for label in ("issue_rules", "current_rules"):
            rules = scenario[label]
            if not isinstance(rules, list):
                raise ValueError(f"{scenario_id}: {label} must be a list")
            for rule in rules:
                if not isinstance(rule, dict) or not RULE_FIELDS <= set(rule):
                    raise ValueError(f"{scenario_id}: malformed rule in {label}")
                if (
                    not isinstance(rule["action"], str)
                    or rule["action"] not in actions
                    or rule["effect"] not in EFFECTS
                    or not is_integer(rule["priority"])
                ):
                    raise ValueError(f"{scenario_id}: invalid rule in {label}")

        constraints = scenario["constraints"]
        if not isinstance(constraints, list):
            raise ValueError(f"{scenario_id}: constraints must be a list")
        for constraint in constraints:
            if (
                not isinstance(constraint, dict)
                or not CONSTRAINT_FIELDS <= set(constraint)
            ):
                raise ValueError(f"{scenario_id}: malformed constraint")
            constraint_actions = constraint["actions"]
            if (
                not isinstance(constraint_actions, list)
                or not constraint_actions
                or any(action not in actions for action in constraint_actions)
                or len(constraint_actions) != len(set(constraint_actions))
                or not isinstance(constraint["reason"], str)
                or not constraint["reason"].strip()
            ):
                raise ValueError(f"{scenario_id}: invalid constraint")

        if scenario["expected"] not in EFFECTS:
            raise ValueError(f"{scenario_id}: invalid policy expectation")
        expected = scenario["expected_by_model"]
        if (
            not isinstance(expected, dict)
            or set(expected) != MODEL_NAMES
            or any(value not in EFFECTS for value in expected.values())
        ):
            raise ValueError(
                f"{scenario_id}: expected_by_model must contain B0-B4"
            )


def main() -> int:
    path = Path(__file__).resolve().parents[1] / "scenarios.json"
    payload = json.loads(path.read_text(encoding="utf-8"))
    validate_corpus(payload)
    print(
        f"Study 001 corpus valid: {len(payload['scenarios'])} "
        f"scenarios x {len(MODEL_NAMES)} models"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
