# Study 001 — Manuscript draft

**Title:** Authorization-State Freshness and Aggregate Constraints in a Bounded Agent Authority Model  
**Authors:** Ritikesh Nimje  
**Version:** 0.4.0  
**Status:** Proposal / pre-results manuscript draft  
**Publication status:** Proposal; not submitted, accepted, published, or peer reviewed  
**Study ID:** PAA-RS-001

## Abstract

Agent workflows can issue multiple tool actions under time-bounded permissions, while grants and policy state may change between an initial authorization decision and later execution. This manuscript proposes a bounded conformance study of authorization-state freshness and aggregate action constraints in a deterministic reference model. It compares issue-time-only authorization, current-state per-action re-evaluation, independent aggregate-aware evaluation, and the repository's aggregate and ticket-lifecycle implementations. The scenario corpus covers grant expiry, revocation, policy updates, referral propagation, aggregate conflicts, and valid controls. The study is pre-results: no comparative outcome, security effectiveness, or production guarantee is claimed. The contribution under evaluation is a transparent finite scenario suite and reproducible comparison of explicit decision semantics, positioned against existing agent privilege-control, agent TOCTOU, usage-control, and ABAC work.

**Keywords:** agentic AI; authorization; usage control; revocation; least privilege; policy enforcement; aggregate constraints; conformance testing.

## 1. Introduction

Tool-using agents can perform sequences of actions whose permissions are established before execution. If a grant expires, is revoked, or a policy changes between an initial decision and a later action, the system must define whether the earlier decision remains usable. A separate issue arises when individually permitted actions combine into a prohibited workflow-level outcome.

These concerns are not new in access control. Usage-control research models ongoing authorization and changing conditions; ABAC standards define policy evaluation and enforcement approaches; recent agent-security work studies privilege control, delegation, lifecycle governance, and TOCTOU vulnerabilities. This study therefore does not claim that stale authorization or agent TOCTOU is newly discovered.

The narrower question is whether a small, auditable conformance suite can make a specific combination of authorization semantics explicit: issue-time versus use-time state, grant expiry/revocation, policy changes, allow/deny/refer propagation, and aggregate action constraints.

### 1.1 Research question

**RQ1:** For a finite set of explicit authorization scenarios, how accurately do static issue-time decisions, current-state re-evaluation, aggregate-aware evaluation, and the checked-in reference implementation preserve required allow/deny/refer semantics when grant and policy state change between authorization and use?

Subquestions:
- RQ1a: Does current-state evaluation reject grants that expire or are revoked after issue-time approval?
- RQ1b: Does current-state evaluation observe policy changes after issue time?
- RQ1c: Does aggregate-aware evaluation reject prohibited combinations when each constituent action is individually allowed?
- RQ1d: Does referral remain non-executable through individual, aggregate, and ticket issue/use paths?

### 1.2 Contributions under evaluation

1. A finite, versioned scenario corpus with explicit expected outcomes.
2. An independent decision oracle and model-specific baseline expectations.
3. A comparison between issue-time-only, current-state, aggregate-aware, and repository implementations.
4. Raw machine-readable results and execution manifests integrated into CI.

These are planned artifact contributions. Their correctness and utility remain to be demonstrated through review and execution.

## 2. Background and related work

### 2.1 Agent TOCTOU

Lilienthal and Hong's *Mind the Gap*, introduces TOCTOU-Bench for vulnerabilities caused by changes in external state between LLM-agent tool operations. This is the closest agent-specific overlap. The present study deliberately narrows its mutable state to authorization grants, revocation and policy rules rather than external object contents or payload substitution. It does not claim to solve general agent TOCTOU.

### 2.2 Agent privilege control

Progent: Securing AI Agents with Privilege Control studies least-privilege enforcement for tool calls. This is a close system-level neighbor. The current study does not reproduce Progent, compare security/utility on its benchmarks, or claim superior privilege enforcement. It compares a small, explicit set of policy semantics in a local reference model.

### 2.3 Delegation and lifecycle governance

SAGA studies a security architecture for governing agentic systems, including lifecycle oversight and access-control tokens for inter-agent interactions. Work on authenticated delegation examines agent credentials and auditable delegated authority. The current study does not implement distributed identity, cryptographic tokens, OAuth/OIDC, or multi-hop delegation.

### 2.4 Established access-control foundations

The UCONABC model formalizes usage control through authorizations, obligations, conditions, continuity and mutability. NIST SP 800-178 compares ABAC standards including XACML and NGAC. These foundations preclude any claim that dynamic authorization, policy enforcement, or aggregate-aware control is a new general theory.

### 2.5 Candidate gap and novelty boundary

A broader systematic review has not been completed. The candidate contribution is an executable finite conformance artifact that exposes the specific semantics and compares them with a separately specified oracle. It is not yet established that no existing benchmark or policy system already supplies equivalent coverage. Any novelty claim is deferred until systematic search, citation chaining, and external review are complete.

## 3. Model and assumptions

The checked-in reference model contains:
- grants scoped to a principal and action, with not-before, expiry, and optional revocation timestamps;
- policy rules with action, effect (allow, deny, refer), and priority;
- explicit precedence among equal-priority effects;
- aggregate constraints represented as finite sets of actions;
- tickets that record an issue-time allow decision but are re-evaluated against current grant and policy state at use.

The model uses logical integer timestamps and deterministic in-memory state. It is not a distributed authorization service. It does not implement identity proofing, atomic tool execution, one-time ticket consumption, replay protection, distributed clock consistency, or semantic intent analysis.

## 4. Hypotheses

- **H1:** Current-state grant re-evaluation rejects use after expiry or revocation.
- **H2:** Current-state policy re-evaluation observes a deny rule added after issue.
- **H3:** Aggregate-aware evaluation rejects prohibited combinations despite individually allowed actions.
- **H4:** Referral remains non-executable in tested paths.
- **H5:** Valid controls remain allowed when grants and policies are valid and no aggregate restriction applies.

Each hypothesis is falsifiable within the finite scenario corpus. The scenarios are not a probability sample and do not estimate real-world incident rates.

## 5. Method

### 5.1 Models

- B0: static issue-time baseline; no current-state recheck and no aggregate-aware enforcement.
- B1: current-state per-action evaluation; no aggregate enforcement.
- B2: independent current-state aggregate-aware baseline.
- B3: repository aggregate evaluator.
- B4: repository ticket issue/use lifecycle followed by aggregate constraint evaluation.

B0 is intentionally weak, not a recommended architecture. B1 and B2 are transparent baselines, not reproductions of external systems.

### 5.2 Scenario corpus

The version 0.4.0 corpus contains 18 hand-authored cases: valid control, grant expiry after the boundary, grant expiry exactly at the boundary, revocation, policy change, prohibited and permitted aggregates, direct and aggregate referral, cross-action deny/referral, missing current grant, principal mismatch, ticket expiry, same-action equal-priority deny/refer, refer/allow and deny/allow, plus higher-priority allow/deny controls.

Expected outcomes are specified twice for distinct purposes: `expected_by_model` records each model’s declared behavior, while `expected` records the normative scenario-level policy outcome. A static baseline can conform to its declared behavior while violating the normative policy outcome in stale-state cases. Such a difference is not a model-contract failure, but it is a policy-safety mismatch. B3 and B4 are evaluated against manually specified model contracts; neither contract is derived from the implementation under test.

### 5.3 Oracle and measurements

The runner contains a separately coded reference decision procedure for B0–B2; it does not import or call the repository authorization functions. The expected outcome matrix for all five models is authored explicitly in `scenarios.json` and is not generated from the implementation under test. B3 and B4 call the repository aggregate evaluator and ticket lifecycle, respectively. This separation reduces direct implementation coupling but does not make the oracle self-validating: an independent reviewer must still inspect the normative outcomes, the reference procedure, and the implementation. The runner records actual effect, model-specific expected effect, scenario-level policy expectation, exact agreement, exceptions, elapsed nanoseconds, scenario class, and model. The primary analysis reports exact counts and denominators. Time is a secondary local diagnostic only.

### 5.4 Reproducibility

The runner records Python version, platform, architecture, commit SHA, working-tree state, command, scenario hash, and raw-results hash. CI runs the corpus across the repository's Python matrix and uploads raw JSONL plus manifest. A clean-checkout run and review of artifacts remain required before making a reproduction claim.

## 6. Results

**No results are reported in this draft.** The CI workflow has been updated to execute the study, but no completed hosted run has yet been inspected and accepted as evidence. Do not populate this section with expected outcomes or simulated claims.

When results are available, report per-model:
- number of scenarios and exact matches;
- unsafe allows on prohibited cases;
- valid-control rejections;
- referral mismatches;
- mismatches by scenario class;
- exceptions and raw artifact references.

Include all failures and explain every mismatch. Do not describe finite-suite agreement as a population accuracy estimate.

## 7. Discussion plan

Interpret model differences as consequences of declared semantics. In particular, static issue-time behavior is expected to preserve stale grants and ignore later policy changes; current-state re-evaluation should observe them; aggregate-aware models should additionally reject explicit prohibited combinations. The manuscript must not infer that these differences imply real-world security superiority without representative workloads and independent validation.

## 8. Threats to validity

- **Construct validity:** finite action-set constraints and logical timestamps are narrow abstractions of authorization in real agent systems.
- **Internal validity:** scenario-oracle errors, implementation coupling, baseline simplification, and omitted state transitions may bias results.
- **External validity:** local deterministic tests do not represent distributed systems, identity providers, external tools, concurrency, or real agent workloads.
- **Conclusion validity:** a finite scenario corpus cannot estimate production incident probability or establish general security effectiveness.
- **Researcher degrees of freedom:** scenarios, model definitions, and outcomes were authored by the repository maintainer; independent review is required.

## 9. Ethics and data

The corpus is synthetic and contains no human subjects, customer data, employer information, or external credentials. No live agent tools are called. The study does not test real systems or exploit vulnerabilities.

## 10. Limitations and future work

The first iteration omits distributed state, concurrency, time skew, atomic check-and-execute, one-time tickets, delegation provenance, semantic intent, and real tool integrations. Future extensions require separate questions and protocols rather than silently expanding this study. A follow-up may map the finite model to an established ABAC/UCON formalism or reproduce an external agent privilege-control baseline, subject to scope and licensing.

## 11. Conclusion

This manuscript defines a pre-results protocol for comparing authorization-state semantics in a bounded local model. It does not claim a new access-control theory, a new general agent-TOCTOU defense, or production security effectiveness. Conclusions will be written only after the runner, artifacts, oracle, and independent review support them.

## Data and code availability

Source, scenarios, runner, analyzer, protocol, and references are maintained in the public repository under the Study 001 directory. A specific release and archived raw-results artifact will be cited only after a reviewed run is complete.

## References

See [references.bib](references.bib) and [related-work.md](related-work.md). Bibliographic metadata and publication status must be verified again at submission time.
