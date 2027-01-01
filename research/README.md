# Research program

**Program:** Reliable Agent Authority in Stateful Agentic Systems  
**Program status:** In progress  
**Publication status:** Proposal / protocol development; no completed empirical findings claimed.

## Purpose

Investigate how authority decisions should be represented and evaluated when agent workflows involve time-bounded grants, revocation, delegation, multi-step action composition, and uncertain policy outcomes. The first study examines a bounded, testable subset already represented in the local authority evaluator.

## Research tracks

| Track | Question | Status |
|---|---|---|
| A. Authority freshness and revocation | Does re-evaluation against current grant state prevent stale-ticket authorization in the reference model? | Protocol design |
| B. Aggregate action constraints | Can individually permitted actions form a prohibited aggregate, and which models detect it? | Protocol design |
| C. Referral semantics | Is an explicit refer outcome propagated consistently rather than treated as allow? | Existing local contract tests; formal evaluation pending |
| D. Delegation provenance | What information must survive multi-hop attenuation and revocation? | Future research |
| E. Semantic intent | Can intent mismatch be operationalized with a defensible oracle? | Open question; no semantic alignment implementation |

## First study

Start with [Study 001: Authority freshness and aggregate constraints](study-001-authority-freshness/README.md). This is a protocol scaffold, not a completed experiment. Existing tests are software-contract evidence; they do not demonstrate superiority over alternative architectures or production security.

## Interdisciplinary authority research

The interdisciplinary workstream now has a connected set of research artifacts:

- [Agency, legitimacy, and epistemic limits](agency-legitimacy-epistemic-limits.md): philosophical synthesis, neuroscience and psychology constructs, quantum-foundations boundaries, propositions, and design implications.
- [Literature matrix](literature-matrix-authority-agency.md): source classes, claim-to-source mapping, counter-readings, and 2024–2026 additions.
- [Literature review protocol](literature-review-protocol-authority-agency.md): search sources, queries, eligibility, extraction, appraisal, and reporting requirements. The review itself has not yet been executed.
- [Formal model](formal-model-delegated-authority.md): definitions, operational invariants, counterexamples, and limitations.
- [Meaningful oversight experiment protocol](experiment-protocol-meaningful-oversight.md): C0/C1/C2 synthetic design, outcomes, hypotheses, power/analysis requirements, ethics, and stop criteria. No participants have been recruited and no study has run.
- [Implementation traceability and gap register](authority-implementation-traceability.md): static mapping from the formal invariants to the current evaluator, institutional-authority model, tests, limitations, and prioritized engineering gaps.

## Executable reference additions

- [Request-bound execution boundary](../04-reference-implementation/execution_boundary.py): canonical request digest, policy/evidence version binding, execution-time revalidation, and in-process one-shot approval consumption. Tests: [test_execution_boundary.py](../tests/test_execution_boundary.py).
- [Contestability state machine](../04-reference-implementation/contestability.py): appeal opening, reviewer assignment, reasoned disposition, remedy recording, and explicit rule that appeal resolution never itself grants execution authority. Tests: [test_contestability.py](../tests/test_contestability.py).

These are local, in-process teaching references. The execution gate is not durable or distributed; the appeal module does not authenticate reviewers, persist appeals, or implement notifications/legal remedies. Neither module proves institutional legitimacy or production security. Test execution and CI status must be checked independently.

The work connects political philosophy with neuroscience of agency and cognitive control, psychology of legitimacy and followership, human–AI oversight, and quantum foundations as a limited study of measurement and inference. It does not treat quantum uncertainty as evidence for free will or psychological acceptance as proof of normative legitimacy.

## Digital minds and inter-AI authority (adjacent workstream)

- [Study 003 — Authority over potential digital minds](study-003-inter-ai-authority/README.md): a proposal to examine delegation, contestability, and interventions between AI systems under uncertainty about possible welfare status.
- [Study 003 protocol](study-003-inter-ai-authority/protocol.md): scoping-review, conceptual-analysis, and synthetic-case methodology.
- [Study 003 casebook](study-003-inter-ai-authority/casebook.md): twelve synthetic scenarios for testing the framework.

This is an adjacent governance research proposal, not a completed study and not evidence that any current AI system is conscious or a moral patient. It is kept distinct from the core reliable-agent-authority studies. No novelty, empirical effectiveness, or legal conclusion is claimed.

## Research standard

All studies follow [Research Publication Standard](../RESEARCH_STANDARD.md). Use the templates under [templates](../templates/).

## Program rules

- One primary question per study.
- No novelty claims without a documented related-work review.
- Freeze metrics and analysis plan before comparative outcomes are inspected.
- Keep synthetic workloads clearly labeled.
- Preserve raw observations, configurations, and deviations.
- Report negative and inconclusive results.
- Never infer production readiness from local tests.
