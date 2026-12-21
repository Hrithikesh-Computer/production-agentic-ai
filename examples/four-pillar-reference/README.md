# Four-Pillar Production AI Systems Reference

A small, runnable integration exercise connecting existing portfolio work across:

1. **Agentic systems and orchestration** — a fixed application action, approval gate, time-bounded authority, and execution-time recheck.
2. **LLM infrastructure and provider abstraction** — the real `llm-api-resilience` canonical request/client/adapter contract, pinned to a reviewed commit.
3. **Reliability, observability and evaluation** — a deterministic fake transport, low-cardinality span instrumentation, revocation tests, and reproducible scenario checks.
4. **Research intelligence and engineering automation** — a source-pinned dependency, documented provenance, and explicit evidence/limitation records.

This is a local reference integration, not a production service.

## Run it

From this directory:

```bash
python -m venv .venv
# Activate the virtual environment, then:
python -m pip install -r requirements.txt
python demo.py
python demo.py --approve
python demo.py --approve --revoke
python -m pytest -q
```

The first install needs Git access to retrieve the pinned provider-abstraction repository. After installation, all demo scenarios run offline.

## Scenarios

| Command | Expected behavior |
|---|---|
| `python demo.py` | Model advisory is generated; approval remains pending; no mutation occurs. |
| `python demo.py --approve` | Synthetic approval is supplied; current authority is rechecked; an in-memory synthetic mutation occurs. |
| `python demo.py --approve --revoke` | Authority is revoked after approval; execution is denied; no mutation occurs. |

The action and target record are application-defined. Model output is advisory only: it cannot select the operation, grant authority, or bypass approval.

## Architecture

```mermaid
flowchart LR
  U[Request] --> O[Application orchestration]
  O --> P[CanonicalRequest]
  P --> A[LLM API Resilience adapter]
  A --> T[Deterministic fake transport]
  T --> A
  A --> O
  O --> H[Human approval flag]
  H -->|approved| R[Execution-time authority recheck]
  H -->|pending| N[No mutation]
  R -->|allow| M[In-memory synthetic mutation]
  R -->|deny| N
  A -.-> S[Low-cardinality span]
  O -.-> E[Deterministic evaluation]
```

## Evidence and boundaries

| Claim | Evidence | Boundary |
|---|---|---|
| Canonical provider adapter is called | Pinned `llm-api-resilience` package and fake transport contract | No live model/provider call |
| Transport instrumentation is exercised | `InstrumentedTransport` with recording tracer | No OTLP exporter, collector, or production telemetry |
| Approval gates the synthetic action | CLI approval flag and tests | No real identity, reviewer account, or approval service |
| Authority is checked again before execution | Existing `authority_policy` implementation and revocation scenario | In-process synthetic policy state |
| Mutation is withheld on denial | Deterministic tests | In-memory record only; no CRM integration |
| Evaluation is reproducible | `pytest` scenarios and deterministic transport | Not a model-quality benchmark or production SLO |

No prompts, completions, credentials, or request payloads are attached to spans. The sample response is fixed and synthetic. The demo does not call a live provider, CRM, identity provider, database, or telemetry collector.

## Dependency provenance

The provider abstraction dependency is pinned in `requirements.txt` to commit:

`4ab7162a5342ceb78af2ae8494ade0810c0e5599`

The authority evaluator is imported from this repository's `04-reference-implementation/authority_policy.py`; it is not copied into the demo.

## Relationship to the portfolio

- [Agentic AI reliability research](https://github.com/Hrithikesh-Computer/production-agentic-ai)
- [LLM API Resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience)
- [Research Visibility](https://github.com/Hrithikesh-Computer/github-research-visibility)
- [Four-pillar portfolio index](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/blob/main/docs/FOUR_PILLAR_PORTFOLIO.md)

This integration demonstrates that selected interfaces can be composed in one local reference. It does not mean the source repositories have become a shared deployed runtime.
