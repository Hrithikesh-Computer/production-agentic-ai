# Observability Boundary

## Local signals

- The response-filter reference emits `DeliveryMetrics` through a caller-supplied sink and uses a monotonic timer for local serialization duration.
- `ReceiverOutcome` provides fixed-cardinality protocol outcomes without request-specific data.
- The CRM validation variants write correlated local approval, execution, ledger, and audit records; contract tests exercise audit recovery.
- The CRM CLI and in-memory example emit local JSONL run/audit records.

## Limits

These are local reference signals, not an operational observability backend. There is no distributed tracing, cross-service correlation, deployment telemetry, or production alerting. The response-filter event sink is best-effort and suppresses sink exceptions. CRM audit persistence is local and is not claimed to be tamper-resistant. No prompt or CRM-data redaction layer is provided.

## Failure taxonomy

The response-filter receiver distinguishes bounded outcomes such as integrity rejection, authentication rejection, session/resource-limit rejection, expiry, retry-callback failure, and decoder poisoning. CRM workflow results distinguish approval states, invalidation reasons, execution outcomes, and unresolved audit recovery. Use the existing categories for local diagnosis; do not treat them as a production SLO or full incident taxonomy.
