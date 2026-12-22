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

Read [Agency, legitimacy, and epistemic limits in delegated agentic systems](agency-legitimacy-epistemic-limits.md) and its companion [literature matrix](literature-matrix-authority-agency.md) for a bounded literature synthesis connecting philosophical authority with neuroscience of agency and cognitive control, psychology of legitimacy and followership, and quantum foundations as a carefully limited study of measurement and inference. It is a conceptual research note, not an empirical study or implementation. The note explicitly prohibits treating quantum uncertainty as evidence for free will or using psychological acceptance as proof of normative legitimacy.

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
