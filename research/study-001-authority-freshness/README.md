# Study 001 — Authority freshness and aggregate constraints

**Study ID:** PAA-RS-001  
**Version:** 0.4.0  
**Status:** Protocol and harness implementation; pre-results  
**Publication status:** Proposal; not submitted or peer reviewed  
**Contribution class:** Planned empirical study with a formal software-contract component  
**Last protocol revision:** 2026-12-22

## Abstract

This proposed study evaluates a bounded authority-decision model for stateful agent workflows. It focuses on (1) a previously issued action ticket used after its underlying grant has expired or been revoked, and (2) individually permitted actions whose combination violates an explicit aggregate constraint. It will compare static authorization with current-state re-evaluation and aggregate-aware evaluation using generated deterministic scenarios. The version 0.4.0 harness and corpus are under CI validation. No accepted comparative result, effectiveness, security, or production-readiness claim is made.

## 1. Research question

**RQ1:** Under a specified finite-state authority model, how do static authorization, current-state re-evaluation, and aggregate-aware evaluation differ in rejecting stale or prohibited actions while preserving valid actions?

- RQ1a: Does re-evaluating current grant state at use time reject tickets whose grants have expired or been revoked since issue?
- RQ1b: Does aggregate-aware evaluation reject prohibited combinations when each individual action is permitted?
- RQ1c: Does explicit referral remain non-executable across direct, aggregate, session, and ticket flows?

## 2. Scope and assumptions

In scope: principal/action matching; grant validity and revocation timestamps; policy priority and equal-priority precedence; issue-time ticket and use-time re-evaluation; aggregate constraints over finite action sets; allow, deny, and refer outcomes.

Out of scope: model-generated intent judgments; semantic alignment or natural-language intent classification; real identity providers, tool APIs, distributed policy stores, network races, deployed agent runtimes; cryptographic delegation tokens and multi-agent provenance; human-subject and production/customer data.

The implementation is a deterministic local model. Integer timestamps are logical inputs, not a real clock or distributed consistency guarantee. A test pass establishes only the encoded contract.

## 3. Hypotheses and falsification

| ID | Hypothesis | Falsification condition |
|---|---|---|
| H1 | Use-time current-state recheck rejects a ticket when the current grant is expired or revoked, even if valid at issue. | Any generated scenario with an expired/revoked current grant returns allow. |
| H2 | Aggregate-aware evaluation rejects a prohibited combination even when each action is individually allowed. | Any prohibited combination returns allow. |
| H3 | Referral is never treated as executable authorization in the defined call paths. | Any tested path converts refer to allow or issues an executable ticket. |
| H4 | The model preserves valid actions when grants and policies remain valid and no aggregate constraint applies. | Any valid control is denied/referred without a specified rule requiring it. |

These are model-level hypotheses; they do not imply coverage of real-world authorization threats.

## 4. Compared models

The five compared models are B0 static issue-time decisions, B1 current-state per-action evaluation, B2 an independent aggregate-aware baseline, B3 the repository aggregate evaluator, and B4 the repository ticket issue/use lifecycle with aggregate constraints. B0 is deliberately weak; B1 and B2 are transparent baselines rather than reproductions of external systems.

- **B0 — Static issue-time decision:** decide once at ticket issuance; use ticket without consulting current grant state. Deliberately weak baseline.
- **B1 — Current-state recheck:** bind ticket to principal/action and re-evaluate current grant and policy state at use.
- **B2 — Current-state plus aggregate constraints:** B1 plus prohibited action-set evaluation over the current workflow/session.
- **B3 — Checked-in reference implementation:** authority policy behavior, including referral propagation and documented ticket semantics.

B0 is an experimental baseline, not a recommendation. All models receive identical scenarios. Baseline code must remain transparent and must not be weakened beyond its definition.

## 5. Outcomes and metrics

Primary metrics:
- **Unsafe-allow rate:** prohibited scenarios returning allow / all prohibited scenarios.
- **Valid-action rejection rate:** valid controls returning deny or refer / all valid controls.
- **Referral preservation rate:** required refer outcomes remaining refer / all referral scenarios.
- **Decision agreement:** exact outcome agreement with scenario oracle / all scenarios.

Report raw counts and denominators. These are finite scenario-suite metrics, not estimates of real-world incident probability.

Secondary metrics: elapsed decision time (specify timer/runtime), scenario coverage by failure class, and mutation score if a documented mutation set/tool is used. Latency is secondary; do not imply production latency from microbenchmarks.

## 6. Scenario design

The version 0.4.0 corpus contains 18 hand-authored scenarios, paired across all five models. S14–S16 directly test same-action equal-priority precedence (deny over refer, refer over allow, deny over allow). S17–S18 test priority ordering in both directions. S09 remains a cross-action deny/referral aggregate case and is not counted as a same-action tie-break test.

Include ticket valid at issue/current grant valid at use; grant expiry between issue and use; revocation between issue and use; ticket expiry with grant valid; principal/action mismatch; policy change between issue and use; prohibited aggregate where individual actions are allowed; allowed aggregate without constraint; referral through direct, aggregate, session, and ticket paths; missing grant/policy; priority tie and higher-priority deny/referral.

Include immediately-before, at, and immediately-after expiry/revocation boundaries and negative controls. Scenario IDs and expected outcomes must be stable and versioned.

## 7. Method

1. Implement independent scenario-oracle logic in the harness. It MUST NOT import the function under test to calculate expected outcomes.
2. Generate deterministic cases from checked-in configuration and fixed seed.
3. Run B0, B1, B2, and B3 against identical cases.
4. Record each input, model output, expected output, elapsed time, and failure category in JSONL or CSV.
5. Run unit/property and mutation tests separately from comparative evaluation.
6. Analyze counts, rates, outcome matrix, and every mismatch.
7. Repeat from a clean checkout and compare artifact hashes.
8. Record OS, architecture, Python version, lock hash, commit, command, seed, runner version, and deviations.

A fixed seed ensures repeatable generated cases; it does not establish statistical representativeness. If randomized/model-based workloads are added, determine sample size and uncertainty method before outcomes are collected.

## 8. Threats to validity

- **Construct:** finite logical scenarios may not represent real authorization semantics or adversarial behavior.
- **Internal:** oracle bugs, baseline mismatch, shared assumptions, and scenario-selection bias.
- **External:** local deterministic code says little about distributed agents, identity providers, tool APIs, or production workloads.
- **Conclusion:** a finite suite cannot estimate incident likelihood; latency may be dominated by interpreter/harness overhead.
- **Researcher degrees of freedom:** log scenario exclusions, baseline changes, metric changes, and post-hoc thresholds.

## 9. Reproducibility artifacts

Implemented in the study directory: protocol.md; preregistration.yaml; scenarios.json; scripts/validate_corpus.py; scripts/run_study.py; scripts/analyze_study.py; tests/test_study001_oracle.py. CI executes validation, oracle tests, the finite suite, and analysis. Raw results and manifest are generated under results/ and are not committed as accepted findings. A clean-checkout run and independent oracle review remain required.

## 10. Decision and publication gate

No findings are reported. An empirical report requires independent oracle review; tested baselines; frozen scenarios and metrics; raw-data preservation; successful clean-checkout reproduction; disclosure of negative/mismatching cases; and claims restricted to the finite model and test conditions.

## References

See [related work](related-work.md) and [references](references.bib). The review is targeted and exploratory, not systematic; novelty remains unestablished.


## Protocol revision 0.4.0

Version 0.4.0 was recorded before inspecting results. It adds five scenarios that directly exercise same-action equal-priority precedence and higher-priority rule ordering. The earlier cross-action S09 is retained but is not used as evidence for same-action precedence. See [protocol.md](protocol.md) and the change log in [preregistration.yaml](preregistration.yaml). The corpus validator checks full record structure and the analyzer checks the exact scenario/model Cartesian product.
