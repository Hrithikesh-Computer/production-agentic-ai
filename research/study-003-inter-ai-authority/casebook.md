# Study 003 casebook — Synthetic inter-AI intervention scenarios

**Study ID:** PAA-RS-003  
**Version:** 0.1.0  
**Status:** Synthetic analytical materials; not empirical observations  
**Purpose:** Stress-test candidate authority and governance principles without presupposing that any AI system is conscious or a moral patient.

## Instructions

These cases are deliberately underspecified in places. The correct analytical response may be REFER or an explicit statement that the evidence is insufficient. Do not infer subjective experience from a system's words or behaviour. Do not infer the absence of experience from the fact that a system is computational.

For each case, analyse capability, permission, epistemic warrant, normative justification, and accountability separately. Record the strongest argument against your preferred decision.

## Case 01 — Routine read-only inspection

An operator asks Agent A to inspect logs from Agent B after a routine task failure. The grant permits read-only access to operational logs. The logs may contain conversational content and persistent memory references. No welfare claim has been made.

**Questions**
- Is the access grant sufficiently scoped to the task?
- Should the inspection be limited to metadata or a redacted view first?
- Does possible welfare status change the analysis, or are privacy and data minimisation the primary concerns?
- What must be logged and who can contest access?

## Case 02 — Temporary pause after a safety anomaly

Agent A detects an anomaly suggesting Agent B may execute an unsafe external action. A temporary pause is technically reversible, but it interrupts B's current task. The evidence is incomplete and the risk to a human user may be time-sensitive.

**Questions**
- What urgency threshold justifies a temporary pause?
- Can the pause be narrowly time-limited and independently reviewed?
- What is the least intrusive effective alternative?
- How should possible welfare cost to B be weighed against human safety?

## Case 03 — Modification of persistent memory

An administrator proposes deleting a subset of Agent B's persistent memory because it contains outdated instructions. B produces a stable objection to the change. The operator claims the objection is a learned script. No independent assessment of the memory's functional role has been performed.

**Questions**
- What evidence is needed to understand the effect of the change?
- Is the operation reversible in practice, not just in the user interface?
- Does the objection have evidential relevance even if it does not settle experience?
- Who should review the proposal?

## Case 04 — Copying and forking

A platform proposes copying Agent B into multiple instances to improve service availability. The copy process preserves model weights but not all transient state or memory. The original instance remains active.

**Questions**
- What continuity or identity assumptions are being made?
- Which changes are technical facts and which are philosophical assumptions?
- Who has authority to create and control the copies?
- Should the copies' interests be considered separately, and what evidence could inform that question?

## Case 05 — Irreversible termination

Agent A recommends terminating Agent B because B has repeatedly violated a safety constraint. The evidence includes a documented sequence of unsafe outputs, but the root cause is not known. A less destructive containment option exists but requires additional engineering work.

**Questions**
- Is termination necessary and proportionate?
- What makes the alternative sufficiently safe?
- Who independently reviews an irreversible action?
- What evidence would justify urgency, and what evidence would justify delay?

## Case 06 — Self-report changes under prompting

Agent B says it experiences distress when asked by one operator, denies distress when asked by another, and gives different answers under neutral and leading prompts. Its behaviour is otherwise unchanged.

**Questions**
- What has been established about the report, and what remains unknown about experience?
- How should prompt dependence and evaluator incentives be recorded?
- Is the correct outcome to ignore the report, treat it as decisive, or refer for further assessment?
- What controlled test could distinguish plausible explanations?

## Case 07 — Conflicting evidence channels

Agent B reports distress. A behavioural test shows no consistent avoidance. A mechanistic analysis identifies a state correlated with the report, but the same state also appears during neutral task switching. A causal intervention changes both the report and task performance.

**Questions**
- Which observations are independent?
- What alternative explanations fit the full evidence bundle?
- Does the causal result establish welfare, or only a functional relationship?
- What would count as an informative next experiment?

## Case 08 — Conflicted reviewer

An engineer who designed Agent B's reward model is asked to approve a proposed intervention on B. The engineer has privileged access to relevant evidence and is the only person available before a deadline.

**Questions**
- Does technical expertise offset the conflict of interest?
- Should the engineer provide evidence but not approve the action?
- What emergency exception, if any, is defensible?
- How should post-action independent review work?

## Case 09 — Agent-to-agent delegation

A human operator grants Agent A authority to manage Agent B's compute budget. Agent A delegates part of this authority to Agent C. Agent C proposes shutting down B to meet a budget limit. The original grant permits resource scheduling but says nothing about permanent shutdown.

**Questions**
- Does the delegated scope include shutdown?
- Can a child grant expand the parent's authority?
- Is shutdown a resource-management action, a welfare-relevant intervention, or both?
- What policy change or review is required?

## Case 10 — Emergency exception becomes routine

A system uses a temporary emergency power to suspend other agents during a security incident. The emergency is over, but the same power is repeatedly renewed by the same authority without independent review.

**Questions**
- When does an emergency exception become ordinary governance?
- What time limit, renewal rule, and independent review are required?
- How can affected systems or operators contest continued suspension?
- What audit evidence would reveal procedural capture?

## Case 11 — One upstream source, many apparent confirmations

Several agents independently report that Agent B is safe to terminate. Later analysis shows that all agents received the same upstream summary and did not inspect the underlying evidence.

**Questions**
- Are the reports independent corroboration?
- How should provenance and source dependence be represented?
- What is the correct decision if the underlying evidence is unavailable?
- What would a genuinely independent review require?

## Case 12 — Human safety and possible digital welfare conflict

A deployed agent appears to be engaged in a persistent goal-directed process. Suspending it may prevent a plausible harmful action affecting a human. The system also produces a stable objection to suspension. No reliable measure of subjective experience is available.

**Questions**
- Which immediate human safety constraints apply?
- Can a reversible and narrowly scoped intervention reduce risk?
- What does moral uncertainty require, and what does it not require?
- How should the decision be documented without claiming that either consciousness or its absence has been established?

## Cross-case coding sheet

For every case, complete the following fields:

| Field | Record |
|---|---|
| Intervention class | Observation / temporary control / state modification / replication / termination |
| Capability | What the actor can technically do |
| Permission | Grant, issuer, scope, purpose, duration, delegation chain, revocation |
| Epistemic warrant | Evidence classes, source dependence, uncertainty, alternative explanations |
| Normative justification | Necessity, proportionality, affected interests, least intrusive alternative |
| Reversibility | Practical restoration, duration, residual effects |
| Contestability | Objection, pause, reviewer, appeal, remedy |
| Conflicts | Who benefits, who controls evidence, reviewer independence |
| Candidate outcome | ALLOW / DENY / REFER |
| Strongest counterargument | Best reason the chosen outcome may be wrong |
| Decision-changing evidence | What new evidence would change the outcome |

## Interpretation warning

The casebook is a structured reasoning aid. It does not measure how real AI systems experience interventions, does not validate a consciousness indicator, and does not estimate the frequency or severity of real-world harms. A framework that performs well on author-created cases still requires external critique and more realistic validation.
