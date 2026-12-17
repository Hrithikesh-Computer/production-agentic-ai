# Reliability Boundary

## Evidence-backed local behavior

- **Human-in-the-loop:** the local review paths separate requester and reviewer. The SQLite validation path rechecks current identity, scope, policy, expiry, and record version before execution.
- **Idempotency and recovery:** the SQLite validation path binds execution IDs to a ledger and rejects duplicate execution; explicit recovery reconciles interrupted approval, CRM, and audit transitions.
- **Graceful degradation:** unresolved post-write audit failures are reported as unresolved rather than success. The response-filter session has bounded caller-driven missing-chunk retries and a full-buffer fallback callback.
- **Bounded resources:** the response-filter validates message, session, and aggregate-memory limits.

Evidence: [CRM contract evaluation](evaluations.md), [approval/execution tests](../prototypes/crm_operational_copilot/test_execution_service.py), and [response-filter session tests](../04-reference-implementation/adaptive-response-filter/test_reassembly_session.py).

## Not implemented or not validated

- No live model/agent runtime or production tool permissions exist in this repository.
- Response-filter retry/fallback callbacks are caller-driven; there is no scheduler or exponential backoff.
- No general circuit breaker, distributed retry policy, service-level timeout, or production fallback provider exists.
- If an execution-time denial audit write fails, the denial result is preserved and the audit error is returned, but on-demand recovery does not reconstruct that denial event.
- Local idempotency and recovery tests do not establish distributed transactions, durable production audit, or customer-system behavior.
