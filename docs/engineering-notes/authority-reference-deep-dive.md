# Authority before execution: bounded local reference

**Inspected baseline:** [`main` at `dbdea2c61c523f30338c4a75f072d47f14660526`](https://github.com/Hrithikesh-Computer/production-agentic-ai/commit/dbdea2c61c523f30338c4a75f072d47f14660526).

## Problem and boundary

The reference demonstrates a narrow control-flow property: model output can propose or explain an action, but it does not grant authority. Approval is a separate state, and the current grant is checked again at execution.

The implementation is a local synthetic exercise. It is not a deployed agent service, live CRM connector, enterprise identity integration, or production authorization system.

## Actual control flow

`examples/four-pillar-reference/four_pillar_demo.py` composes:
- the `llm_resilience` canonical request/client/adapter interfaces;
- `DeterministicTransport`, which returns a fixed synthetic provider response;
- authority functions imported from `04-reference-implementation/authority_policy.py`;
- a synthetic approval step and execution-time authority recheck;
- local instrumented transport and a bounded evaluation result.

```mermaid
flowchart TD
  A[Request] --> B[Deterministic provider advisory]
  B --> C[Authority evaluation]
  C --> D{Approval state}
  D -->|pending| E[No mutation]
  D -->|approved| F[Recheck current grant]
  F -->|allow| G[Synthetic in-memory mutation]
  F -->|deny / revoked| H[No mutation]
```

This diagram describes the local demo only. It is not the separate proposed CRM copilot topology in `docs/architecture.mmd`.

## Replay evidence

Run from this directory after installing `requirements.txt`:

```bash
python four_pillar_demo.py
python four_pillar_demo.py --approve
python four_pillar_demo.py --approve --revoke
python four_pillar_demo.py --matrix
python -m pytest -q
```

The checked-in `test_demo.py` asserts:
- default run: approval pending, execution not performed, mutation absent;
- approved run: current authority permits the synthetic mutation;
- revocation after approval: execution denied and mutation absent;
- one telemetry span and no prompt content recorded in that span.

The repository README also documents a merged replay workflow result; interpret that result only for the commit recorded by that workflow. A current run URL/commit for this note: `PENDING_VERIFICATION`.

## Failure modes and rejected shortcuts

| Condition | Observed contract | What it does not establish |
|---|---|---|
| Approval remains pending | No mutation | Human workflow usability or identity proof |
| Grant revoked after approval | Execution denied | Revocation propagation across distributed services |
| Provider response | Informational advisory | Model correctness or authority |
| Telemetry emitted | Low-cardinality span in local test | Production observability coverage |
| Synthetic mutation allowed | In-memory demonstration state changes | CRM write safety or transactional consistency |

## Non-goals

- No live model, CRM, identity provider, audit backend, or telemetry collector is contacted.
- No durable distributed approval state or cross-service transaction is implemented by this demo.
- No benchmark, latency, throughput, or production reliability claim is made.
- The separate architecture diagram labels the CRM copilot as proposed, not implemented.

## Proof anchors

- `examples/four-pillar-reference/README.md`
- `examples/four-pillar-reference/four_pillar_demo.py`
- `examples/four-pillar-reference/test_demo.py`
- `tests/test_authority_policy.py`
- `docs/architecture.mmd`
- `docs/protocol-guarantees.md`

## Revisit criteria

Revisit this design only when a real integration supplies authenticated principal provenance, durable approval state, idempotent write semantics, a transactional or compensating execution boundary, and replayable integration tests. Add measured evidence before making deployment or performance claims.


## Portfolio and distribution links

- Portfolio case study: https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/docs/authority-reference-deep-dive-20261225/docs/engineering-notes/authority-reference-deep-dive.md
- Review-only distribution derivatives: [Technical evidence drafts](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/blob/docs/verified-technical-writing-20261225/docs/distribution-drafts/TECHNICAL_EVIDENCE_DERIVATIVES.md). These are outlines, not published posts.


---

## Editorial provenance

This note is part of the Ritikesh Nimje engineering portfolio. It documents inspected repository artifacts; implementation authorship and third-party attribution remain governed by Git history and the repository's `LICENSE`/`NOTICE` files. The writing convention is consistent across projects: shipped behavior, failure boundary, verification, and open evidence.
