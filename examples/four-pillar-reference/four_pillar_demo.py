# mypy: disable-error-code=import-not-found
"""Runnable, offline reference connecting the portfolio's four engineering pillars.

The provider is deterministic and synthetic. No live LLM, CRM, telemetry backend,
or external service is contacted. The model response is informational only; it
never grants authority or selects the write operation.
"""
from __future__ import annotations

import argparse
import json
import sys
from contextlib import contextmanager
from dataclasses import replace
from pathlib import Path
from typing import Any

from llm_resilience import CanonicalRequest  # type: ignore[import-not-found]
from llm_resilience.inhouse_adapter import (
    InHouseChatAdapter,  # type: ignore[import-not-found]
)
from llm_resilience.observability import (
    InstrumentedTransport,  # type: ignore[import-not-found]
)
from llm_resilience.policy import CapabilityRegistry  # type: ignore[import-not-found]
from llm_resilience.transport import Transport  # type: ignore[import-not-found]

ROOT = Path(__file__).resolve().parents[2]
AUTHORITY_PATH = ROOT / "04-reference-implementation"
if str(AUTHORITY_PATH) not in sys.path:
    sys.path.insert(0, str(AUTHORITY_PATH))

from authority_policy import (  # noqa: E402
    Decision,
    Grant,
    PolicyRule,
    evaluate_authority,
    issue_ticket,
    use_ticket,
)

DEMO_DIR = Path(__file__).resolve().parent
PRINCIPAL = "demo-agent"
ACTION = "crm:update:status"
TRACE_ID = "demo-trace-0001"


class DeterministicTransport(Transport):
    """Offline provider substitute with a fixed response and no network access."""

    def __init__(self) -> None:
        self.calls: list[dict[str, Any]] = []

    def post(self, url: str, payload: dict[str, Any]) -> dict[str, Any]:
        self.calls.append({"path": url, "model": payload.get("model")})
        return {
            "choices": [
                {
                    "message": {
                        "role": "assistant",
                        "content": (
                            "A status review is recommended before changing "
                            "the account."
                        ),
                    },
                    "finish_reason": "stop",
                }
            ],
            "usage": {
                "prompt_tokens": 18,
                "completion_tokens": 13,
                "total_tokens": 31,
            },
        }


class RecordingSpan:
    def __init__(self, name: str, records: list[dict[str, Any]]) -> None:
        self.record: dict[str, Any] = {"name": name, "attributes": {}}
        records.append(self.record)

    def set_attribute(self, key: str, value: Any) -> None:
        self.record["attributes"][key] = value


class RecordingTracer:
    """Minimal tracer contract for exercising InstrumentedTransport locally."""

    def __init__(self) -> None:
        self.spans: list[dict[str, Any]] = []

    @contextmanager
    def start_as_current_span(self, name: str):
        span = RecordingSpan(name, self.spans)
        yield span


def run_demo(
    *, approved: bool = False, revoke_before_execution: bool = False
) -> dict[str, Any]:
    """Run one deterministic scenario and return a payload-safe result record."""
    if revoke_before_execution and not approved:
        raise ValueError("--revoke requires --approve")

    provider_transport = DeterministicTransport()
    tracer = RecordingTracer()
    instrumented = InstrumentedTransport(
        provider_transport, tracer, provider="deterministic-mock", operation="chat"
    )
    registry = CapabilityRegistry(DEMO_DIR / "capabilities.json")
    client = InHouseChatAdapter(instrumented, registry, "demo")

    response = client.generate(
        CanonicalRequest(
            messages=[
                {
                    "role": "system",
                    "content": "Provide a brief, non-authoritative review note.",
                },
                {
                    "role": "user",
                    "content": "Review the proposed account status change.",
                },
            ],
            max_output_tokens=64,
            creativity=0.2,
            trace_id=TRACE_ID,
        )
    )

    # This action is application-defined. The model response cannot create,
    # modify, or authorize it.
    proposed_change = {"account_id": "synthetic-account-001", "status": "reviewed"}
    grant = Grant(PRINCIPAL, ACTION, not_before=0, expires_at=1000)
    rules = [PolicyRule(ACTION, "allow", priority=10)]
    initial = evaluate_authority(
        grant=grant, principal=PRINCIPAL, action=ACTION, at=100, rules=rules
    )

    record: dict[str, Any] = {
        "trace_id": TRACE_ID,
        "provider_mode": "deterministic-mock",
        "model_advisory": response.text,
        "authority": initial.effect,
        "approval": "not_requested",
        "execution": "not_executed",
        "mutation": None,
        "evaluation": {
            "provider_calls": len(provider_transport.calls),
            "spans": len(tracer.spans),
            "prompt_recorded_in_span": any(
                "prompt" in key.lower() or "content" in key.lower()
                for span in tracer.spans
                for key in span["attributes"]
            ),
        },
    }

    if not approved:
        record["approval"] = "pending"
        return record

    record["approval"] = "approved_for_synthetic_demo"
    ticket = issue_ticket(
        grant=grant, principal=PRINCIPAL, action=ACTION, at=100, rules=rules, ttl=30
    )
    if isinstance(ticket, Decision):
        record["execution"] = "denied_at_ticket_issue"
        return record

    current_grant = replace(grant, revoked_at=101) if revoke_before_execution else grant
    execution = use_ticket(
        ticket=ticket,
        current_grant=current_grant,
        principal=PRINCIPAL,
        action=ACTION,
        at=101,
        rules=rules,
    )
    record["execution"] = execution.effect
    record["execution_reason"] = execution.reason
    if execution.effect == "allow":
        # Synthetic in-memory mutation only. No CRM endpoint is configured.
        record["mutation"] = proposed_change
    return record



def run_review_matrix() -> dict[str, dict[str, Any]]:
    """Replay pending, approved, and revoked-authority outcomes deterministically."""
    scenarios = {
        "pending": run_demo(),
        "approved": run_demo(approved=True),
        "revoked_after_approval": run_demo(
            approved=True, revoke_before_execution=True
        ),
    }
    checks = {
        "pending": (
            scenarios["pending"]["approval"] == "pending"
            and scenarios["pending"]["mutation"] is None
        ),
        "approved": (
            scenarios["approved"]["execution"] == "allow"
            and scenarios["approved"]["mutation"] is not None
        ),
        "revoked_after_approval": (
            scenarios["revoked_after_approval"]["execution"] == "deny"
            and scenarios["revoked_after_approval"]["mutation"] is None
        ),
    }
    failed = [name for name, passed in checks.items() if not passed]
    if failed:
        raise AssertionError(f"Review matrix invariant failed: {', '.join(failed)}")
    return scenarios


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--approve",
        action="store_true",
        help="simulate an explicit human approval for this synthetic run",
    )
    parser.add_argument(
        "--matrix",
        action="store_true",
        help="replay pending, approved, and revoked-authority scenarios",
    )
    parser.add_argument(
        "--revoke",
        action="store_true",
        help="revoke authority immediately before execution (requires --approve)",
    )
    args = parser.parse_args()
    if args.matrix:
        if args.approve or args.revoke:
            parser.error("--matrix cannot be combined with --approve or --revoke")
        print(json.dumps(run_review_matrix(), indent=2, sort_keys=True))
        return 0
    try:
        result = run_demo(
            approved=args.approve, revoke_before_execution=args.revoke
        )
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
