# External engineering review guide

**Purpose:** Help an independent reviewer inspect the repository's strongest executable engineering claims without treating the workspace as a deployed agent platform.

## Review scope

Please assess the implementation and evidence, not the ambition of the overall research programme. The repository contains several bounded reference slices. They are not one integrated production service.

Suggested questions:

1. Can you reproduce the documented behavior from a clean checkout?
2. Are approval, authority revalidation, expiry, stale-state handling, replay, and recovery boundaries explicit?
3. Do tests distinguish authorization decisions from execution side effects?
4. Are the audit and persistence guarantees described no more strongly than the code supports?
5. Are synthetic measurements clearly separated from live-system performance?
6. What important failure mode or counterexample is missing?

Please report the exact commit SHA, Python version, operating system, commands run, failures, and any deviations from the documented setup. Reviewers should distinguish a documentation defect, a test gap, a design limitation, and an implementation defect.

## Recommended 30–60 minute path

1. Read the [root README](../README.md), especially **Evidence levels** and **Scope and limitations**.
2. Run the [CRM approval simulator](demos/crm-approval-simulator.html) to understand the scenario flow. It is an explanatory browser UI, not the Python implementation.
3. Inspect the [SQLite validation contract](../prototypes/crm_operational_copilot/VALIDATION-CONTRACT.md), [execution service](../prototypes/crm_operational_copilot/execution_service.py), and [evaluation summary](./evaluations.md).
4. Reproduce the persisted-state evaluation with `make eval`.
5. Inspect the [authority evaluator](../04-reference-implementation/authority_policy.py) and focused tests.
6. Read the [four-pillar local reference](../examples/four-pillar-reference/README.md) if you want to inspect the cross-pillar composition.
7. Finish with the [evidence ledger](./EVIDENCE.md) and [reading guide](./reading-guide.md).

For the repository-wide checks, follow [REPRODUCING.md](../REPRODUCING.md), then run:

```bash
python -m pytest -q
python -m ruff check .
```

## Evidence boundaries

- The CRM workflow and SQLite evaluation use local synthetic data; they do not connect to a live CRM, enterprise identity provider, or distributed database.
- The four-pillar reference uses a deterministic fake provider transport and synthetic authority state.
- Local tests establish only the encoded contracts and tested paths.
- The repository does not establish production deployment, customer outcomes, security certification, distributed consistency, or production latency.
- Architecture diagrams may describe target-state designs rather than implemented runtime components.

## Known open evaluation work

[Issue #68](https://github.com/Hrithikesh-Computer/production-agentic-ai/issues/68) tracks a broader reproducible comparison of static checks, execution-time revalidation, revocation, replay, policy-service unavailability, approval expiry, and scope mismatch. That work is intentionally not represented as completed. The current 11-case execution-gate benchmark is a deterministic semantic comparison covering revocation, policy changes, expiry, request/principal/policy/evidence binding, and replay. It is not a wall-clock latency or production effectiveness study. The proposed scenario families, outcome definitions, counterexamples, oracle requirements, and completion gates are recorded in the [Issue #68 comparative evaluation plan](./issue-68-comparative-evaluation-plan.md).

## Feedback format

Please include:

- Commit SHA and environment.
- Commands and scenarios actually run.
- Findings with file paths and line references.
- Severity and rationale for each finding.
- Counterexamples or additional tests that would resolve uncertainty.
- Claims in the README or evidence ledger that appear overstated or understated.

A critical review is more useful than a general endorsement. No reviewer is expected to validate the whole repository in one sitting.
