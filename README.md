# Agentic AI Reliability Research

> **Portfolio pillar 01 — Agentic systems and orchestration.** Research on authority, approval, recovery, and failure semantics in agentic systems. This repository combines bounded local implementations with synthetic experiments and explicit evidence limits.
>
> **Also contributes to pillar 03 — Reliability, observability and evaluation:** local contract tests, fault-injection scenarios, reproducible evaluations, and explicit evidence boundaries.

[![Security](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/security.yml/badge.svg)](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/security.yml)
[![CI](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/ci.yml)
[![CodeQL](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/security.yml/badge.svg?job=codeql)](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/security.yml)


## What is implemented

- **Authority evaluation:** deterministic principal/action/policy checks and
  session constraints.
- **Response delivery:** bounded envelope/reassembly code and synthetic browser
  measurements.
- **NDJSON streaming:** incremental decoding with size and malformed-input
  guards.
- **CRM approval/audit:** an in-memory workflow and separate SQLite validation
  variants for recovery and fault-injection scenarios.

Most research slices remain independent. A new, explicitly bounded local reference integration composes selected interfaces from the authority evaluator and LLM API Resilience library; it is not a deployed end-to-end agent.

## Start here: runnable demonstrations
The [four-pillar reference](examples/four-pillar-reference/README.md) now includes a deterministic `--matrix` replay for pending, approved, and revoked-after-approval outcomes. See its **How it breaks / non-goals** table before interpreting the result. This remains a synthetic local reference, not a production integration.


Use the [public showcase](docs/SHOWCASE.md) for a guided review of the approval-gated CRM workflow, adaptive response delivery, reproduction commands, and evidence boundaries. For a cross-pillar runnable integration, see the [Four-Pillar Local Reference Integration](examples/four-pillar-reference/README.md). It composes the provider adapter, synthetic authority recheck, approval gate, local tracing, and deterministic evaluation without contacting external services.

## Quick start

Requirements: Python 3.11 or newer and [uv](https://docs.astral.sh/uv/).

Install uv, create the local environment, install the hash-locked development dependencies, activate the environment, then run the checks:

```bash
python -m pip install uv
uv venv
uv pip install --require-hashes -r requirements-dev.lock
```

Activate it before running Python commands:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\\Scripts\\Activate.ps1
```

Then run:

```bash
python -m pytest -q
python -m ruff check .
```

The equivalent Make targets are:

```bash
make setup
make test
make lint
make eval
```

The Make targets use uv. On Windows, the direct Python commands above avoid requiring GNU Make. The CI workflow also installs from `requirements-dev.lock` with hash verification. The repository additionally contains `uv.lock`; the current Make and CI installation paths do not consume that file. See [REPRODUCING.md](REPRODUCING.md) for the canonical environment setup, focused experiment commands, and expected evidence boundaries.

## Reproduction index

| Research slice | Reproduction command | Evidence / limits |
|---|---|---|
| Full repository checks | `python -m pytest -q` | Local test suite; see [CI](.github/workflows/ci.yml) for the hosted validation matrix |
| Authority policy | `python -m pytest -q tests/test_authority_policy.py` | Deterministic local policy tests; no authenticated identity provider |
| NDJSON decoder | `python -m pytest -q tests/test_ndjson_stream.py tests/test_ndjson_guards.py` | Incremental parser and malformed/size-guard tests; no deployed transport |
| Adaptive response demo | `python 04-reference-implementation/adaptive-response-filter/demo.py` | Local reference demonstration; browser measurements are separate synthetic evidence |
| CRM approval/recovery | `make eval` | Deterministic SQLite contract evaluation; no live CRM or distributed database |
| Four-pillar reference | See [integrated reference instructions](examples/four-pillar-reference/README.md) | Fake transport and synthetic authority; no external services |

For setup details, all focused commands, and interpretation guidance, see [REPRODUCING.md](REPRODUCING.md).

## Four-pillar integrated reference

```bash
python -m venv .venv
. .venv/bin/activate  # Windows: .venv\\Scripts\\activate
python -m pip install -r examples/four-pillar-reference/requirements.txt
python examples/four-pillar-reference/demo.py
python examples/four-pillar-reference/demo.py --approve
python examples/four-pillar-reference/demo.py --approve --revoke
python -m pytest -q examples/four-pillar-reference
```

The provider implementation is pinned to a reviewed commit and exercised through a deterministic fake transport. The three scenarios demonstrate dry-run, explicit approval, and revocation before execution. See the [demo evidence and limitations](examples/four-pillar-reference/README.md). This is local reference evidence, not live provider, CRM, identity, or production telemetry validation.

## CRM approval/recovery walkthrough

The most complete local demonstration is the conditional CRM write:

1. A tenant-qualified requester creates a proposal.
2. The policy snapshot and requested field are recorded.
3. A separate reviewer rechecks authority at review time.
4. Execution repeats identity, authority, expiry, policy, and record-version
   checks.
5. The CRM record and execution ledger commit in one SQLite transaction.
6. Audit persistence is reconstructed or left unresolved through explicit
   recovery.
7. Replay and concurrent workers must not create a second CRM mutation.

Start with the [validation contract](prototypes/crm_operational_copilot/VALIDATION-CONTRACT.md),
[approval workflow](prototypes/crm_operational_copilot/approval_workflow.py),
[execution service](prototypes/crm_operational_copilot/execution_service.py),
and [17-scenario evaluation](docs/evaluations.md).

This is deterministic local SQLite evidence. It does not verify a live CRM,
identity provider, distributed database, or production audit service.

## Architecture

The diagram below is a proposed CRM target, not a runtime or data pipeline.
The repository's executable slices remain separate local experiments.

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

See the [solution overview](architecture/00-solution-overview.md),
[threat model](architecture/04-threat-model.md), and
[architecture decision index](architecture/02-decisions/README.md).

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

Full provenance is in the [documentation evidence ledger](docs/EVIDENCE.md)
and [repository evidence record](EVIDENCE.md). The latter distinguishes local
test counts, coverage scopes, and hosted CI results.

## Scope and limitations

- No live model provider, CRM, identity provider, deployment, or customer data.
- Recovery is on-demand; no scheduler, operational owner, RTO, or RPO is
  implemented.
- Local SQLite guarantees do not establish distributed consistency,
  tamper-resistant audit, availability, or power-loss durability.
- Synthetic browser and local tests do not establish production latency or
  customer behavior.

## Reading path

- [Reading guide](docs/reading-guide.md) — repository boundaries and reading order
- [GitHub Actions and scheduled maintenance](docs/GITHUB-ACTIONS.md) — scheduled security scans, evidence refreshes, Dependabot cadence, and verification steps
- [Research roadmap](ROADMAP.md) — open questions and future validation
- [Repository map](REPO-MAP.md) — directory inventory
- [Engineering principles](docs/engineering-principles.md)
- [Contribution guide](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [Benchmarks](benchmarks/README.md)

Historical design sketches and dated review records remain in
[`archive/`](archive/) and are not current project guidance.

## How this repository connects to the wider research portfolio

This repository studies agent authority, approval, recovery, and failure semantics. It complements [LLM API Resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience): this repository focuses on orchestration and action boundaries, while the companion study focuses on provider-facing interfaces, capability policy, transport limits, and offline contract tests. Neither repository claims a deployed integrated system.

The research practices in [Research Prerequisites](https://github.com/Hrithikesh-Computer/research-prerequisites) provide a cross-cutting foundation for experimental design, reproducibility, and claim discipline. The [GitHub Research Visibility](https://github.com/Hrithikesh-Computer/github-research-visibility) project curates public, source-linked evidence; it does not replace this repository's canonical technical documentation.

For the maintained cross-repository catalog and relationship contract, see the [ecosystem integration guide](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/ECOSYSTEM_INTEGRATION.md).

## Research publication standard

Research claims, study protocols, literature reviews, and empirical reports follow the [Research Publication Standard](RESEARCH_STANDARD.md). The active [research program](research/README.md) starts with [Study 001: Authority freshness and aggregate constraints](research/study-001-authority-freshness/README.md). Study 001 is a proposal and protocol scaffold; it does not report comparative findings. Use the [research paper template](templates/research-paper-template.md) for new manuscripts.

## Citation

If you use this repository as a research or software artifact, cite it using
[`CITATION.cff`](CITATION.cff) or [`CITATION.bib`](CITATION.bib).
GitHub can use the CFF metadata to display a formatted citation. Cite a
specific release or commit when one is available; do not treat an untagged
working branch as a versioned research release.


## Interactive authority simulator

The **Agentic AI Authority Simulator** at [`examples/constitutional-authority-simulator/app.py`](examples/constitutional-authority-simulator/app.py) demonstrates synthetic delegation, evidence review, independent approval, execution-time authority rechecks, and audit/filter outcomes.

Run locally from the repository root:

```bash
python -m pip install -r examples/constitutional-authority-simulator/requirements-dashboard.txt
streamlit run examples/constitutional-authority-simulator/app.py
```

The rule engine uses fixture identities and in-memory records; its decision is deterministic and does not depend on an LLM. The optional Groq explanation is read-only and cannot approve, reject, or alter a decision. It requires both `GROQ_API_KEY` and `APP_ACCESS_PASSWORD` in Streamlit Community Cloud → App settings → Secrets. `GROQ_MODEL` is optional and defaults to `openai/gpt-oss-120b`. The simulator remains usable without these secrets; only the paid/live explanation is locked. Never commit credentials.

This is not an authenticated authorization service, immutable audit store, or production agent runtime. Run the core tests separately with `python -m pytest -q tests/test_institutional_authority.py`.

## Deploy the authority simulator

**Hosted app:** [Agentic AI Authority Simulator](https://agentic-ai-simulator.streamlit.app/)

> **Availability and deployment status:** The app may take time to start after inactivity. The connected browser still showed the retired “Agentic AI Control Centre” tab title on 2026-12-25, while the source title is “Agentic AI Authority Simulator”. Verify the repository, `main` branch, and main-file path below, then reboot/redeploy from Streamlit Community Cloud and inspect the rendered page before claiming parity. This repository change does not redeploy the hosted app.

The hosted simulator should use this exact Streamlit Community Cloud configuration:

- **Repository:** `Hrithikesh-Computer/production-agentic-ai`
- **Branch:** `main`
- **Main file:** `examples/constitutional-authority-simulator/app.py`
- **Dependency file:** root `requirements.txt`

If the hosted page still shows the retired **Agentic AI Control Centre** title, open the app in Streamlit Community Cloud, verify the repository, branch and main-file path above, then trigger a reboot/redeploy from the app management page. The updated source title is **Agentic AI Authority Simulator**. After deployment, verify that the title and the three-step authority/evidence/execution walkthrough are visible in an incognito browser.

The deterministic simulator uses synthetic data and requires no secrets. The optional Groq explanation is locked unless both `GROQ_API_KEY` and `APP_ACCESS_PASSWORD` are set under Streamlit Cloud → App settings → Secrets. Optionally set `GROQ_MODEL = "openai/gpt-oss-120b"`. The password is a shared feature-access gate, not named-user authentication. Deploying this interface does not deploy the repository's CRM or agent runtime.

Never commit API keys or passwords. For public sharing, keep only the deterministic synthetic simulator publicly accessible; do not put customer, employee, or operational data into the app.

## Portfolio presentation

Public-facing portfolio copy follows the [canonical brand system](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/blob/main/docs/BRAND_SYSTEM.md). Repository-specific technical terminology, evidence boundaries, and operating instructions remain authoritative here.


## Verified technical note

See [authority-reference-deep-dive.md](docs/engineering-notes/authority-reference-deep-dive.md) for the inspected architecture, replay/test anchors, failure boundaries, and open measurements.