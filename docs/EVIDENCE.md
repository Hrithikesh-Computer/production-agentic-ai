# Evidence ledger — production-agentic-ai

Maturity levels describe the checked-in evidence for each scoped claim, not
production readiness: **L0** proposed; **L1** implemented local slice; **L2**
repeatable, bounded local evidence; **L3** validated against representative
non-production systems. Higher levels are not claimed here.

| Claim | Evidence | Maturity | Last verified |
|---|---|---:|---|
| The repository contains bounded local response-delivery, authority, stream-decoding, and CRM approval/audit evidence slices, not a deployed end-to-end agent. | [implementation boundary](../README.md#evidence-snapshot), [existing evidence map](../EVIDENCE.md), [CI workflow](../.github/workflows/ci.yml) | L2 | 2026-12-16; scope and evidence links reviewed |
| The CRM approval/audit variants exercise local recovery and fault cases, while downstream writer integrity, distributed coordination, and external integrations remain unverified. | [CRM evidence map](../EVIDENCE.md#crm-approvalaudit-repair-verification-2026-10-09), [CRM tests](../prototypes/crm_operational_copilot/), [CI evidence checks](../.github/workflows/ci.yml) | L2 | 2026-12-16; claims and limits reviewed |
| The local CRM execution binds requester and reviewer identities to tenant-qualified approval fields and persists an execution-intent event before the CRM write; recovery remains manual and on-demand. | [identity provider](../prototypes/crm_operational_copilot/identity_provider.py), [approval store](../prototypes/crm_operational_copilot/approvals_store.py), [execution service](../prototypes/crm_operational_copilot/execution_service.py), [contract tests](../tests/test_crm_decision_contracts.py) | L2 | 2026-12-17; local failure-injection tests |
| CI runs tests, coverage gates, a Python 3.14 dependency audit, Markdown-link checks, and type checks. | [CI workflow](../.github/workflows/ci.yml), [development lock](../requirements-dev.lock) | L2 | 2026-12-17; workflow configuration reviewed |
| The main CRM diagram marks user, model, tool-result, and third-party data as untrusted and distinguishes the proposed architecture from separate local evidence slices. | [architecture source](architecture.mmd), [README architecture](../README.md#architecture), [repository threat model](threat-model.md) | L0 | 2026-12-16; conceptual design, not an implemented service |
| The README states the proposed CRM design and its implementation boundary. | [scope and limitations](../README.md#scope-and-limitations), [CRM tests](../prototypes/crm_operational_copilot/), [fault-injection evidence](../EVIDENCE.md) | L2 | 2026-12-16; local evidence paths reviewed; design actions remain proposals |
| Canonical ADRs record response-delivery, approval, context-lifecycle, envelope, and process-local-state decisions with alternatives and explicit limits. | [ADR index](../architecture/02-decisions/README.md), [README architecture](../README.md#architecture) | L0 | 2026-12-16; decisions are proposals/local references, not deployment proof |
| The Python 3.14 development environment passes `pip-audit`. Python 3.10 still resolves `filelock==4.1.0` through the development-only `cachecontrol` dependency because fixed `filelock` releases require Python 3.11 or newer; the project has no runtime dependencies. | [CI workflow](../.github/workflows/ci.yml), [development lock](../requirements-dev.lock), [project metadata](../pyproject.toml) | L2 | 2026-12-17; audit scoped to Python 3.14, Python 3.10 limitation documented |
| The security workflow configures Gitleaks, CodeQL, and SPDX SBOM generation with pinned actions. | [security workflow](../.github/workflows/security.yml) | L1 | 2026-12-16; configuration reviewed, remote execution not verified |
| The offline CRM contract eval is reproducible and compares 17 regenerated scenario outputs with committed evidence artifacts, including a source snapshot. | [evaluation report](evaluations.md), [check script](../scripts/check_crm_validation_evidence.py), [committed artifacts](../artifacts/crm-validation/) | L2 | 2026-12-16; 17/17 regenerated scenarios passed |
| The offline response-filter demo and human-review CRM approval simulation provide deterministic local demonstrations; no model provider or live CRM is connected. | [Makefile](../Makefile), [response demo](../04-reference-implementation/adaptive-response-filter/demo.py), [approval workflow](../prototypes/crm_operational_copilot/approval_workflow.py), [observability boundary](observability.md) | L2 | 2026-12-16; demo and 311-test suite passed locally |
| The repository defines Agentic AI-specific decision, review, test, and trade-off principles plus PR/issue evidence and risk checklists and a bounded onboarding path. | [principles](PRINCIPLES.md), [contributing](../CONTRIBUTING.md), [PR template](../.github/PULL_REQUEST_TEMPLATE.md), [issue templates](../.github/ISSUE_TEMPLATE/) | L1 | 2026-12-16; artifacts reviewed locally |
| Related-project navigation links the reasoning and contract repositories and preserves the explicit boundary that the public LLM POC is not integrated with this repository. | [Related projects](../README.md#related-projects) | L1 | 2026-12-16; README links and repository boundaries reviewed |

## Latest automated verification

This status is regenerated by `make evidence`. A passing local run verifies
only the checks listed here; it does not establish a deployed service,
production availability, or customer outcomes.

<!-- evidence-status:start -->
| Check | Result | Last verified |
|---|---|---|
| Tests | 325 passed, 1 xfailed, 129 warnings in 62.40s (0:01:02) | 2026-12-17 |
| Coverage | 77.97% statement coverage | 2026-12-17 |
| Ruff | PASS | 2026-12-17 |
| Dependency audit | not configured (pip-audit unavailable) | 2026-12-17 |
<!-- evidence-status:end -->
