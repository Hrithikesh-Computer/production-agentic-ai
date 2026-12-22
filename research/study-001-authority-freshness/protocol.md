# Study 001 protocol

**Protocol version:** 0.1.0  
**Status:** Draft for review; not externally preregistered

## Experimental unit

One scenario-model execution. Scenarios are paired across models. The corpus is finite and explicit; proportions are not population probabilities.

## Independent variables

Model (B0–B3); scenario class (valid, expired, revoked, mismatch, aggregate, referral, policy conflict); boundary position (before/at/after expiry or revocation); policy state (unchanged/changed between issue and use).

## Dependent variables

Returned effect (allow/deny/refer); exact oracle agreement; unsafe-allow indicator; valid-action rejection indicator; referral-preservation indicator; elapsed wall-clock time as a secondary diagnostic.

## Oracle

Expected decisions must be derived from separately reviewed declarative scenario specifications. The oracle MUST NOT call evaluate_authority, use_ticket, evaluate_aggregate_authority, or wrappers around those functions. Each expected result includes a reason code.

## Baselines

B0 is a deliberately static issue-time ticket baseline. B1 rechecks current state at use. B2 adds aggregate constraints. B3 is the checked-in reference implementation. Baseline semantics must be documented and tested. B0 is not presented as production quality.

## Workload and repetitions

Primary correctness is exact behavior over the frozen finite corpus; run each scenario once per model. If timing is reported, perform a separate repeated timing pass with warm-up and at least 30 repetitions per scenario/model. Report median, interquartile range, and sample counts. Do not treat timing repetitions as independent correctness samples.

## Exclusions

Exclude only malformed scenario records that fail schema validation before execution. Preserve them in a separate validation-error file and report counts. Model mismatches, exceptions, timeouts, and slow cases remain failures in the primary result.

## Analysis

For each model report scenario count, exact correct count, unsafe allows/prohibited scenarios, valid rejections/valid controls, referral preservation/referral scenarios, mismatches by class, and allow/deny/refer confusion matrix. Timing summaries are optional and secondary.

If exact binomial intervals are reported, label them descriptive for the finite suite; do not claim population inference. Raw counts and coverage are primary.

## Deviations

Record every deviation with date, reason, author, affected outcomes, and whether it preceded outcome inspection. Post-result changes require a new protocol version and separation of confirmatory from exploratory analysis.

## Environment capture

Record OS, architecture, Python version, package-lock hash, Git commit, command, seed, and runner version. Do not claim environment reproducibility without these fields.
