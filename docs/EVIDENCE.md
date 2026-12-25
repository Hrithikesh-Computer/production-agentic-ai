# Evidence ledger — production-agentic-ai

Maturity levels describe the checked-in evidence for each scoped claim, not
production readiness: **L0** proposed; **L1** implemented local slice; **L2**
repeatable, bounded local evidence; **L3** validated against representative
non-production systems. Higher levels are not claimed here.

| Claim | Evidence | Maturity | Last verified |
|---|---|---:|---|
| The repository contains bounded local response-delivery, authority, stream-decoding, and CRM approval/audit evidence slices, not a deployed end-to-end agent. | [implementation boundary](../README.md#what-is-implemented), [existing evidence map](../EVIDENCE.md), [CI workflow](../.github/workflows/ci.yml) | L2 | 2026-12-16; scope and evidence links reviewed |
| The CRM approval/audit variants exercise local recovery and fault cases, while downstream writer integrity, distributed coordination, and external integrations remain unverified. | [CRM evidence map](../EVIDENCE.md#crm-approvalaudit-repair-verification-2026-10-09), [CRM tests](../prototypes/crm_operational_copilot/), [CI evidence checks](../.github/workflows/ci.yml) | L2 | 2026-12-16; claims and limits reviewed |
| The local CRM execution binds requester and reviewer identities to tenant-qualified approval fields and persists an execution-intent event before the CRM write; recovery remains manual and on-demand. | [identity provider](../prototypes/crm_operational_copilot/identity_provider.py), [approval store](../prototypes/crm_operational_copilot/approvals_store.py), [execution service](../prototypes/crm_operational_copilot/execution_service.py), [contract tests](../tests/test_crm_decision_contracts.py) | L2 | 2026-12-17; local failure-injection tests |
| CI tests Python 3.11 through 3.15, with coverage gates, a Python 3.14 dependency audit, Markdown-link checks, and type checks. | [CI workflow](../.github/workflows/ci.yml), [development lock](../requirements-dev.lock), [hosted CI run](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/51796987655) | L2 | 2026-12-25; all five Python validation jobs passed on the PR #56 head |
| The main CRM diagram marks user, model, tool-result, and third-party data as untrusted and distinguishes the proposed architecture from separate local evidence slices. | [architecture source](architecture.mmd), [README architecture](../README.md#architecture), [repository threat model](threat-model.md) | L0 | 2026-12-16; conceptual design, not an implemented service |
| The README states the proposed CRM design and its implementation boundary. | [scope and limitations](../README.md#scope-and-limitations), [CRM tests](../prototypes/crm_operational_copilot/), [fault-injection evidence](../EVIDENCE.md) | L2 | 2026-12-16; local evidence paths reviewed; design actions remain proposals |
| The README defines evidence levels and states that no current investigation demonstrates L3 or higher environment validation. | [evidence levels](../README.md#evidence-levels), [evidence map](../REPO-MAP.md), [CRM tests](../prototypes/crm_operational_copilot/) | L2 | 2026-12-17; local evidence paths reviewed |
| Canonical ADRs record response-delivery, approval, context-lifecycle, envelope, and process-local-state decisions with alternatives and explicit limits. | [ADR index](../architecture/02-decisions/README.md), [README architecture](../README.md#architecture) | L0 | 2026-12-16; decisions are proposals/local references, not deployment proof |
| The Python 3.14 development environment passes `pip-audit`; the project declares no runtime dependencies and supports Python 3.11 or newer. | [CI workflow](../.github/workflows/ci.yml), [development lock](../requirements-dev.lock), [project metadata](../pyproject.toml) | L2 | 2026-12-17; audit scoped to Python 3.14 |
| The latest inspected hosted CI run passes all five Python validation jobs, six mutation-check groups, Markdown-link and evidence checks, the scoped coverage gate, and type checks. The Python 3.11 job reports 408 passed, 1 xfailed, and 92.30% total coverage; this is repository CI evidence, not production behavior. | [CI run #51796987655](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/51796987655), [CI workflow](../.github/workflows/ci.yml) | L2 | 2026-12-25; hosted run inspected |
| The security workflow's Gitleaks secret scan, CodeQL analysis, and SPDX SBOM generation all completed successfully on the PR #56 head. | [security workflow](../.github/workflows/security.yml), [hosted run #51796987638](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/51796987638) | L2 | 2026-12-25; all three hosted jobs passed |
| The offline CRM contract eval is reproducible and compares 17 regenerated scenario outputs with committed evidence artifacts, including a source snapshot. | [evaluation report](evaluations.md), [check script](../scripts/check_crm_validation_evidence.py), [committed artifacts](../artifacts/crm-validation/) | L2 | 2026-12-17; 17/17 regenerated scenarios passed after the contract wording update |
| The offline response-filter demo and human-review CRM approval simulation provide deterministic local demonstrations; no model provider or live CRM is connected. | [Makefile](../Makefile), [response demo](../04-reference-implementation/adaptive-response-filter/demo.py), [approval workflow](../prototypes/crm_operational_copilot/approval_workflow.py), [observability boundary](observability.md), [hosted CI run](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/51796987655) | L2 | 2026-12-25; hosted full-suite job reported 408 passed, 1 xfailed and 92.30% coverage |
| The repository defines Agentic AI-specific decision, review, test, and trade-off principles plus PR/issue evidence and risk checklists and a bounded onboarding path. | [roadmap](../ROADMAP.md), [contributing](../CONTRIBUTING.md), [PR template](../.github/PULL_REQUEST_TEMPLATE.md), [issue templates](../.github/ISSUE_TEMPLATE/) | L1 | 2026-12-16; artifacts reviewed locally |
| Related-project navigation links the reasoning and contract repositories and preserves the explicit boundary that the public LLM POC is not integrated with this repository. | [Related Projects](../README.md#reading-path) | L1 | 2026-12-16; README links and repository boundaries reviewed |

The CRM evaluation was regenerated with
`python prototypes/crm_operational_copilot/validation_harness.py --output-dir artifacts/crm-validation`;
`python scripts/check_crm_validation_evidence.py` then passed. The result
artifacts record 17/17 scenarios, CPython 3.14.6, and a run from
2026-12-17T11:07:15Z to 2026-12-17T11:08:04Z at HEAD
`2c09c37ec6a0b17bb1aa5658dccc4d6e4ee643be`. The working tree was uncommitted;
`source_snapshot_sha256` was
`e3b22da873f88fa37e94c4343eb369deece33912505cc1e80e3d806f8088e87e` and
identifies the validation inputs. This is local, not hosted-CI, evidence.

## Capability traceability

This map connects the documented problem and decision to the local implementation,
available tests, evidence boundary, and next unresolved question. It is not a
fresh test run; use the verification section below for recorded command results.

| Capability and problem | Decision and local implementation | Test evidence | Limitation | Next unresolved question |
|---|---|---|---|---|
| Adaptive response delivery: bound and validate payloads that may need chunking. | Keep an authenticated-envelope/reassembly reference separate from the article's NDJSON browser experiment; implementation is in [adaptive-response-filter](../04-reference-implementation/adaptive-response-filter/). | [Envelope tests](../04-reference-implementation/adaptive-response-filter/test_envelope.py), [reassembly tests](../04-reference-implementation/adaptive-response-filter/test_reassembler.py), [session tests](../04-reference-implementation/adaptive-response-filter/test_reassembly_session.py), and [browser evidence](../benchmarks/response-delivery/browser-matrix-evidence.md). | No real transport, integrated client reconstruction, progressive UI, or production latency evidence. | Which transport/client contract should a bounded non-production end-to-end experiment validate? |
| Authority: make bounded policy outcomes explicit and testable. | Use a deterministic local evaluator for principal/action/time grants, priority rules, and aggregate constraints in [authority_policy.py](../04-reference-implementation/authority_policy.py). | [Authority tests](../tests/test_authority_policy.py) and [referral tests](../tests/test_authority_referral.py). | No authenticated identity system, delegation runtime, or semantic-intent alignment. | What evidence and enforcement boundary would make semantic alignment testable rather than implicit? |
| NDJSON decoding: process streamed records while rejecting malformed or oversized input. | Use a bounded incremental decoder in [ndjson_stream.py](../04-reference-implementation/ndjson_stream.py). | [Decoder tests](../tests/test_ndjson_stream.py) and [guard tests](../tests/test_ndjson_guards.py). | A parser slice only; no deployed HTTP stream, retry policy, or UI integration. | Which transport and client should validate interruption and resume semantics? |
| CRM approval and audit: prevent stale or duplicate local writes and expose interrupted transitions. | Keep the [in-memory simulation](../prototypes/crm_operational_copilot/approval_workflow.py) separate from the [SQLite validation baseline](../prototypes/crm_operational_copilot/execution_service.py), which uses conditional claims, a CRM ledger, and explicit recovery. | [Execution tests](../prototypes/crm_operational_copilot/test_execution_service.py), [identity tests](../prototypes/crm_operational_copilot/test_identity_provider.py), [decision-contract tests](../tests/test_crm_decision_contracts.py), and the [17-scenario evaluation](evaluations.md). | Deterministic local identities and stores only; recovery is on-demand. Execution-denial audit failures are surfaced but not reconstructed; no distributed or production audit guarantee. | Before a non-production integration, can a real identity/CRM boundary provide tenant binding, conditional writes, idempotency, and an owned audit-reconciliation bound? |
| Observability: expose bounded delivery outcomes and CRM state transitions for local diagnosis. | Use fixed-cardinality receiver outcomes, caller-provided delivery metrics, and local CRM audit records; do not imply an operational telemetry service ([observability boundary](observability.md)). | [Receiver observability tests](../04-reference-implementation/adaptive-response-filter/test_receiver_observability.py), [CRM audit tests](../prototypes/crm_operational_copilot/test_audit_store.py), and [execution tests](../prototypes/crm_operational_copilot/test_execution_service.py). | No distributed tracing, cross-service correlation, production alerts, or redaction layer. Receiver sink failures are logged/suppressed; execution-denial audit failures are not reconstructed. | Which correlation identifiers, redaction rules, alert conditions, and ownership are required for an external validation? |
| Context lifecycle: preserve useful state without retaining unsafe or irrelevant context. | Defer implementation until a representative workflow, retention owner, and deletion rules exist ([decision](CONTEXT-LIFECYCLE-DECISION.md)). | No current context-lifecycle test or benchmark; the [research note](../02-context-and-memory/01-beyond-token-windows.md) is conceptual. | No context stream, persistent memory store, or retention policy is implemented. | Which workflow and owner-defined retention/deletion policy can support a representative experiment? |


## Hosted CI snapshot — 2026-12-25

The following are observed results from the merged four-pillar replay change (PR #56) and its associated hosted workflows. They are tied to specific commits/runs and should not be interpreted as production reliability or customer-impact metrics.

| Verification | Observed result | Evidence |
|---|---|---|
| Repository CI | 408 passed, 1 xfailed; 92.30% total coverage; five Python validation jobs and six mutation-check groups succeeded | [CI run #51796987655](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/51796987655) |
| Four-pillar integration contract | 18 passed in 4.35s on the Python 3.11 job | [Replay workflow #51796987646](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/51796987646) |
| Deterministic authority replay | `--matrix` step passed on Python 3.11, 3.12, 3.13, and 3.14 | [Replay workflow #51796987646](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/51796987646) |
| Security checks | Gitleaks, CodeQL, and SPDX SBOM jobs succeeded | [Security run #51796987638](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/51796987638) |

The older local snapshot in **Latest automated verification** remains explicitly dated 2026-12-17 because it is generated by `make evidence`; it has not been silently rewritten with hosted-CI values.

## Latest automated verification

This status is regenerated by `make evidence`. A passing local run verifies
only the checks listed here; it does not establish a deployed service,
production availability, or customer outcomes.

<!-- evidence-status:start -->
| Check | Result | Last verified |
|---|---|---|
| Tests | 352 passed, 1 xfailed in 57.19s | 2026-12-17 |
| Coverage | 80.32% statement coverage from the 347-test historical run; separate scope and run | 2026-12-17 |
| Ruff | PASS | 2026-12-17 |
| Dependency audit | PASS (Python 3.14) | 2026-12-17 |
<!-- evidence-status:end -->

### Warning cleanup verification

The earlier Python 3.14.7 baseline had 119 warnings, all SQLite
`ResourceWarning`s for unclosed connections; no deprecation, runtime,
dependency, test-framework, or type/configuration warnings were reported.
The test setup helpers now register store cleanup in
[test_execution_service.py](../prototypes/crm_operational_copilot/test_execution_service.py)
and [test_crm_validation_scenarios.py](../tests/test_crm_validation_scenarios.py).
The final warning-as-error run reported zero warnings.

### Mutation-check finding

The local mutation reproduction found one surviving authority mutant:
removing the positive-TTL guard could still produce a `ValueError` from the
`Ticket` constructor, so the original test only asserted an exception and did
not distinguish the invalid-TTL contract. The test now asserts the exact
`"ttl must be positive"` error, preserving a separate API-level guard. This is
a test-quality gap, not evidence of a runtime or coverage failure.

Command:
`python -m pytest -q -W error --cov=envelope --cov=reassembler --cov=ndjson_stream --cov-branch --cov-report=term-missing --cov-fail-under=90`

Result: **347 passed, 1 xfailed**, 92.30% scoped coverage; completed
2026-12-17 07:48:29–07:49:31 UTC on Python 3.14.7. The local worktree was
uncommitted at HEAD `8c75e004fc55f596d11780d37f68f468271967a6`; this is local
verification, not a remote CI result.
