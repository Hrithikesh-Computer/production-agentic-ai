# Study 001 protocol

**Protocol version:** 0.4.0  
**Status:** Draft for review; not externally preregistered  
**Study ID:** PAA-RS-001

## Experimental unit

One scenario-model execution. Eighteen scenarios are paired across five models. The corpus is finite and explicit; proportions are not population probabilities.

## Independent variables

Model (B0–B4); scenario class; grant state (valid, expired, revoked, missing, principal mismatch); policy state (unchanged or changed between issue and use); aggregate constraint (absent, present); decision effect (allow, deny, refer); policy priority and equal-priority conflicts.

## Dependent variables

Primary: model-contract agreement against `expected_by_model`; scenario-level policy agreement against `expected`; unsafe allows (actual allow when scenario-level expected is deny); valid-control rejections (actual is not allow when scenario-level expected is allow); referral mismatches (actual is not refer when scenario-level expected is refer); and mismatch class. These agreement measures answer different questions and must never be conflated.

Secondary: local execution latency. Correctness and timing are separate measurements. Timing is diagnostic only and carries no production performance claim.

## Models

- **B0 — Static issue-time:** evaluates issue-time grant and policy snapshots; deliberately does not re-check current state or aggregate constraints.
- **B1 — Current-state per-action:** evaluates each action against current grant and policy state; does not evaluate aggregate constraints.
- **B2 — Independent aggregate-aware:** independently evaluates current state and applies explicit aggregate constraints.
- **B3 — Repository aggregate evaluator:** invokes the checked-in aggregate evaluator.
- **B4 — Repository ticket lifecycle:** issues a ticket using issue-time state, re-evaluates current grant and policy state at use, then applies aggregate constraints to the requested action set.

B0 is intentionally weak and is not a recommended architecture. B1 and B2 are transparent baselines, not reproductions of external systems.

## Oracle

Expected outcomes are explicitly stored per scenario and per model in `scenarios.json`. The model-specific matrix is a human-authored contract; the independent reference procedure is used to execute B0–B2, not to generate or certify the expected matrix. The runner's independent decision procedure must not call `evaluate_authority`, `use_ticket`, `evaluate_aggregate_authority`, or wrappers around those functions. The implementation under test is called only for B3 and B4. Oracle logic and all expected outcomes require independent review before confirmatory interpretation.

## Workload and repetitions

Primary correctness is exact behavior over the frozen finite corpus; run each scenario once per model. Timing uses five warm-up executions and 30 measured executions per scenario/model. Report median and 95th percentile as local diagnostic values. Timing repetitions are not independent correctness samples and are not used to infer production performance.

## Exclusions

Exclude only malformed scenario records that fail schema validation before execution. Preserve validation errors separately and report counts. Model mismatches and exceptions remain failures in the primary result.

## Analysis

For each model report model-contract matches, scenario-level policy matches, scenario count, unsafe allows, valid-control rejections, referral mismatches, mismatches by class, and allow/deny/refer confusion counts. Safety metrics must use the scenario-level `expected` field, never the model-specific `expected_by_model` value; otherwise deliberately weak baselines would have their unsafe behavior scored as correct. Report timing separately with repetitions, median and p95. Do not calculate population accuracy or significance from this finite synthetic corpus.

## Deviations

Record every deviation with date, reason, author, affected outcomes, and whether it preceded outcome inspection. Post-result changes require a new protocol version and separation of confirmatory from exploratory analysis.

## Environment capture

Record OS, architecture, Python version, dependency-lock hash, Git commit, working-tree state, command, scenario hash, runner and analyzer hashes, protocol and preregistration hashes, raw-results hash, and timing-results hash. Do not claim environment reproducibility without these fields.

## Version 0.4.0 protocol revision (pre-results)

Before inspecting study outcomes, the corpus was expanded from 13 to 18 scenarios to directly test the reference policy's documented precedence rules. S14–S16 exercise equal-priority effects on the same action (deny over refer, refer over allow, deny over allow). S17–S18 exercise priority ordering (higher-priority allow over lower-priority deny, and higher-priority deny over lower-priority allow). The previous S09 remains a cross-action aggregate decision case and is not treated as a same-action tie-break test. This revision changes the frozen protocol version to 0.4.0. It is a dated pre-results change, not a post-hoc adjustment based on observed outcomes.
