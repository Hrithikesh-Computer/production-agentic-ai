"""Run a deterministic synthetic institutional-authority walkthrough."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[2] / "04-reference-implementation")
)

from institutional_authority import (  # noqa: E402
    Evidence,
    EvidenceGateway,
    FilterRecord,
    Grant,
    IntakeRecord,
    PolicyChange,
    Review,
    audit_summary,
    authorize_execution,
    delegate_grant,
    evaluate_policy_change,
)


def main() -> None:
    parent = Grant(
        "grant-root", "org-admin", "agent", "update-address",
        "customer-42", 0, 100, delegation_allowed=True,
    )
    child = Grant(
        "grant-child", "agent", "worker-agent", "update-address",
        "customer-42", 10, 80, parent_id="grant-root",
    )
    grants = {parent.grant_id: parent, child.grant_id: child}

    print("1. Delegation:", delegate_grant(parent, child, 20))
    print("\n2. Evidence gateway: 10 received, 8 forwarded, 2 filtered")
    gateway = EvidenceGateway()
    for index in range(10):
        request_id = f"req-{index:02d}"
        gateway.receive(
            IntakeRecord(request_id, "synthetic-api", f"sha256:{index:02d}")
        )
        gateway.filter(
            FilterRecord(
                request_id,
                index < 8,
                "forwarded for review" if index < 8 else "duplicate/noise rule",
                "demo-filter-v1",
            )
        )
    print(audit_summary(gateway))

    review = Review(
        "req-01", "employee", "agent", "manager", True, True,
        "Compared the proposed value with the source record.",
    )
    print(
        "\n3. Valid execution:",
        authorize_execution(
            grant=child,
            grants=grants,
            at=20,
            review=review,
            evidence=Evidence(True, False),
            request_id="req-01",
        ),
    )

    self_review = Review(
        "req-01", "employee", "agent", "agent", True, True,
        "I approve my own proposal.",
    )
    print(
        "\n4. Self-approval:",
        authorize_execution(
            grant=child,
            grants=grants,
            at=20,
            review=self_review,
            evidence=Evidence(True, False),
            request_id="req-01",
        ),
    )
    print(
        "\n5. Conflicting evidence:",
        authorize_execution(
            grant=child,
            grants=grants,
            at=20,
            review=review,
            evidence=Evidence(True, True),
            request_id="req-01",
        ),
    )

    revoked_parent = Grant(
        "grant-root", "org-admin", "agent", "update-address",
        "customer-42", 0, 100, True, revoked_at=19,
    )
    print(
        "\n6. Revoked ancestor:",
        authorize_execution(
            grant=child,
            grants={"grant-root": revoked_parent, "grant-child": child},
            at=20,
            review=review,
            evidence=Evidence(True, False),
            request_id="req-01",
        ),
    )
    print(
        "\n7. Unilateral policy bypass:",
        evaluate_policy_change(
            PolicyChange(
                "change-1", "admin", "admin", "Remove independent review."
            )
        ),
    )
    print("\n8. Audit trust boundary:")
    print(
        "Local records are inspectable, but a privileged process owner "
        "can rewrite them."
    )


if __name__ == "__main__":
    main()
