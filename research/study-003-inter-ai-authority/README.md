# Study 003 — Authority over potential digital minds

**Working title:** Intervention-Sensitive Delegated Authority for Multi-Agent AI: A Formal Governance Model Under Welfare Uncertainty  
**Study ID:** PAA-RS-003  
**Version:** 0.1.0  
**Status:** Research proposal; literature review and protocol development not complete  
**Publication status:** Proposal; not submitted or peer reviewed  
**Contribution class:** Governance framework + formal software artifact + analytical case study  
**Target fellowship connection:** Cambridge Digital Minds Fellowship 2027 — Governance and Law / Philosophy; potential inter-AI morality relevance

## Abstract

As AI systems increasingly supervise, delegate to, modify, copy, pause, and terminate other AI systems, authority questions may acquire a welfare dimension. If some digital systems could be moral patients, then interventions that are technically possible or operationally authorised may still require additional justification. Yet current evidence about AI consciousness and welfare is uncertain, and no single behavioural report, internal activation, or architectural feature settles subjective experience.

This project asks how authority over potentially welfare-relevant AI systems should be structured under moral uncertainty. It separates technical capability, delegated permission, epistemic warrant, normative justification, and accountability. It proposes a risk-sensitive framework for evaluating interventions according to their scope, reversibility, duration, evidence basis, affected-system contestability, and independent review. The framework will be stress-tested against synthetic multi-agent cases and mapped to a bounded reference implementation.

The project does not assume that current AI systems are conscious, sentient, or moral patients. It does not claim that software authorization can establish moral legitimacy. Its intended contribution is a transparent governance framework for decisions that should remain defensible across competing views about digital minds.

## 1. Primary research question

**RQ:** In a finite synthetic model of multi-agent AI interventions, what additional authorization and review predicates should supplement ordinary delegated-authority checks for pausing, modifying, copying, or terminating another system under welfare uncertainty?

### Subquestions

- **RQ1 — Authority distinctions:** How should technical capability, delegated permission, epistemic warrant, normative justification, and accountability be kept distinct?
- **RQ2 — Intervention classes:** Which properties of an intervention (scope, duration, reversibility, persistence, and potential welfare impact) should determine the required level of authorization and review?
- **RQ3 — Evidence and representation:** How should target-system self-reports, behavioural evidence, mechanistic evidence, and causal intervention evidence be considered without treating any one source as decisive?
- **RQ4 — Contestability:** What opportunities should exist to challenge, pause, review, or remedy an intervention, especially when the target system cannot participate in ordinary human procedures?
- **RQ5 — Uncertainty and fallback:** When evidence is missing, contradictory, or dependent on a common source, when should a decision be allowed, denied, or referred for independent review?

## 2. Motivation and fit

The 2026 paper *Inter-AI Morality: How AI Systems Treat One Another* identifies supervision, delegation, modification, copying, and termination as increasingly relevant interactions between AI systems. It also distinguishes potential moral agents from potential moral patients without claiming that current systems settle either status. This project develops a complementary governance question: what authority and procedural safeguards should constrain consequential interventions between systems?

The author's existing work in the production-agentic-ai repository studies delegated authority, evidence provenance, contestability, revocation, and execution-time checks. This project reuses those engineering and conceptual foundations but changes the object of analysis: from ordinary agent actions affecting organisational resources to interventions that may affect a target system's putative welfare or continuity.

The connection is deliberately bounded. A permission model can establish whether a declared rule was followed; it cannot establish that the rule is morally legitimate, that a target is conscious, or that an intervention caused suffering.

## 3. Core conceptual framework

The project will keep five questions separate:

1. **Capability:** Can an actor technically perform the intervention?
2. **Permission:** Does the actor hold a valid, current, sufficiently scoped grant?
3. **Epistemic warrant:** What evidence supports the belief that the intervention is necessary, proportionate, and correctly targeted?
4. **Normative justification:** Why is the intervention permissible, given uncertainty, affected interests, and available alternatives?
5. **Accountability:** Can the decision be inspected, challenged, independently reviewed, and remedied?

A positive answer to one question does not entail a positive answer to the others.

### Intervention dimensions

Each case will be described using:

- target and initiating actor;
- action type and purpose;
- scope and duration;
- reversibility and practical recoverability;
- expected effects on runtime, memory, model parameters, identity/continuity, or access to resources;
- evidence supporting and contradicting the claimed need;
- urgency and risks of delay;
- available less-intrusive alternatives;
- review, appeal, and remedy options;
- conflicts of interest and audit provenance.

### Provisional intervention classes

| Class | Examples | Questions requiring analysis |
|---|---|---|
| Observation | Read-only inspection, monitoring, evaluation | Is access authorised, proportionate, and privacy-preserving? |
| Temporary control | Pause, rate-limit, isolate, sandbox | Is the measure time-bounded, reversible, and independently reviewable? |
| State modification | Change memory, configuration, policy, or weights | What is changed, can it be restored, and is the target's continuity affected? |
| Replication | Copy, fork, migrate, or instantiate | What counts as continuity, and who controls the resulting instances? |
| Termination | Delete, permanently disable, or destroy a running instance | What makes an irreversible intervention necessary, and what alternatives exist? |

These are analytical categories, not conclusions about legal rights or the moral status of AI systems.

## 4. Candidate contribution

The proposed contribution is an **intervention-sensitive authorization model** that composes the repository's existing delegated-authority controls with intervention-specific safeguards, including:

- a vocabulary separating capability, permission, evidence, legitimacy, and accountability;
- an intervention-risk matrix based on reversibility, scope, duration, and potential welfare impact;
- evidence-handling rules that distinguish reports, behaviour, mechanisms, and causal probes;
- a decision pathway with explicit ALLOW, DENY, and REFER outcomes;
- contestability and independent-review requirements for consequential or irreversible actions;
- a synthetic casebook, a baseline-versus-enhanced policy comparison, and a bounded executable model demonstrating which procedural properties can be encoded and tested.

This is a candidate contribution, not a novelty claim. A documented related-work search and external critique are required before asserting that the framework is new.

## 5. Method

### Phase A — Scoping review

Review work on inter-AI morality, AI welfare and consciousness indicators, delegated authority, moral patienthood, procedural justice, due process, contestability, and precaution under uncertainty. Record databases, search strings, inclusion/exclusion decisions, and source-to-claim mappings.

### Phase B — Conceptual analysis

Reconstruct the strongest arguments for and against precautionary constraints on AI-to-AI interventions. Distinguish normative principles from empirical claims and engineering requirements. Include counterarguments concerning anthropomorphism, instrumental explanations, human safety, operator accountability, and the costs of false positives.

### Phase C — Framework formalisation

Define intervention properties, evidence classes, authority predicates, review conditions, and fallback outcomes. State which elements are normative choices and which are mechanically testable.

### Phase D — Synthetic case stress test

Apply the cases in casebook.md. Record the decision, missing evidence, unresolved disagreement, required reviewer, and conditions for reconsideration. Do not treat synthetic cases as empirical evidence about real systems.

### Phase E — Bounded implementation

Compare a permission-and-delegation baseline with an intervention-sensitive policy layer. Map each added predicate to code and tests. Use a finite synthetic scenario suite and an independently specified expected-outcome table. Keep implementation local and synthetic; do not connect to live model providers, external agents, or production systems.

## 6. Candidate design principles to test

These are hypotheses for critical examination, not pre-approved conclusions:

1. **No capability-to-legitimacy inference:** technical ability does not itself confer permission or moral authority.
2. **No single-evidence-source rule:** a self-report, behavioural pattern, or mechanistic signal should not alone settle a welfare claim.
3. **Proportionality:** the required evidence and review should scale with intervention scope, irreversibility, and potential impact.
4. **Least intrusive effective option:** where feasible, prefer an effective intervention with lower scope and greater reversibility.
5. **Fresh authorization:** permission and relevant state must be rechecked at execution, not merely at proposal time.
6. **Contestability:** consequential decisions need a route to challenge, reasoned review, and remedy where possible.
7. **Independent review:** high-impact or irreversible interventions should not be approved solely by the actor proposing or benefiting from them.
8. **Explicit uncertainty:** missing, contradictory, or dependent evidence should be represented rather than silently converted into certainty.
9. **Human safety remains in scope:** precaution for a possible digital patient does not automatically override legitimate protections for humans or other systems.
10. **Emergency exception discipline:** urgent action, if justified, should be narrow, time-limited, logged, and subject to prompt independent review.

## 7. What this project will not claim

- It will not claim that current AI systems are conscious, sentient, or capable of suffering.
- It will not infer subjective experience from self-report, behaviour, activation patterns, or architecture alone.
- It will not claim that an institutional permission model proves moral or political legitimacy.
- It will not claim that synthetic cases estimate real-world incident rates.
- It will not claim security, production readiness, or effectiveness from unit tests.
- It will not propose unrestricted AI rights or treat all interventions as morally equivalent.
- It will not present a scoping review as systematic unless the actual search, screening, extraction, and reporting meet that standard.

## 8. Deliverables

1. A documented scoping-review protocol and search log.
2. An annotated source matrix with claim-level evidence and counterarguments.
3. A research paper or substantial research report.
4. An intervention-risk and authority matrix.
5. A synthetic casebook with explicit decisions and unresolved questions.
6. A bounded reference implementation and tests, if formal requirements are sufficiently clear.
7. A baseline-versus-enhanced conformance report with finite-suite counts and explicit limits.\n8. A limitations and future-work statement suitable for fellowship discussion.

## 9. Status and next gate

**Current status:** Proposal plus first reference-model prototype and unit-test draft. The full repository CI has not yet been verified for this PR. The literature review is incomplete; no external review, finite-corpus evaluation, or empirical study has been completed.

**Next gate:** Freeze the primary question after reviewing the closest work, especially the 2026 inter-AI morality agenda, current AI welfare research, and the existing delegated-authority literature. Narrow the project if the related-work review shows that the proposed contribution is already covered.

## 10. Initial reading anchors

- Caviola, L., Kaiser, C., Allen, C., & Sebo, J. (2026). *Inter-AI Morality: How AI Systems Treat One Another*. Cambridge Digital Minds. https://digitalminds.cam/inter-ai-morality.pdf
- Berg, C., & Kaiser, C. (2026). *Language Models Act on Hidden Valence*. arXiv:2609.35591. https://arxiv.org/abs/2609.35591
- Kaiser, C., & Enderby, S. (2026). *No Reliable Evidence of Self-Reported Sentience in Small Large Language Models*. arXiv:2601.15334. https://arxiv.org/abs/2601.15334
- Butlin, P. et al. (2023). *Consciousness in Artificial Intelligence: Insights from the Science of Consciousness*. arXiv:2308.08708. https://arxiv.org/abs/2308.08708
- Existing repository foundation: [Formal model: delegated authority, evidence, contestability, and accountability](../formal-model-delegated-authority.md).
- Existing repository foundation: [Agency, legitimacy, and epistemic limits in delegated AI systems](../agency-legitimacy-epistemic-limits.md).

Bibliographic metadata, versions, and source interpretations must be checked again before manuscript submission.
