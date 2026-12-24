"""Interactive, local-only authority and evidence-gate simulator."""
from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st  # type: ignore[import-not-found]

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "04-reference-implementation"))

from institutional_authority import (  # noqa: E402
    Effect,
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

st.set_page_config(
    page_title="Agentic AI Control Centre", page_icon="🧭", layout="wide"
)
st.title("Agentic AI Control Centre")
st.caption(
    "A deterministic, synthetic demonstration of delegation, evidence, review, "
    "policy-change and execution-time authority controls. "
    "No external systems are called."
)

scenario = st.selectbox(
    "Execution scenario",
    [
        "Valid independently reviewed request",
        "Self-approval attempt",
        "No supporting evidence",
        "Conflicting evidence",
        "Revoked ancestor grant",
        "Delegation scope escalation",
        "Review bound to another request",
        "Reviewer rejects request",
    ],
)
execution_time = st.slider("Simulated execution time", 0, 110, 20)

parent = Grant(
    "grant-root", "organization-admin", "agent", "update-record",
    "customer-42", 0, 100, delegation_allowed=True,
)
child_action = (
    "delete-record"
    if scenario == "Delegation scope escalation"
    else "update-record"
)
parent_for_scenario = parent
if scenario == "Revoked ancestor grant":
    parent_for_scenario = Grant(
        "grant-root", "organization-admin", "agent", "update-record",
        "customer-42", 0, 100, delegation_allowed=True, revoked_at=19,
    )
child = Grant(
    "grant-child", "agent", "worker-agent", child_action, "customer-42",
    10, 80, parent_id="grant-root",
)
grants = {"grant-root": parent_for_scenario, "grant-child": child}

reviewer = "agent" if scenario == "Self-approval attempt" else "independent-reviewer"
approved = scenario != "Reviewer rejects request"
review_request = (
    "req-other"
    if scenario == "Review bound to another request"
    else "req-01"
)
review = Review(
    request_id=review_request,
    requester="customer",
    proposer="agent",
    reviewer=reviewer,
    approved=approved,
    evidence_accessed=True,
    reason="Compared the proposed change with the synthetic source record.",
)
if scenario == "No supporting evidence":
    evidence = Evidence(False, False)
elif scenario == "Conflicting evidence":
    evidence = Evidence(True, True)
else:
    evidence = Evidence(True, False)

decision = authorize_execution(
    grant=child,
    grants=grants,
    at=execution_time,
    review=review,
    evidence=evidence,
    request_id="req-01",
)
delegation = delegate_grant(parent_for_scenario, child, execution_time)

c1, c2, c3 = st.columns(3)
c1.metric("Execution decision", decision.effect.value.upper())
c2.metric("Evidence state", evidence.state.value.upper())
c3.metric("Delegation check", delegation.effect.value.upper())

if decision.effect is Effect.ALLOW:
    st.success(decision.reason)
elif decision.effect is Effect.REFER:
    st.warning(decision.reason)
else:
    st.error(decision.reason)

with st.expander("Decision trace", expanded=True):
    st.write("**Scenario:**", scenario)
    st.write("**Reason:**", decision.reason)
    st.write(
        "**Review identity:**",
        f"{review.reviewer} reviewing for {review.requester}",
    )
    st.write(
        "**Grant validity:**",
        f"{child.not_before} ≤ {execution_time} < {child.expires_at}",
    )
    st.write("**Evidence:**", evidence.state.value)
    st.write("**Parent grant active:**", parent_for_scenario.active_at(execution_time))
    st.write("**Child action:**", child.action)

st.divider()
st.subheader("Intake and filtering audit")
st.caption(
    "Ten synthetic requests are received. Each gets an explicit, reasoned "
    "filter decision."
)
gateway = EvidenceGateway()
for index in range(10):
    request_id = f"req-{index:02d}"
    gateway.receive(
        IntakeRecord(request_id, "synthetic-demo", f"sha256-demo-{index:02d}")
    )
    forwarded = index < 8
    gateway.filter(
        FilterRecord(
            request_id,
            forwarded,
            "forwarded for independent review" if forwarded else "duplicate/noise rule",
            "demo-filter-v1",
        )
    )
summary = audit_summary(gateway)
m1, m2, m3, m4 = st.columns(4)
m1.metric("Received", summary["received"])
m2.metric("Forwarded", summary["forwarded"])
m3.metric("Filtered", summary["filtered_out"])
m4.metric("Ledger completeness", str(summary["completeness"]).upper())
st.dataframe(
    [
        {
            "request_id": request_id,
            "decision": "forwarded" if item.forwarded else "filtered",
            "reason": item.reason,
            "rule": item.rule_id,
        }
        for request_id, item in sorted(gateway.filters.items())
    ],
    use_container_width=True,
    hide_index=True,
)

st.divider()
st.subheader("Policy boundary change")
same_actor = st.checkbox("The proposer is also the approver", value=True)
policy = PolicyChange(
    "policy-change-demo",
    proposer="policy-owner",
    approver="policy-owner" if same_actor else "independent-approver",
    rationale="Change the synthetic approval threshold.",
)
policy_decision = evaluate_policy_change(policy)
if policy_decision.effect is Effect.ALLOW:
    st.success(f"{policy_decision.effect.value.upper()}: {policy_decision.reason}")
else:
    st.error(f"{policy_decision.effect.value.upper()}: {policy_decision.reason}")

st.info(
    "Model boundary: identities are fixture strings; grants and evidence are "
    "in-memory; "
    "the ledger is not tamper-evident; this is not an authenticated authorization "
    "service or proof of organizational legitimacy. Use the core tests for the finite "
    "model's verified behaviour."
)
