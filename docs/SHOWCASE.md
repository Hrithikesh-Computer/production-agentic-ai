# Interactive showcase: reliability reference slices

This page is the public entry point for evaluating the repository's executable work. Each walkthrough is local, deterministic, and independently scoped. They are reference slices—not a deployed agent platform.

## Start here

| Walkthrough | What it demonstrates | Run it |
|---|---|---|
| [Approval-gated CRM update](#1-approval-gated-crm-update) | Separate requester/reviewer authority, conditional writes, audit and recovery | `python prototypes/crm_operational_copilot/approval_workflow.py` |
| [Adaptive response delivery](#2-adaptive-response-delivery) | Size-based full/chunked response selection and authenticated chunk metadata | `python 04-reference-implementation/adaptive-response-filter/demo.py` |
| [Strict local evaluation](#3-reproduce-the-evidence) | Reproducible CRM contract scenarios and repository test suite | `make eval` and `make test` |

## Interactive browser simulator

Open the [CRM approval workflow simulator](demos/crm-approval-simulator.html) and choose one of five deterministic scenarios: successful execution, reviewer rejection, revoked requester authority, stale record, or audit-store outage and recovery. Each scenario loads a synthetic starting state; the visitor can then step through the remaining controls and inspect the audit trail. It runs entirely in the browser and does not call a model or external service. The simulator is an explanatory UI, while the Python and SQLite reference implementations and tests remain the source of executable contract evidence.

## Guided walkthrough: evaluate one scenario end to end

Use this sequence when reviewing the repository for the first time:

1. Open the [browser simulator](../demos/crm-approval-simulator.html) and select **successful execution**.
2. Inspect the initial synthetic record and proposed change. Note the requester and reviewer are distinct actors.
3. Step through the authority checks and approval decision. Observe that approval is not the same as execution.
4. Inspect the version-checked write and resulting audit entries.
5. Repeat with **revoked requester authority**, **stale record**, and **audit-store outage and recovery**. Compare the terminal state and audit trail rather than assuming every scenario succeeds.
6. Reproduce the persisted-state contract with `make eval`, then run `make test`.

| Evidence surface | What it establishes | What it does not establish |
|---|---|---|
| Browser simulator | Understandable deterministic scenario progression with synthetic data | Python implementation behavior or external integration |
| SQLite evaluation | The 17 checked local contract scenarios pass in the recorded evaluation | Production database behavior, distributed concurrency, or identity-provider correctness |
| Focused Python tests | The tested functions satisfy their asserted cases | Unmeasured failure modes or model quality |

**Suggested reviewer question:** can an execution still proceed if approval is stale, authority has been revoked, or the record changed after review? Follow the version and authority checks in the implementation rather than relying on the diagram alone.

## 1. Approval-gated CRM update

<details>
<summary>View the workflow</summary>

```mermaid
sequenceDiagram
    participant R as Requester
    participant W as Approval workflow
    participant H as Human reviewer
    participant A as Authority checks
    participant C as Local CRM store
    participant L as Audit log

    R->>W: Submit proposed update
    W->>A: Check requester authority
    W->>C: Read current record/version
    W->>L: Record proposal
    W->>H: Request independent review
    H->>A: Recheck reviewer authority
    H->>W: Approve or reject
    R->>W: Execute approved proposal
    W->>A: Recheck authority and expiry
    W->>C: Conditional version-checked write
    W->>L: Record execution outcome
```

</details>

**Run the demonstration**

```bash
python prototypes/crm_operational_copilot/approval_workflow.py
```

The script uses synthetic customer records and in-memory state. It prints a proposal ID, final status, updated mock account, and the local JSONL audit path. The default audit file is written to the system temporary directory; use `--log-path` to choose another location.

**Inspect the stronger persisted-state validation**

```bash
make eval
```

This runs the SQLite-backed validation contract. The checked-in evaluation currently records **17/17 deterministic scenarios passed** across approval, scope, expiry, stale state, policy drift, concurrency, recovery, replay, rejection, and execution.

Start with:
- [Validation contract](../prototypes/crm_operational_copilot/VALIDATION-CONTRACT.md)
- [SQLite execution service](../prototypes/crm_operational_copilot/execution_service.py)
- [Evaluation result and limits](./evaluations.md)
- [Variant findings](../prototypes/crm_operational_copilot/variants/VARIANTS-FINDINGS.md)

**Evidence boundary:** the in-memory walkthrough and SQLite validation baseline are separate local examples. Neither connects to a live CRM, enterprise identity provider, distributed database, model, or production audit service. The 17 scenarios are contract tests, not an LLM-quality or production reliability score.

## 2. Adaptive response delivery

<details>
<summary>View the local delivery path</summary>

```mermaid
flowchart LR
    A[Already-built response] --> B[Serialize]
    B --> C{Above size threshold?}
    C -->|No| D[Full response]
    C -->|Yes| E[Chunk and envelope]
    E --> F[Validate metadata and authentication]
    F --> G[Bounded reassembly]
    G --> H[Complete reconstructed response]
```

</details>

**Run the demonstration**

```bash
python 04-reference-implementation/adaptive-response-filter/demo.py
```

The script compares a small and a large synthetic payload and prints the selected delivery mode, chunk count, checksum examples, and final-chunk marker.

**Inspect the implementation and evidence**
- [Reference implementation overview](../04-reference-implementation/README.md)
- [Protocol source](../04-reference-implementation/adaptive-response-filter/)
- [Implementation evidence and limitations](../04-reference-implementation/adaptive-response-filter/EVIDENCE.md)
- [Synthetic browser benchmark evidence](../benchmarks/response-delivery/browser-matrix-evidence.md)

**Evidence boundary:** the local demo starts with a response that has already been built. It is not connected to an agent, HTTP transport, browser client, or progressive UI. The browser measurements are a separate synthetic experiment and do not exercise this envelope protocol. HMAC authenticates envelopes with a caller-supplied shared key; it is not transport or user authentication.

## 3. Reproduce the evidence

From the repository root:

```bash
make setup
make test
make lint
make eval
```

- `make test` runs the repository test suite.
- `make lint` runs the configured static checks.
- `make eval` regenerates and checks the deterministic CRM contract evidence.

For the full inventory of what is implemented and what remains conceptual, read the [root README](../README.md), [evidence ledger](./EVIDENCE.md), and [reading guide](./reading-guide.md).

## Suggested review order

1. Run one demonstration to understand the behavior.
2. Read its implementation contract and architecture decisions.
3. Inspect the focused tests and reproducible evaluation.
4. Read the evidence boundary before drawing conclusions.

The repository's strongest claim is not that it is a production agent. It is that selected reliability behaviors are made inspectable, testable, and explicit about their limits.
