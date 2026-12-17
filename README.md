# Production Agentic AI

[![Security](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/security.yml/badge.svg)](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/security.yml)
[![CI](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/ci.yml)
[![CodeQL](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/security.yml/badge.svg?job=codeql)](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/security.yml)

A research-oriented engineering handbook for designing and validating reliable production AI systems.

## What this is

This is a focused research and reference repository on production agentic AI reliability. It centers on two primary themes, with failure modes treated as a lens across both:

- Agent architecture, including authority and intent as research hypotheses
- Context engineering and lifecycle management

Response delivery is a production failure case used to examine reliability trade-offs, not a third standalone theme. The repository contains explicit evidence boundaries and two narrow, tested local reference slices: the `adaptive-response-filter` protocol example and the bounded authority evaluator.

## What this is not

- Not a production platform, framework, or agent runtime.
- Not a live CRM, EMR, governance, or multi-agent system.
- Not a collection of enterprise design sketches; those are retained under `archive/`.
- Does not claim production measurements or deployed results for the research notes.

## Current Implementation Boundary

The implemented slices include a local authenticated-envelope/reassembly protocol with CRC32, HMAC-SHA256, and a whole-response digest; a bounded authority evaluator; an incremental NDJSON decoder; a browser harness for an NDJSON-over-HTTP candidate; an in-memory CRM workflow simulation; and separate SQLite-backed approval/audit validation variants. The SQLite prototype now keeps review decisions non-executable until the approval audit event is durable and provides explicit recovery for interrupted review and CRM execution paths. These are deterministic local validations only: none of the CRM examples is a live CRM, identity provider, model integration, production approval service, or production runtime. Downstream audit-writer integrity, operational recovery ownership, shared-database-specific behavior, and external integration remain separate boundaries.

The active runtime and dependency boundary is documented once in [ROADMAP.md](./ROADMAP.md#systemic-dependencies--future-research-context) and [04-reference-implementation/README.md](./04-reference-implementation/README.md).

## Architecture

The CRM diagram is a proposed target: employee identity, CRM authorization, model access, approval, and audit all cross explicit trust boundaries. It is not a map of deployed services. The repository separately contains local response-filter, authority-evaluator, and CRM approval/audit validation slices; they do not form a deployed end-to-end agent.

Source: [`docs/architecture.mmd`](docs/architecture.mmd). See the [proposed solution overview](./architecture/00-solution-overview.md), [container view](./architecture/01-context-and-containers.md), [threat model](./architecture/04-threat-model.md), and [ADR catalog](./docs/adr/README.md).

```mermaid
flowchart LR
    subgraph untrusted["UNTRUSTED INPUTS AND RESULTS"]
        employee["Employee request"]
        model_output["Model output / proposed action"]
        tool_result["CRM/tool results"]
        provider_reply["Third-party API responses"]
    end
    subgraph people["Human review boundary"]
        reviewer["Authorized human reviewer"]
    end
    subgraph proposed["PROPOSED CRM COPILOT — NOT AN IMPLEMENTED SERVICE"]
        orchestrator["Agent orchestration"]
        policy["Identity-bound read policy"]
        read["Read connector"]
        context["Task-scoped context"]
        proposal["Structured action proposal"]
        approval["Approval workflow"]
        recheck["Authority and current-state recheck"]
        write["Controlled write connector"]
        audit["Correlated decision and outcome events"]
        employee --> orchestrator
        orchestrator --> policy
        policy --> read
        read --> tool_result
        tool_result --> context
        context --> orchestrator
        orchestrator --> proposal
        model_output --> orchestrator
        proposal --> reviewer
        reviewer --> approval
        approval --> recheck
        recheck --> write
        policy --> audit
        approval --> audit
        recheck --> audit
        write --> audit
    end
    subgraph third_party["THIRD-PARTY TRUST BOUNDARIES"]
        identity["Enterprise identity provider"]
        crm["Customer CRM"]
        model["Model provider"]
        auditstore["Customer-controlled audit service"]
    end
    identity --> policy
    read --> crm
    orchestrator --> model
    model --> provider_reply
    provider_reply --> model_output
    write --> crm
    audit -->|"proposed audit events"| auditstore
    subgraph local["Separate implemented local evidence slices"]
        filter["Response-filter reference"]
        authority["Bounded authority evaluator"]
        sqlite["SQLite CRM validation variants"]
        tests["Local tests and evidence"]
        filter --> tests
        authority --> tests
        sqlite --> tests
    end
```

### Deliberately Not Built

- **A deployed end-to-end agent or CRM integration:** the CRM architecture is
  a proposal; local reference slices are separate and do not form that system.
- **General-purpose persistent agent memory:** cross-session memory is deferred
  until representative workflows, data ownership, retention, and deletion
  requirements exist.
- **A portable signed approval token or production audit guarantee:** the
  proposal favors server-side, action-bound approval and live policy checks;
  local SQLite tests do not establish deployment durability or tamper resistance.

### How This Fails

The proposed CRM workflow below is not implemented. The “next” column describes
the safety response the design calls for; it is not evidence that a deployed
service performs it.

| Failure mode | Detection | What happens next |
|---|---|---|
| A requester or reviewer is spoofed, revoked, out of scope, or no longer authorized. | Local identity/authority prototypes test scope, expiry, and current-policy checks; production identity integration is absent. | Deny the action and refer to an authorized human/identity owner. Do not infer identity from model output. |
| Prompt injection or a model proposes an unauthorized action. | There is no model runtime in the local CRM examples, so this threat has no runtime test here. | Treat model output as untrusted; require action-bound human approval and a fresh authority check before any write. Escalate unresolved ambiguity. |
| Approval is stale, replayed, or no longer matches the current CRM record. | Local SQLite variants test expiry, conditional claims, record-version checks, replay, and approval/audit recovery. | Keep execution blocked; require a fresh review after state changes. These local checks do not prove behavior against a live CRM. |
| Approval/audit persistence fails or the shared local database is corrupt. | Fault-injection tests classify recoverable pending state and unavailable/corrupt state; the current and fixed variants differ in rollback/recovery behavior. | Fail closed: do not execute the write; use the variant's explicit recovery path or escalate to a designated operator once ownership is assigned. Production recovery ownership remains undefined. |
| A response stream is truncated, malformed, or has invalid integrity metadata. | Local envelope/decoder tests exercise size, ordering, digest, and malformed-record cases; synthetic browser evidence is separate. | Reject incomplete/corrupt output and use only bounded caller-driven retry/fallback where the reference protocol supports it; no CRM client integration is claimed. |

### Evidence levels

- **L0 — Conceptual:** analysis, hypothesis, or proposed architecture; no executable behavior for the claim.
- **L1 — Executable:** a local reference implementation exists.
- **L2 — Reproducible:** local tests or benchmarks reproduce bounded behavior under stated conditions.
- **L3 — Environment validated:** tested against representative external systems in a bounded non-production environment.
- **L4 — Operational:** deployed with telemetry, failure handling, and named operational ownership.
- **L5 — Production validated:** evidence from an actual production or customer setting, with scope and conditions recorded.

| Slice | Evidence present | Boundary |
|---|---|---|
| Response delivery | Local envelope/reassembly code, tests, demo, and synthetic browser experiments ([implementation](04-reference-implementation/adaptive-response-filter/), [benchmark evidence](benchmarks/response-delivery/browser-matrix-evidence.md)) | Synthetic and runtime-dependent; no production-network or customer measurements. |
| Authority policy | Deterministic bounded evaluator and local tests ([code](04-reference-implementation/authority_policy.py), [tests](tests/test_authority_policy.py)) | Does not establish authenticated identity or semantic alignment. |
| NDJSON decoding | Incremental decoder and malformed/size/failure-guard tests ([code](04-reference-implementation/ndjson_stream.py), [tests](tests/test_ndjson_stream.py)) | A local parser slice, not a deployed transport or client integration. |
| CRM approval and audit | In-memory workflow plus a separate SQLite validation baseline and comparison variants, contract tests, and evidence checks ([prototype](prototypes/crm_operational_copilot/), [evidence](EVIDENCE.md)) | No live CRM, identity provider, model runtime, distributed coordination, or production audit guarantee. |
| Context lifecycle | Research hypothesis and explicit deferral ([research note](02-context-and-memory/01-beyond-token-windows.md), [decision](CONTEXT-LIFECYCLE-DECISION.md)) | No local context-lifecycle implementation or benchmark. |

### Decision Records

The canonical ADR catalog contains five records, including alternatives and
trade-offs. Start with [ADR-001: response delivery](architecture/02-decisions/ADR-001-response-delivery.md),
[ADR-002: approval evidence and signing](architecture/02-decisions/ADR-002-approval-signing.md),
and [ADR-003: context lifecycle deferral](architecture/02-decisions/ADR-003-context-lifecycle-deferral.md).

## Limitations and Non-Goals

- The repository is a research handbook with narrow local reference slices, not a production agent platform or live CRM integration.
- The CRM architecture is proposed. Real identity, CRM, model-provider, approval, and audit integrations are not present or customer-validated.
- The local CRM slice binds approval identities to tenant-qualified lookups and records execution intent before a CRM mutation. Recovery is on-demand only; no scheduler, operational owner, or RTO is implemented.
- Local tests and SQLite contention experiments do not establish distributed consistency, production availability, tamper-resistant audit, or operational recovery.
- No production deployment, customer outcome, or L3+ environment validation is claimed; maturity applies to individual evidence slices only.

## Security

See [SECURITY.md](SECURITY.md) for private vulnerability reporting, [the repository threat model](docs/threat-model.md) for implemented local controls and gaps, and the [proposed CRM STRIDE model](architecture/04-threat-model.md) for discovery risks that are not claims about implemented services.
See the [current evidence ledger](docs/EVIDENCE.md) for a concise claim-to-evidence map and the latest local verification status.

### Security Checks

| Attack or probe | Expected defense | Result |
|---|---|---|
| Oversized or malformed protocol records | Reject records that exceed decoder/envelope limits or violate structure and integrity. | Covered by [`test_envelope.py`](04-reference-implementation/adaptive-response-filter/test_envelope.py) and [`test_reassembler.py`](04-reference-implementation/adaptive-response-filter/test_reassembler.py); local CI includes these tests. |
| Stale, replayed, or unauthorized approval | Fail closed before writes; recheck current authority and record state. | Covered by [`test_approval_workflow.py`](prototypes/crm_operational_copilot/test_approval_workflow.py) and [`test_execution_service.py`](prototypes/crm_operational_copilot/test_execution_service.py) for local variants only. |
| Prompt injection or model-output tampering | Not applicable to the implemented slices: there is no model runtime. | The proposed CRM design still requires untrusted-output handling; no runtime defense is claimed. |
| Secret-like values in repository history | Scan commits with Gitleaks. | Workflow configured; remote execution has not yet been verified. |
| Vulnerable dependencies | Run `pip-audit` against the hash-locked development environment. | Pass locally: no known vulnerabilities after updating affected lockfile packages; see [`requirements-dev.lock`](requirements-dev.lock) and [`docs/EVIDENCE.md`](docs/EVIDENCE.md). Remote workflow execution is unverified. |

### Further Reading

- [Roadmap](ROADMAP.md) and [repository map](REPO-MAP.md) — current scope and directory inventory.
- [Architecture and decisions](architecture/README.md) — proposed CRM design and its alternatives.
- [Evidence ledger](docs/EVIDENCE.md) and [evidence record](EVIDENCE.md) — claims, verification, and explicit limits.
- [Capability traceability](docs/EVIDENCE.md#capability-traceability) — problem, decision, implementation, tests, limitations, and open questions.
- [Engineering principles](ROADMAP.md), [contribution guide](CONTRIBUTING.md), and [security policy](SECURITY.md).
- [Benchmarks](benchmarks/README.md) — bounded local measurements and their limitations.

## Research Trail and Evidence Levels

Each investigation should connect the engineering question to its architecture, decision, executable slice, tests or benchmark, evidence record, known limits, and next validation. These levels describe the strongest evidence currently present for a specific slice; they do not rate production readiness.

| Level | Meaning |
|---|---|
| L0 — Conceptual | Analysis, hypothesis, or proposed architecture; no executable behavior for the claim |
| L1 — Executable | A local reference implementation exists |
| L2 — Reproducible | Local tests or benchmarks reproduce the bounded behavior under stated conditions |
| L3 — Environment validated | Tested against representative external systems in a bounded non-production environment |
| L4 — Operational | Deployed with telemetry, failure handling, and named operational ownership |
| L5 — Production validated | Evidence from an actual production or customer setting, with scope and conditions recorded |

| Investigation slice | Current level | Evidence trail and boundary |
|---|---|---|
| Response delivery | L2 | [Engineering question and implementation boundary](./03-production-lessons/01-adaptive-response-delivery.md) → [ADR-001](./architecture/02-decisions/ADR-001-response-delivery.md) → [reference implementation and tests](./04-reference-implementation/adaptive-response-filter/) → [browser evidence and limitations](./benchmarks/response-delivery/browser-matrix-evidence.md). Measurements are synthetic and runtime-dependent; representative CRM payloads, a second browser engine, and client decompression costs remain open. |
| Context lifecycle | L0 | [Lifecycle question and hypothesis](./02-context-and-memory/01-beyond-token-windows.md). No context-lifecycle implementation or benchmark is currently present. |
| Authority policy evaluator | L2 | [Authority and intent question](./01-agent-architecture/01-agent-authority-and-intent.md) → [bounded evaluator](./04-reference-implementation/authority_policy.py) → [tests](./tests/test_authority_policy.py). This local evaluator does not establish authenticated identity or semantic alignment. |
| CRM approval workflow | L2 | [Proposed architecture](./architecture/00-solution-overview.md) → [approval decision](./architecture/02-decisions/ADR-002-approval-signing.md) → [in-memory simulation](./prototypes/crm_operational_copilot/approval_workflow.py) and separate [SQLite validation variants](./prototypes/crm_operational_copilot/variants/) → [evidence and limitations](./EVIDENCE.md). The local SQLite paths keep failed review decisions non-executable until audit recovery or transactional commit; downstream writer integrity, shared-database corruption recovery, and external integration remain unresolved or unverified. |

No current investigation slice demonstrates L3 or higher. The highest-value next evidence is a bounded non-production validation using real identity, conditional CRM writes, durable audit, rollback, telemetry, and named operational ownership; it is a proposed next step, not an existing capability.

## Repository Capability Statement

| Category | Status in this repo | Evidence |
|---|---|---|
| Executable implementation | Local Python reference slice for adaptive response delivery | Tests, demo, and code under [04-reference-implementation/adaptive-response-filter](04-reference-implementation/adaptive-response-filter) |
| CRM approval workflow simulation | In-memory proposal, human-review, authority recheck, mock update, and JSONL audit sequence | [approval_workflow.py](prototypes/crm_operational_copilot/approval_workflow.py) and focused tests; no live CRM, authenticated identity, or durable state |
| CRM approval/audit validation experiment | Separate current and fixed SQLite variants with local transaction, review-audit recovery, execution-audit recovery, and fault-injection tests | [Variant implementations](prototypes/crm_operational_copilot/variants/) and [repair evidence](EVIDENCE.md); no live CRM or identity provider, and no production audit guarantee |
| Research articles | Documented engineering analysis and trade-off discussions | Markdown articles and diagrams in this repository |
| Research hypotheses | Context lifecycle and authority/intent analyses | No context-lifecycle benchmark; a small time-bounded authority policy evaluator exists but does not implement semantic alignment |
| External / absent | EMR, Spark, PostgreSQL/RDS pipelines, production deployments, and cloud service stacks referenced in archived examples | Not present in the checked-in repository; not measured here |

## Featured Investigations

1. **Adaptive Response Delivery** — [Investigation](./03-production-lessons/01-adaptive-response-delivery.md), [reference implementation and tests](./04-reference-implementation/adaptive-response-filter/), and [browser evidence](./benchmarks/response-delivery/browser-matrix-evidence.md). The strongest empirical slice here, with synthetic, runtime-dependent results and clear open validation questions.
2. **Context Lifecycle** — [Research note](./02-context-and-memory/01-beyond-token-windows.md) on what information should survive across interactions. Currently L0: no local implementation or benchmark.
3. **Agent Authority** — [Authority and intent research](./01-agent-architecture/01-agent-authority-and-intent.md), alongside a [bounded policy evaluator](./04-reference-implementation/authority_policy.py) and [tests](./tests/test_authority_policy.py). The evaluator is local and deterministic; it does not establish authenticated identity or semantic alignment.
4. **CRM Operational Copilot** — [Proposed architecture](./architecture/README.md), [in-memory approval workflow simulation](./prototypes/crm_operational_copilot/approval_workflow.py), and separate [SQLite approval/audit validation variants](./prototypes/crm_operational_copilot/variants/). The fixed variant has bounded local rollback/retry tests; the [evidence record](./EVIDENCE.md) documents remaining failure modes. Neither example is a live CRM integration.

Supporting artifacts: [NDJSON decoder](./04-reference-implementation/ndjson_stream.py), [referral tests](./tests/test_authority_referral.py), [CRM workflow tests](./prototypes/crm_operational_copilot/test_approval_workflow.py), and [approval/audit contract tests](./tests/test_crm_decision_contracts.py).

The out-of-scope [EMR-to-PostgreSQL architecture analysis](./archive/design-sketches-2026/02-emr-to-postgresql-ingestion-architecture.md) is retained in the design archive.

Historical design sketches, evaluations, and dated review records are retained under [archive/](./archive/) and are not current project guidance.

## How to Review This in 30 Minutes

This is a proposed design plus local simulation, not a deployed CRM product. Use this path to inspect the design and verify one safety control:

1. Read the [solution overview](./architecture/00-solution-overview.md) for the problem, scope, intended outcome, and what is not implemented.
2. Open the [C4 container diagram](./architecture/diagrams/c4-containers.mmd) and follow the [context and containers notes](./architecture/01-context-and-containers.md). The identity provider, CRM, model provider, approval queue, authority gateway, and audit store are proposed components.
3. Read the [ADR index](./architecture/02-decisions/README.md) and the [authority options analysis](./architecture/03-options-analysis.md) to see alternatives, trade-offs, and provisional choices.
4. Scan the [STRIDE threat model](./architecture/04-threat-model.md), especially the flow IDs for model prompt injection, approval replay, and the recheck-before-write boundary.
5. Run `python prototypes/crm_operational_copilot/approval_workflow.py` and `python -m pytest -q prototypes/crm_operational_copilot/test_approval_workflow.py tests/test_authority_referral.py`. The simulation uses in-memory mock records; the tests cover approval, binding, current requester/reviewer authority, stale records, expiry, and replay. For the separate SQLite validation, run `python -m pytest -q prototypes/crm_operational_copilot` and review its validation contract and evidence; neither path contacts a vendor system.

For deeper discovery, see the [NFR and sizing worksheet](./architecture/05-nfr-and-sizing.md), [AWS deployment candidate](./architecture/06-deployment-views.md), [cost model](./architecture/07-cost-model.md), and [customer questionnaire](./architecture/09-discovery-questionnaire.md). Their assumptions and numbers are provisional, not requirements or quotations.

## Repository structure

- [README.md](./README.md) — short overview and entry point
- [ROADMAP.md](./ROADMAP.md) — repository scope, standards, and publishing approach
- [CONTRIBUTING.md](./CONTRIBUTING.md) — contribution process
- [ROADMAP.md](./ROADMAP.md) — evidence and review principles
- [CHANGELOG.md](./CHANGELOG.md) — unreleased changes
- [03-production-lessons/](./03-production-lessons/) — production investigations and engineering case studies
- [04-reference-implementation/](./04-reference-implementation/) — code that supports the articles
- [benchmarks/](./benchmarks/) — bounded local experiments and their evidence limits
- [prototypes/](./prototypes/) — explicitly scoped mock prototypes
- [diagrams/](./diagrams/) — Mermaid source diagrams
- [prompts/](./prompts/) — reusable research and review prompts
- [templates/](./templates/) — article and engineering templates
- [tests/](./tests/) — protocol, authority, and CRM contract tests
- [archive/](./archive/) — historical design sketches, internal evaluations, and review artifacts

## Modern Engineering Evidence

- [CRM workflow evaluation](docs/evaluations.md) reports deterministic local contract scenarios, not LLM quality.
- [Observability](docs/observability.md) describes local metrics, fixed-cardinality outcomes, and the absence of production tracing.
- [Reliability](docs/reliability.md) links tested human approval, replay protection, recovery, and explicit runtime gaps.
- Use `make setup`, `make test`, `make lint`, `make audit`, or `make eval`. Setup uses the hash-locked development requirements.

## Quick Start

```bash
# Requires GNU Make and uv; creates a local .venv from requirements-dev.lock.
make setup
make test
make lint
make audit
make eval

# Run type checks
python -m mypy 04-reference-implementation/adaptive-response-filter 04-reference-implementation/authority_policy.py tests/test_authority_policy.py

# Run the authority policy evaluator tests
python -m pytest -q tests/test_authority_policy.py

# Run the local approval workflow simulation and focused tests
python prototypes/crm_operational_copilot/approval_workflow.py
python -m pytest -q prototypes/crm_operational_copilot/test_approval_workflow.py

# Run referral outcome tests
python -m pytest -q tests/test_authority_referral.py

# Run the NDJSON stream decoder tests
python -m pytest -q tests/test_ndjson_stream.py tests/test_ndjson_guards.py

# Run the reference demo
python 04-reference-implementation/adaptive-response-filter/demo.py

# Run the local evidence benchmarks
python benchmarks/response-delivery/benchmark.py

# Run the local browser delivery experiment
python benchmarks/response-delivery/browser_benchmark.py
```

## Evidence posture and benchmark layer

This repository is intentionally a reliability-first, architecture-first knowledge base and local reference implementation. It is not a framework, production runtime, or deployed AI platform.

The evidence layer under [benchmarks/README.md](./benchmarks/README.md) contains bounded local measurements and policy tests, not production deployment evidence. The response-delivery browser harness compares full JSON, gzip full JSON, NDJSON, and gzip NDJSON over server-paced loopback. It has three distinct artifacts: a legacy three-mode standalone HeadlessChrome run, a clean four-mode standalone HeadlessChrome run with a passing Long Task positive control and recorded harness provenance, and a four-mode Electron-embedded run whose Long Task control failed and whose historical provenance is incomplete. The clean standalone and Electron four-mode runs use matching payload sizes; their runtime-specific results should not be conflated. Detailed timing and compression-level results are in the [browser matrix evidence](./benchmarks/response-delivery/browser-matrix-evidence.md).

The repository's strongest local evidence is currently:

- the local adaptive response-delivery implementation and tests under [04-reference-implementation/adaptive-response-filter](./04-reference-implementation/adaptive-response-filter)
- the response-delivery benchmark under [benchmarks/response-delivery](./benchmarks/response-delivery)
- the bounded authority policy evaluator and tests under [04-reference-implementation/authority_policy.py](./04-reference-implementation/authority_policy.py) and [tests/test_authority_policy.py](./tests/test_authority_policy.py)
- the incremental NDJSON decoder and guards under [04-reference-implementation/ndjson_stream.py](./04-reference-implementation/ndjson_stream.py) and [tests/test_ndjson_stream.py](./tests/test_ndjson_stream.py)

These artifacts are intentionally narrow and reproducible. They are not presented as production telemetry, production incident data, or deployed-system benchmarks.

The repository's evidence model is:

- implemented and tested locally: real code + tests + CI
- conceptual and architecture-level: reasoning and design intent
- measured locally under controlled conditions: response-delivery implementation overhead and the paced standalone-browser harness
- no context-lifecycle behavior is currently implemented or tested
- future work / not yet evidenced: production deployment, deployed browser client, or fleet-scale data

## Repository Packaging and Dependency Reality

This repository is intentionally not presented as a reusable installed Python package API. The editable-install metadata in [pyproject.toml](pyproject.toml) declares a lightweight project config without claiming a production runtime surface.

This matters for reading the project correctly:

- The actual executed code is the repository's local source tree, especially the modules under [04-reference-implementation/adaptive-response-filter](04-reference-implementation/adaptive-response-filter)
- The repository does not claim to ship a production Python package, a web framework, or a runtime service.
- The project is a documentation and reference-workspace repository first, with a small local implementation slice second.

## How to Read this Repository

This repository is a documentation-led engineering knowledge base. Its primary product is the article narrative, the architecture reasoning, and the evidence trail behind specific engineering decisions.

Read the articles as engineering arguments and research records, not as API documentation for a complete product. Each article describes a production problem, compares possible approaches, and records the trade-offs and evidence behind a decision.

Use the diagrams as architecture-level explanations of the system being discussed. A diagram may describe a production deployment, a proposed design, or a local simulation that is not present in the code.

The reference implementation is an isolated, pedagogical Python slice. It makes selected policies, authenticated envelopes, session recovery, and reassembly contracts executable, but it is not an operational Agentic AI service: it has no model runtime, database, browser client, or serving stack.

Important boundary rule: the repository is not a live AI product, not a deployment environment, and not a monorepo for a production stack. It is a bounded, inspectable reference implementation and a focused research archive.

### Architecture & Presales Evaluation

Any technical or customer-facing evaluation of this repository must follow the evidence-first methodology in [`prompts/architecture-presales-evaluation.md`](./prompts/architecture-presales-evaluation.md).

That document requires clear separation of:

- what is actually present and executable in the repository
- what is only documented
- what is design intent or hypothesis
- what cannot be verified from the reviewed repository

It also prevents unsupported customer claims. Research articles and architecture sketches remain research records; they are not automatically production capabilities.

A useful reading sequence is:

1. Start with the article's problem, hypothesis, evidence, and decision to understand the engineering question.
2. Read its diagrams as the article's conceptual architecture, checking the surrounding text for what is measured, what is illustrative, and what is proposed but not implemented.
3. Open the linked reference modules to inspect only the executable subset; do not infer that an article's production workflow is fully represented by the code.
4. Run the local tests and demo to verify the behavior of that subset. The tests do not reproduce the article's production benchmarks unless the article explicitly says they do.
5. Consult `ROADMAP.md` for the repository scope and the distinction between current dependencies, implemented packages, and future research context.

The repository should be read in three layers:

- Layer 1: articles and engineering analysis
- Layer 2: diagrams and architecture narratives
- Layer 3: local Python reference implementations and their tests

The layers complement each other, but they are not interchangeable. A production article may discuss a gateway, streaming UI, or data plane that is not present in the local code; the repository is intentionally bounded.

### Systemic Context vs. Active Dependencies

The repository has two different kinds of material and they should not be conflated.

Active dependencies in the local execution boundary:

- Python standard library
- pytest, ruff, and mypy for the checked-in dev workflow
- the local source tree under [04-reference-implementation/adaptive-response-filter](04-reference-implementation/adaptive-response-filter)

Systemic context or future-facing ideas that may appear in the article narrative:

- FastAPI or other web-service runtimes
- Pydantic validation layers
- Redis, Postgres, or other persistence queues
- browser client logic and TypeScript transport adapters
- Managed LLM or observability SDKs
- deployment and orchestration infrastructure

These broader possibilities are valid research ideas and architecture vocabulary, but they are not required to run the repository's local tests, demo, or lint checks. The current execution environment is intentionally small.

The current local reference slice is intentionally narrow. It can be exercised by the checked-in tests and demo without requiring external services. Its retry and fallback callbacks model local session behavior; they are not connected to a real transport.

### Article-to-code alignment rule

This repository is intentionally evidence-led. Every article, architecture note, and claim must map to one of three states:

- implemented locally in Python or a checked-in prototype
- explicitly described as a conceptual design or future-state hypothesis
- archived as historical material and therefore not current guidance

The alignment rule is simple:

1. If a claim is implemented, point the article to the exact file or test in the repo.
2. If a claim is only conceptual, mark it as design intent or future work rather than present capability.
3. If a claim is not backed by current local code, do not describe it as an active runtime or production feature.

Examples from this repo:

- [03-production-lessons/01-adaptive-response-delivery.md](./03-production-lessons/01-adaptive-response-delivery.md) is matched by the local Python slice under [04-reference-implementation/adaptive-response-filter](./04-reference-implementation/adaptive-response-filter) and its tests.
- [01-agent-architecture/01-agent-authority-and-intent.md](./01-agent-architecture/01-agent-authority-and-intent.md) is matched by the bounded evaluator in [04-reference-implementation/authority_policy.py](./04-reference-implementation/authority_policy.py), not by a claim of a production identity or policy authority service.
- The CRM prototype under [prototypes/crm_operational_copilot](./prototypes/crm_operational_copilot) is documented as a local mock and is not treated as a live CRM system or deployment path.

Following this rule keeps the articles, architecture notes, and Python implementation in the same evidence boundary instead of letting the narrative drift ahead of the checked-in code.

## Lessons Learned / Trade-offs

- A regeneration check initially compared local CRM scenarios against
  environment metadata whose source snapshot was stale after repository edits.
  I treated that as evidence drift and updated the snapshot plus committed
  artifacts instead of weakening the check.
- Architecture narratives are useful only when readers can distinguish
  proposed components from the bounded code that exists locally.
- A local contract suite can verify a narrow control without proving
  end-to-end agent quality, deployment readiness, or provider behavior.
- Evidence depth is more valuable than coverage breadth here; the repository
  defers topics that do not strengthen its Agentic AI engineering scope.

See [CONTRIBUTING.md](./CONTRIBUTING.md) for review standards and
[ROADMAP.md](./ROADMAP.md) for decision and trade-off guidance, milestones, and
[CHANGELOG.md](./CHANGELOG.md) for unreleased changes.

## Related Projects

- [hard-problems-polya](https://github.com/Hrithikesh-Computer/hard-problems-polya) documents a separate Pólya-based approach to structured algorithm problem solving.
- [median-two-sorted-arrays-polya](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) is a focused study of algorithm contracts, invariants, and reference testing.
- [llm-api-resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience) is a separate public proof of concept for LLM API boundaries; it is not a runtime dependency of this repository.

## License

See [LICENSE](./LICENSE).
