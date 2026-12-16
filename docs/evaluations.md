# Local CRM Contract Evaluation

This is a deterministic local evaluation of the SQLite-backed CRM approval and execution contract. It is not an agent/LLM behavior evaluation: no model or live CRM is connected.

## Reproduce

Run `make setup`, then `make eval`. The command runs [`check_crm_validation_evidence.py`](../scripts/check_crm_validation_evidence.py), which regenerates results in a temporary directory, validates the environment/source snapshot, and compares the deterministic evidence with the checked-in artifacts. The scenario definitions are in the [validation contract](../prototypes/crm_operational_copilot/VALIDATION-CONTRACT.md).

## Results

| Slice | Result | Failure modes covered | Cost / latency |
|---|---:|---|---|
| Approval, scope, expiry, stale-state, and policy checks (S01-S08) | 8/8 passed | Missing/pending approval, revoked scope, expiry, stale record, policy drift | Not measured |
| Concurrency, recovery, replay, rejection, and execution (S09-S17) | 9/9 passed | Competing claims, interrupted writes, audit failure, duplicate execution, denial | Not measured |
| **Total contract scenarios** | **17/17 passed (100%)** | Deterministic local SQLite contract only | No model/provider calls; no agent cost or latency |

The repository separately records a 50-process concurrency scenario within S09. These results do not establish distributed-database behavior, production reliability, or model quality.
