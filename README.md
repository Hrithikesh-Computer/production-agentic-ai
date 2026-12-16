# Agentic AI Reliability Research

[![Security](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/security.yml/badge.svg)](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/security.yml)
[![CI](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/ci.yml)
[![CodeQL](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/security.yml/badge.svg?job=codeql)](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/workflows/security.yml)

A research-oriented handbook and local reference workspace for reliability in agentic AI systems.

## At a glance

- **What it is:** engineering research plus small, tested local reference slices for response delivery, authority evaluation, NDJSON decoding, and CRM approval/audit behavior.
- **Three commands to run locally** (after installing the locked development dependencies):

  ```bash
  python -m pytest -q
  python -m ruff check .
  python 04-reference-implementation/adaptive-response-filter/demo.py
  ```

- **What it deliberately is not:** a production platform, agent runtime, live CRM or identity integration, deployment, or evidence of customer outcomes.

## Architecture

The diagram is a proposed CRM target, not a map of deployed services. The repository's local response-filter, authority, stream-decoder, and CRM validation slices are separate; they do not form an end-to-end agent. See the [proposed solution overview](architecture/00-solution-overview.md), [threat model](architecture/04-threat-model.md), and [ADR catalog](docs/adr/README.md).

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
```

## Evidence snapshot

Evidence levels describe the scope of each slice, not production readiness.
See the [evidence ledger](docs/EVIDENCE.md) and [repository evidence record](EVIDENCE.md)
for details and current local verification.

| Slice | Evidence present | Boundary |
|---|---|---|
| Response delivery | Local envelope/reassembly code, tests, demo, and synthetic browser experiments ([implementation](04-reference-implementation/adaptive-response-filter/), [benchmark evidence](benchmarks/response-delivery/browser-matrix-evidence.md)) | Synthetic and runtime-dependent; no production-network or customer measurements. |
| Authority policy | Deterministic bounded evaluator and local tests ([code](04-reference-implementation/authority_policy.py), [tests](tests/test_authority_policy.py)) | Does not establish authenticated identity or semantic alignment. |
| NDJSON decoding | Incremental decoder and malformed/size/failure-guard tests ([code](04-reference-implementation/ndjson_stream.py), [tests](tests/test_ndjson_stream.py)) | A local parser slice, not a deployed transport or client integration. |
| CRM approval and audit | In-memory workflow plus separate SQLite validation variants, contract tests, and evidence checks ([prototype](prototypes/crm_operational_copilot/), [evidence](EVIDENCE.md)) | No live CRM, identity provider, model runtime, distributed coordination, or production audit guarantee. |
| Context lifecycle | Research hypothesis and explicit deferral ([research note](02-context-and-memory/01-beyond-token-windows.md), [decision](docs/CONTEXT-LIFECYCLE-DECISION.md)) | No local context-lifecycle implementation or benchmark. |

No current investigation demonstrates L3 or higher environment validation. The complete [evidence map](REPO-MAP.md) distinguishes active local work from historical archives.

## Quick start

Requires Python and the locked development dependencies. With GNU Make and `uv`, install them using `make setup`; otherwise install `requirements-dev.lock` in your environment. The commands in the top summary run tests, lint, and the standalone demo without external services.

For focused CRM checks, use `python -m pytest -q prototypes/crm_operational_copilot`; to run the mock workflow, use `python prototypes/crm_operational_copilot/approval_workflow.py`. These exercise local code only.

## Scope and limitations

- The repository is a research handbook with bounded local references, not a production platform, framework, or runtime.
- The CRM architecture is proposed. Real identity, CRM, model-provider, approval, and audit integrations are absent.
- The local CRM slice binds approval identities to tenant-qualified lookups and records execution intent before a CRM mutation. Recovery is on-demand only; no scheduler, operational owner, or RTO is implemented.
- Local tests and SQLite experiments do not establish distributed consistency, availability, tamper-resistant audit, or operational recovery.
- No production deployment, customer outcome, or L3+ environment validation is claimed. Maturity applies only to individual evidence slices.
- Historical design sketches, evaluations, and review records are retained in [`archive/`](archive/) and are not current project guidance.

## Where to go next

- [Reading guide](docs/reading-guide.md) — packaging reality, evidence-first reading, active dependencies, and article-to-code alignment.
- [Roadmap](ROADMAP.md) and [repository map](REPO-MAP.md) — current scope and directory inventory.
- [Architecture and decisions](architecture/README.md) — proposed CRM design and its alternatives.
- [Evidence ledger](docs/EVIDENCE.md) and [evidence record](EVIDENCE.md) — claims, verification, and explicit limits.
- [Engineering principles](docs/engineering-principles.md), [contribution guide](CONTRIBUTING.md), and [security policy](SECURITY.md).
- [Benchmarks](benchmarks/README.md) — bounded local measurements and their limitations.

## Related projects

- [hard-problems-polya](https://github.com/Hrithikesh-Computer/hard-problems-polya) studies structured algorithm problem solving.
- [median-two-sorted-arrays-polya](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) focuses on algorithm contracts and reference testing.
- [llm-api-resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience) is a separate LLM API proof of concept, not a runtime dependency here.

## License

See [LICENSE](LICENSE).
