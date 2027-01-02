# Agentic AI Reliability Research

> **Portfolio pillar 01 — Agentic systems and orchestration.** Research on authority, approval, recovery, and failure semantics in agentic systems. This repository combines bounded local implementations with synthetic experiments and explicit evidence limits.
>
> **Also contributes to pillar 03 — Reliability, observability and evaluation:** local contract tests, fault-injection scenarios, reproducible evaluations, and explicit evidence boundaries.

[![Security](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/security.yml/badge.svg)](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/security.yml)
[![CI](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/ci.yml)
[![CodeQL](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/security.yml/badge.svg?job=codeql)](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/security.yml)

## What is implemented

- **Authority evaluation:** deterministic principal/action/policy checks and session constraints.
- **Response delivery:** bounded envelope/reassembly code and synthetic browser measurements.
- **NDJSON streaming:** incremental decoding with size and malformed-input guards.
- **CRM approval/audit:** an in-memory workflow and separate SQLite validation variants for recovery and fault-injection scenarios.

Most research slices remain independent. A new, explicitly bounded local reference integration composes selected interfaces from the authority evaluator and LLM API Resilience library; it is not a deployed end-to-end agent.

## Start here: reviewer route

- **[External engineering review guide](docs/EXTERNAL-REVIEW-GUIDE.md)** — focused 30–60 minute route, review questions, reproduction commands, and evidence boundaries.
- [Public showcase](docs/SHOWCASE.md) — guided demonstrations of approval-gated CRM behavior, adaptive response delivery, and evidence limits.
- [Four-pillar local reference](examples/four-pillar-reference/README.md) — deterministic local composition of provider adapter, synthetic authority recheck, approval gate, tracing, and evaluation.

The four-pillar reference includes a deterministic `--matrix` replay for pending, approved, and revoked-after-approval outcomes. It is a synthetic local reference, not a production integration.

## Quick start

Requirements: Python 3.11 or newer and [uv](https://docs.astral.sh/uv/).

```bash
python -m pip install uv
uv venv
uv pip install --require-hashes -r requirements-dev.lock
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\\Scripts\\Activate.ps1
```

Run the core checks:

```bash
python -m pytest -q
python -m ruff check .
```

Equivalent Make targets are `make setup`, `make test`, `make lint`, and `make eval`. On Windows, the direct Python commands avoid requiring GNU Make. See [REPRODUCING.md](REPRODUCING.md) for the canonical environment setup and focused experiment commands.

## Reproduction index

| Research slice | Reproduction command | Evidence / limits |
|---|---|---|
| Full repository checks | `python -m pytest -q` | Local test suite; hosted matrix is defined in [CI](.github/workflows/ci.yml) |
| Authority policy | `python -m pytest -q tests/test_authority_policy.py` | Deterministic local policy tests; no authenticated identity provider |
| NDJSON decoder | `python -m pytest -q tests/test_ndjson_stream.py tests/test_ndjson_guards.py` | Incremental parser and malformed/size-guard tests; no deployed transport |
| Adaptive response demo | `python 04-reference-implementation/adaptive-response-filter/demo.py` | Local reference demonstration; browser measurements are separate synthetic evidence |
| CRM approval/recovery | `make eval` | Deterministic SQLite contract evaluation; no live CRM or distributed database |
| Four-pillar reference | See [integrated reference instructions](examples/four-pillar-reference/README.md) | Fake transport and synthetic authority; no external services |

## CRM approval/recovery

The most complete persisted-state demonstration is the conditional CRM write:

1. A tenant-qualified requester creates a proposal.
2. The policy snapshot and requested field are recorded.
3. A separate reviewer rechecks authority at review time.
4. Execution repeats identity, authority, expiry, policy, and record-version checks.
5. The CRM record and execution ledger commit in one SQLite transaction.
6. Audit persistence is reconstructed or left unresolved through explicit recovery.
7. Replay and concurrent workers must not create a second CRM mutation.

Start with the [validation contract](prototypes/crm_operational_copilot/VALIDATION-CONTRACT.md), [execution service](prototypes/crm_operational_copilot/execution_service.py), and [17-scenario evaluation](docs/evaluations.md). This is deterministic local SQLite evidence, not validation against a live CRM, identity provider, distributed database, or production audit service.

## Architecture

The diagram below is a proposed CRM target, not a runtime or data pipeline. The repository's executable slices remain separate local experiments.

```mermaid
flowchart LR
    employee["Employee request"] --> proposal["Structured action proposal"]
    proposal --> reviewer["Authorized human reviewer"]
    reviewer --> approval["Approval decision"]
    approval --> recheck["Authority and current-state recheck"]
    recheck --> write["Conditional CRM write"]
    recheck --> audit["Correlated audit event"]
    write --> crm["Third-party CRM — not integrated"]
    audit --> auditstore["Audit store — not integrated"]
```

See the [solution overview](architecture/00-solution-overview.md), [threat model](architecture/04-threat-model.md), and [architecture decision index](architecture/02-decisions/README.md).

## Evidence levels

Evidence levels apply to individual slices, not the repository as a whole:

| Level | Meaning |
|---|---|
| L0 — Conceptual | Analysis or proposed architecture |
| L1 — Executable | A bounded local implementation exists |
| L2 — Reproducible | Local tests or synthetic benchmarks reproduce behavior |
| L3 — Environment validated | Representative non-production systems were exercised |
| L4 — Operational | Deployed with telemetry and operational ownership |
| L5 — Production validated | Actual production or customer evidence |

No current slice demonstrates L3 or higher.

| Slice | Evidence | Boundary |
|---|---|---|
| CRM approval/audit | [Contract](prototypes/crm_operational_copilot/VALIDATION-CONTRACT.md), [SQLite variants](prototypes/crm_operational_copilot/variants/), [tests](tests/test_crm_decision_contracts.py) | Local identities and stores; no distributed or live integration |
| Authority | [Evaluator](04-reference-implementation/authority_policy.py), [tests](tests/test_authority_policy.py) | No semantic alignment or authenticated identity provider |
| Response delivery | [Implementation](04-reference-implementation/adaptive-response-filter/), [synthetic browser evidence](benchmarks/response-delivery/browser-matrix-evidence.md) | Runtime-dependent synthetic measurement |
| NDJSON | [Decoder](04-reference-implementation/ndjson_stream.py), [tests](tests/test_ndjson_stream.py) | Parser slice; no deployed transport |
| Context lifecycle | [Research note](02-context-and-memory/01-beyond-token-windows.md), [deferral decision](docs/CONTEXT-LIFECYCLE-DECISION.md) | L0 only; no implementation or representative benchmark |

Full provenance is in the [documentation evidence ledger](docs/EVIDENCE.md) and [repository evidence record](EVIDENCE.md).

## Scope and limitations

- No live model provider, CRM, identity provider, deployment, or customer data.
- Recovery is on-demand; no scheduler, operational owner, RTO, or RPO is implemented.
- Local SQLite guarantees do not establish distributed consistency, tamper-resistant audit, availability, or power-loss durability.
- Synthetic browser and local tests do not establish production latency or customer behavior.

## Further reading

- [Reading guide](docs/reading-guide.md)
- [GitHub Actions and scheduled maintenance](docs/GITHUB-ACTIONS.md)
- [Evidence ledger](docs/EVIDENCE.md)
- [Issue #68 — broader comparative execution-control evaluation](https://github.com/Hrithikesh-Computer/production-agentic-ai/issues/68)

## Reading path

Start with the [external engineering review guide](docs/EXTERNAL-REVIEW-GUIDE.md), then use the [public showcase](docs/SHOWCASE.md), [repository reading guide](docs/reading-guide.md), and [evidence ledger](docs/EVIDENCE.md). The reading path is intentionally scoped to bounded local implementations and their evidence limits.
