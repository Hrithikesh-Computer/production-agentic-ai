# Threat Model: Repository Evidence and Local Implementations

**Scope:** the local response-filter reference, bounded authority evaluator, and CRM prototype/validation variants. The full proposed CRM architecture threat analysis remains in [architecture/04-threat-model.md](../architecture/04-threat-model.md). This summary distinguishes tested repository behavior from proposed production controls; it is not a security certification.

## Assets and boundaries

- Local request/response data, envelope integrity keys, CRM-like records, approval state, audit events, and dependency/build integrity.
- Trust boundaries: caller to reference library; model output to application policy (no model runtime is present); local CRM prototype to its mock/SQLite stores; contributor changes to CI.

## STRIDE and LLM-specific review

| Threat | Repository evidence and tests | Remaining gap |
|---|---|---|
| Spoofing | The CRM prototype checks local principal scopes and expiry; the deterministic identity provider has focused tests in [`test_identity_provider.py`](../prototypes/crm_operational_copilot/test_identity_provider.py). | Identities and tokens in the prototype are local fixtures, not enterprise authentication. |
| Tampering | The response envelope validates fields and limits, verifies HMAC, and rejects conflicting chunks; see [`test_envelope.py`](../04-reference-implementation/adaptive-response-filter/test_envelope.py) and `test_hmac_rejects_tampering_even_if_crc_is_recomputed` in [`test_reassembler.py`](../04-reference-implementation/adaptive-response-filter/test_reassembler.py). | Shared-key provisioning, rotation, transport confidentiality, and endpoint compromise are outside the reference slice. |
| Repudiation | CRM approval and execution paths emit local audit events; tests cover correlated state and audit recovery in [`test_execution_service.py`](../prototypes/crm_operational_copilot/test_execution_service.py) and [`test_crm_decision_contracts.py`](../tests/test_crm_decision_contracts.py). | These local stores are not a customer-operated, tamper-resistant production audit service; no general log-redaction layer is present. |
| Information disclosure | Examples use local/mock data; response-filter documentation explicitly limits its key and transport guarantees. | No prompt/response redaction or production secrets-management system is implemented. Do not add real customer data or credentials. |
| Denial of service | Envelope, chunk, session, and aggregate-memory limits are validated; retry counts are bounded in the response-delivery session; tests cover configured limits and retry/fallback behavior. | Retries are caller callbacks, not scheduled exponential backoff. There is no general service timeout, rate limiter, or circuit breaker. |
| Elevation of privilege | The bounded evaluator matches principal, action, grant time, and policy; CRM approval/execution tests cover current-scope rechecks and denial before writes. See [`test_authority_policy.py`](../tests/test_authority_policy.py), [`test_approval_workflow.py`](../prototypes/crm_operational_copilot/test_approval_workflow.py), and [`test_execution_service.py`](../prototypes/crm_operational_copilot/test_execution_service.py). | The CRM examples have no live identity provider, live CRM connector, or production tool runtime. |
| Prompt injection / insecure output handling | No model runtime is connected to the CRM examples; the approval simulation treats writes as proposals requiring human review and authority checks. | Prompt injection and model-output validation are not implemented or tested as runtime controls. |
| Dependency risk | CI installs the hash-locked development requirements and runs `pip-audit` in [`.github/workflows/ci.yml`](../.github/workflows/ci.yml). | This does not certify runtime deployments or dependencies outside the lock file. |

## Control inventory

| Requested control | Evidence-backed status |
|---|---|
| Input validation and bounded resources | Implemented in the local envelope/decoder and CRM mock/prototype paths; focused rejection and limit tests are cited above. |
| Timeouts | SQLite connections have a configured lock-wait timeout; this is not a network/model request timeout. No live provider request exists. |
| Retry and recovery | The response filter has bounded caller-driven missing-chunk retry/fallback; CRM validation includes explicit recovery and fresh execution checks. Neither implements a general exponential-backoff service policy. |
| Circuit breaker | Not implemented. |
| Least-privilege access | Local action-/scope-bound evaluator and approval rechecks are tested; no production identity or agent-tool permissions are implemented. |
| Audit logging | Local JSONL/SQLite evidence paths are tested; no production audit guarantee is claimed. |
| Redaction | Not implemented or tested as a reusable control. Avoid logging or committing sensitive values. |

## OWASP Top 10 for LLM Applications (2026)

The CRM agent architecture is proposed, not implemented. This mapping describes the current repository evidence and must not be read as a control assessment of a deployed agent.

| OWASP risk | Applicability and evidence | Remaining gap |
|---|---|---|
| LLM01 Prompt Injection | No model runtime is present; local tests do not exercise prompt injection. | The proposed agent has no prompt-injection defense or adversarial model evaluation. |
| LLM02 Sensitive Information Disclosure | No live provider path; examples use local/mock data. | No prompt/response redaction, production secret manager, or provider data controls. |
| LLM03 Excessive Agency | Proposed CRM actions require human review and authority rechecks; local authority/approval variants test bounded rules. | No model-connected tool runtime or production authorization system exists. |
| LLM04 Supply Chain | Dependency risk is applicable; the current local lock-file audit found no known vulnerabilities, and the security workflow is configured to create an SBOM. | Remote security workflow and SBOM results are not verified. |
| LLM05 Data and Model Poisoning | Not applicable to current implementation; no training or model/data ingestion pipeline. | No model/data provenance controls. |
| LLM06 Unbounded Consumption | No LLM request path; local decoders and response handling enforce bounded input sizes and retry counts in tested slices. | No general service-level rate, token, or cost budget. |
| LLM07 Misinformation | No model output is produced by repository code. | No factuality evaluation for a future model integration. |
| LLM08 Hidden Context Exposure | No model context is implemented. | Reassess before integrating a provider or persistent context. |
| LLM09 Vector and Embedding Weaknesses | No vector database, embeddings, or retrieval path is implemented. | Reassess if retrieval is added. |
| LLM10 Improper Output Handling | No model-output path exists; local parsers validate bounded protocol envelopes and CRM proposals are subject to approval checks. | No model-output schema or semantic validation is implemented. |

## Operating guidance

- Treat model output, if integrated later, as untrusted data and never as authorization.
- Keep human approval, current authority checks, and CRM-side authorization distinct.
- Do not infer production security from local tests, HMAC, or SQLite experiments.
- Resolve the open risks in the proposed STRIDE model with system owners before any customer pilot.
