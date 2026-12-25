"""Deterministic authority simulator with optional Groq explanations."""
from __future__ import annotations

import hmac
import json
import os
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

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

st.markdown(
    """<style>
:root { color-scheme: light; }
[data-testid="stAppViewContainer"] {
  background: linear-gradient(180deg, #f7f9fc 0%, #f1f4fa 100%);
  color: #172033;
}
[data-testid="stHeader"] { background: rgba(255,255,255,.88); }
.block-container { max-width: 1280px; padding-top: 2.1rem; padding-bottom: 4rem; }
h1, h2, h3 { color: #14223a; letter-spacing: -.035em; }
h1 { font-weight: 800; }
h2, h3 { font-weight: 750; }
p, li { line-height: 1.65; }
[data-testid="stSidebar"] {
  background: #13233b;
  border-right: 1px solid #233a5c;
}
[data-testid="stSidebar"] * { color: #e8eef8; }
[data-testid="stSidebar"] input,
[data-testid="stSidebar"] textarea,
[data-testid="stSidebar"] [data-baseweb="select"] * {
  color: #172033;
}
[data-testid="stMetric"] {
  padding: 1rem 1.1rem;
  background: #fff;
  border: 1px solid #e3e9f2;
  border-radius: 16px;
  box-shadow: 0 8px 24px rgba(19,35,59,.045);
}
[data-testid="stMetricLabel"] { color: #66758b; font-weight: 650; }
[data-testid="stMetricValue"] { color: #18345b; font-weight: 800; }
[data-testid="stTabs"] [role="tablist"] {
  gap: .4rem;
  border-bottom: 1px solid #dde5f0;
}
[data-testid="stTabs"] [role="tab"] {
  border-radius: 10px 10px 0 0;
  font-weight: 700;
}
[data-testid="stTabs"] [aria-selected="true"] {
  color: #2458c5;
  border-bottom-color: #2458c5;
}
[data-testid="stExpander"] {
  border: 1px solid #e0e7f1;
  border-radius: 14px;
  background: rgba(255,255,255,.8);
  overflow: hidden;
}
[data-testid="stDataFrame"], [data-testid="stTable"] {
  border: 1px solid #e0e7f1;
  border-radius: 12px;
  overflow: hidden;
}
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stNumberInput"] input,
[data-testid="stSelectbox"] [data-baseweb="select"],
[data-testid="stMultiSelect"] [data-baseweb="select"] {
  border-radius: 10px;
}
.stButton button, [data-testid="stFormSubmitButton"] button {
  min-height: 2.65rem;
  border-radius: 999px;
  font-weight: 750;
  padding-inline: 1.2rem;
}
.stButton button[kind="primary"],
[data-testid="stFormSubmitButton"] button[kind="primary"] {
  background: #2458c5;
  border-color: #2458c5;
}
[data-testid="stAlert"] { border-radius: 13px; }
@media (max-width: 700px) {
  .block-container { padding: 1.3rem 1rem 3rem; }
  h1 { font-size: 1.9rem; }
  [data-testid="stMetric"] { padding: .8rem; }
}
</style>""",
    unsafe_allow_html=True,
)

st.title("Agentic AI Authority Simulator")
st.caption(
    "See how an agent request moves through delegated authority, evidence review, "
    "and a final execution check."
)

journey = st.columns(3)
journey[0].markdown(
    "**1 · Check the authority** — Is the action within the delegated grant "
    "and its time window?"
)
journey[1].markdown(
    "**2 · Check the evidence and review** — Is the evidence usable, and did "
    "a separate reviewer approve this request?"
)
journey[2].markdown(
    "**3 · Recheck before execution** — Are the grant, reviewer, request, "
    "and evidence still valid?"
)
st.info(
    "The rule engine makes the decision. Optional Groq output can only explain "
    "that result; it cannot approve, reject, or change an action."
)

def configured_secret(name: str, default: str = "") -> str:
    """Read deployment secrets without exposing their values in the UI."""
    try:
        value = st.secrets.get(name, default)
    except Exception:
        value = default
    return str(value or os.getenv(name, default)).strip()


def require_groq_explanation_access() -> bool:
    """Require a server-side password before spending the Groq API key."""
    expected = configured_secret("APP_ACCESS_PASSWORD")
    if not expected:
        st.info(
            "Groq explanations are locked. Configure APP_ACCESS_PASSWORD in "
            "Streamlit Secrets or the server environment to enable them."
        )
        return False
    if st.session_state.get("groq_explanation_authenticated") is True:
        return True
    with st.form("groq-explanation-access"):
        entered = st.text_input("Groq explanation access password", type="password")
        submitted = st.form_submit_button("Unlock Groq explanations")
    if submitted:
        if hmac.compare_digest(entered, expected):
            st.session_state["groq_explanation_authenticated"] = True
            st.rerun()
        st.error("Incorrect access password.")
    return st.session_state.get("groq_explanation_authenticated") is True


def explain_with_groq(*, scenario_name: str, effect: str, reason: str,
                      evidence_state: str, reviewer: str, action: str) -> str:
    api_key = configured_secret("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is not configured. Add it in Streamlit Cloud → "
            "App settings → Secrets."
        )
    model = configured_secret("GROQ_MODEL", "openai/gpt-oss-120b")
    payload = {
        "model": model,
        "temperature": 0.2,
        "max_tokens": 350,
        "messages": [
            {
                "role": "system",
                "content": (
                    "Explain a deterministic authority simulator result in plain "
                    "language. The supplied rule-engine decision is authoritative. "
                    "Do not reinterpret, override, or recommend bypassing it. "
                    "Clearly distinguish synthetic demonstration data from real "
                    "authorization evidence. Keep the explanation concise."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Scenario: {scenario_name}\n"
                    f"Rule-engine decision: {effect}\n"
                    f"Rule-engine reason: {reason}\n"
                    f"Evidence state: {evidence_state}\n"
                    f"Reviewer: {reviewer}\n"
                    f"Requested action: {action}\n"
                    "Explain why the existing rule-engine result occurred."
                ),
            },
        ],
    }
    request = Request(
        "https://api.groq.com/openai/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urlopen(request, timeout=25) as response:
            result = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        # Do not include response bodies or credentials in UI error messages.
        raise RuntimeError(f"Groq request failed (HTTP {exc.code}).") from None
    except (URLError, TimeoutError):
        raise RuntimeError(
            "Could not reach Groq. Check connectivity and try again."
        ) from None
    choices = result.get("choices", [])
    if not choices:
        raise RuntimeError("Groq returned no explanation.")
    return str(choices[0].get("message", {}).get("content", "")).strip()

scenario = st.selectbox(
    "Choose an authority scenario",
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
execution_time = st.slider(
    "Simulated execution time",
    0, 110, 20,
    help=(
        "Move time forward to test grant validity, expiry, and revoked "
        "ancestor authority."
    ),
)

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
flow_dot = """digraph authority_flow {
  graph [rankdir=LR, bgcolor="transparent", pad="0.25", nodesep="0.35", ranksep="0.65"];
  node [
    shape=box,
    style="rounded,filled",
    fillcolor="#eef4ff",
    color="#8aa7d6",
    fontname="Arial",
    fontsize=10,
    margin="0.14,0.09"
  ];
  edge [color="#91a4bf", arrowsize=0.7];
  request [label="Agent request"];
  grant [label="Delegated authority"];
  evidence [label="Evidence check"];
  review [label="Independent review"];
  decision_node [label="Execution decision"];
  request -> grant -> evidence -> review -> decision_node;
}"""
st.markdown("**Decision path**")
st.graphviz_chart(flow_dot, use_container_width=True)
st.caption(
    "ALLOW means the configured rules permit this synthetic request. "
    "REFER means evidence needs further review. DENY means a required "
    "control failed."
)

if decision.effect is Effect.ALLOW:
    st.success(decision.reason)
elif decision.effect is Effect.REFER:
    st.warning(decision.reason)
else:
    st.error(decision.reason)

with st.expander("AI explanation (Groq)", expanded=False):
    st.caption(
        "Optional, read-only explanation. The deterministic decision above remains "
        "authoritative; Groq cannot approve, reject, or modify any action."
    )
    if require_groq_explanation_access():
        if st.button("Explain this result with Groq", key="explain_with_groq"):
            try:
                with st.spinner("Generating explanation…"):
                    explanation = explain_with_groq(
                        scenario_name=scenario,
                        effect=decision.effect.value,
                        reason=decision.reason,
                        evidence_state=evidence.state.value,
                        reviewer=review.reviewer,
                        action=child.action,
                    )
                if explanation:
                    st.markdown(explanation)
                else:
                    st.warning("Groq returned an empty explanation.")
            except RuntimeError as exc:
                st.error(str(exc))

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
    "Follow ten synthetic requests from receipt to filtering. Each filter "
    "decision records whether the request moved forward, why, and which "
    "rule was applied."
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
st.subheader("Policy-change separation")
st.caption(
    "A policy change needs a different approver from its proposer. Toggle "
    "the control to compare the two outcomes."
)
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
    "Evidence boundary: identities are fixture strings; grants and evidence are "
    "in-memory; "
    "the ledger is not tamper-evident; this is not an authenticated authorization "
    "service or proof of organizational legitimacy. Use the core tests for the finite "
    "model's verified behaviour."
)
