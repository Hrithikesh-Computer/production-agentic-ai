# CRM write validation contract

This document is a local deterministic validation contract for the CRM approval workflow. It is intentionally scoped to the repository's existing evidence model and is not production evidence.

## Objective

Validate the claim under test:

> A consequential CRM write executes at most once, only under currently valid identity, authority, policy, and record version. A committed mutation has a CRM ledger row; completion requires correlated audit evidence, and a missing post-write audit remains unresolved until explicit recovery. Execution-denial audit failures are surfaced but are not reconstructed by recovery. Validated locally with deterministic fakes only; this is not production evidence.

The test objective is to make the core write path observable, replay-safe, and fail-closed under local deterministic conditions without claiming customer or production behavior.

## Boundary

### Evidence alignment rule for this contract

This contract is a local, deterministic proof for the checked-in SQLite prototype only. It is not a production certification, not a deployment design, and not a claim that the wider CRM platform exists in this repository.

The valid mapping is:

- implemented locally: the SQLite approvals/CRM/audit stores, `identity_provider.py`, the execution service, and the deterministic harness in this prototype folder
- conceptual only: the larger enterprise CRM/IdP integration, operational ownership, live model actions, and deployment architecture described in the surrounding architecture notes
- not current guidance: archive-era review artifacts or earlier stale claims that contradict the present local evidence boundary

This contract sharpens the local proof pattern without broadening the repository's evidence model.

### Implemented locally

- Python standard library only, specifically `sqlite3`
- Three separate SQLite files with separate connections: approvals, CRM, and audit
- `authority_policy.py` as the local evaluator for grant, time bounds, revocation, policy priority, aggregation, and referral semantics
- A local identity provider as the source of current authority; caller and proposal are never treated as authority
- Deterministic identities, scopes, policy snapshots, and mock CRM data
- An explicit `recover()` routine invoked by tests and the harness
- Local multiprocess concurrency against SQLite with separate connections

### Out of scope

- Real enterprise identity provider integration, CRM vendor APIs, customer data, or customer permission models
- Model-driven action generation
- Production audit retention, tamper resistance, legal hold, deployment, telemetry, or operational ownership
- Distributed coordination, multi-host consensus, queues, cross-node orchestration, or cloud deployment
- `use_ticket()`, `evaluate_in_session()`, `prior_actions`, and ticket `ttl`; this CRM workflow uses neither ticket nor session evaluation. These inputs are outside the workflow and its policy hash.

## Repository evidence definitions to preserve

The repository defines the evidence levels as follows in [README.md](../../README.md):

> "L0 — Conceptual | Analysis, hypothesis, or proposed architecture; no executable behavior for the claim"
>
> "L1 — Executable | A local reference implementation exists"
>
> "L2 — Reproducible | Local tests or benchmarks reproduce the bounded behavior under stated conditions"
>
> "L3 — Environment validated | Tested against representative external systems in a bounded non-production environment"
>
> "L4 — Operational | Deployed with telemetry, failure handling, and named operational ownership"
>
> "L5 — Production validated | Evidence from an actual production or customer setting, with scope and conditions recorded"

The repository classifies the CRM approval workflow at L2 for bounded local
tests, not as production evidence ([README evidence levels](../../README.md#evidence-levels)). It contains two distinct local implementations: the [in-memory simulation](approval_workflow.py), whose identity and state are caller-supplied/in-memory, and the [SQLite validation baseline](execution_service.py), whose separate approval, CRM-ledger, and audit stores exercise persisted transitions and explicit recovery. The SQLite behavior does not establish a live CRM, enterprise identity integration, cross-host transactions, or production audit guarantees. See the current [prototype evidence record](EVIDENCE.md) for the scoped claims and limits.

This contract specifies the deterministic SQLite validation baseline; it is not
production evidence and does not change the repository's stated evidence level.

## Invariants under test

1. No valid approval means no mutation.
2. Revoked requester or reviewer authority at execution means no mutation.
3. Missing or wrong requester or reviewer scope means no mutation.
4. Expired approval means no mutation.
5. A stale CRM record version means no mutation.
6. The approval-time policy snapshot is compared with current policy rules, the requester and reviewer grants, and aggregation constraints; changed or denying policy means no mutation.
7. A successful execution consumes its approval and is bound to one `execution_id`.
8. A successful CRM mutation has a matching audit row, or remains unresolved until `recover()` reconciles it.
9. Audit failure never reports full success.
10. Replaying an `execution_id` or approval never causes a second CRM mutation.

## State machine

The approval states are exactly:

- `PENDING`
- `APPROVED`
- `EXECUTING`
- `COMPLETED`
- `AUDIT_PENDING`
- `REJECTED`
- `INVALIDATED`

The only invalidation reasons are `expired`, `stale`, `revoked`, `policy_changed`, and `scope`. There is no `crash_no_write` reason.

State semantics:

- `PENDING`: awaiting human review; cannot execute.
- `APPROVED`: reviewed and eligible for execution subject to current checks.
- `EXECUTING`: claimed; outcome unresolved until the CRM ledger is checked.
- `COMPLETED`: CRM mutation and audit are both committed.
- `AUDIT_PENDING`: a review or CRM execution audit is unresolved; never executable.
  A null `execution_id` with `reviewed_at` set identifies a review awaiting its
  audit event. A non-null `execution_id` identifies an execution whose CRM write
  committed but whose audit or final state is unresolved.
- `REJECTED`: reviewer rejected; terminal for this approval.
- `INVALIDATED`: execution checks failed; terminal for this approval, with one of the listed reasons. A fresh approval is required for another attempt.

## Atomic claim and recovery

The claim is one conditional `UPDATE` on the approvals row:

```sql
UPDATE approvals
SET state = 'EXECUTING', execution_id = ?
WHERE approval_id = ?
  AND state = 'APPROVED'
  AND expires_at > ?;
```

The claim succeeds only when `rowcount == 1`. SQLite provides the single-winner behavior; no Python locks, reservation table, or explicit row lock is used. Assertions concern persisted outcomes and row counts, never which worker wins.

`recover()` is explicitly invoked by tests and the harness; there is no scheduler or background process.

- `EXECUTING` with a matching CRM ledger row: rebuild a missing audit row from CRM facts and set `COMPLETED`; if rebuilding fails, set `AUDIT_PENDING`.
- `EXECUTING` with no CRM ledger row: no CRM mutation occurred; return the approval to `APPROVED`. Any retry reruns every execution-time check and uses a new `execution_id`.
- CRM write failure after claim: the approval stays `EXECUTING` until `recover()`; because there is no CRM ledger row, `recover()` returns it to `APPROVED`.
- `AUDIT_PENDING` with no `execution_id`: rebuild a missing review event from the persisted reviewer decision and timestamp, then set `APPROVED` or `REJECTED`. If the event already exists, mark it reconciled and finalize the state without duplicating it.
- `AUDIT_PENDING` with an `execution_id`: rebuild audit from the CRM ledger and set `COMPLETED`; if recovery cannot complete, retain unresolved state and claim no success.
- Approvals-store failure after a successful CRM write: the persisted approval may remain `EXECUTING`; report unresolved, then recover from the CRM ledger when the approvals store is available.

## Failure table

“Same approval retriable?” refers only to retrying the same approval row; “No; a new approval is required” means the requested action needs fresh review.

| Failure cause | Approval state / reason | Same approval retriable? | CRM store | Audit store |
|---|---|---|---|---|
| Approval is `PENDING`, not approved | `PENDING`, no state change | No; approval must first be approved | No mutation | No success event |
| Review audit write fails | `AUDIT_PENDING` with no `execution_id`; `recover()` writes the persisted review event before finalizing | Yes, after recovery | No mutation | Review event is rebuilt or remains unresolved |
| Missing approval row | No state change; no row to invalidate | No | No mutation | No success event |
| Wrong scope at execution | `INVALIDATED` / `scope` | No; a new approval is required | No mutation | Denial event if audit write succeeds |
| Requester or reviewer revoked | `INVALIDATED` / `revoked` | No; a new approval is required | No mutation | Denial event if audit write succeeds |
| Expired approval | `INVALIDATED` / `expired` | No; a new approval is required | No mutation | Denial event if audit write succeeds |
| Stale record version | `INVALIDATED` / `stale` | No; a new approval is required | No mutation | Denial event if audit write succeeds |
| Policy changed since approval | `INVALIDATED` / `policy_changed` | No; a new approval is required | No mutation | Denial event if audit write succeeds |
| Crash between claim and CRM write | `EXECUTING`, then `APPROVED` after `recover()` if no CRM ledger row | Yes, after recovery and all checks rerun, using new `execution_id` | No mutation; no ledger row for that execution | No success event |
| CRM write failure after claim | Stays `EXECUTING` until `recover()`, then `APPROVED` when no CRM ledger row exists | Yes, after recovery and all checks rerun, using new `execution_id` | No committed mutation or ledger row | No success event |
| Approvals-store failure after CRM write | Remains `EXECUTING` until recoverable | Yes, via `recover()`; result unresolved until then | Mutation and ledger committed with `execution_id` and `approval_id` | Success audit may be absent |
| Audit-store failure after CRM write | `AUDIT_PENDING` with an `execution_id` until recovery | Yes, via `recover()`; not caller-reported success before resolution | Mutation and ledger committed | Missing or incomplete audit row |
| Duplicate `execution_id` replay | Existing state; no second mutation | No new execution | Exactly one mutation and ledger row | Existing audit state; no duplicate success event. If the existing state is `EXECUTING` or `AUDIT_PENDING`, caller receives `unresolved`, never success. |
| New `execution_id` against a `COMPLETED` approval | `COMPLETED` unchanged; new execution rejected | No; a new approval is required | No additional mutation or ledger row | Existing success audit only |
| Concurrent workers on one approval | One claim winner; other claims fail | No additional execution | At most one mutation | One success audit or unresolved audit state |
| Reviewer denial | `REJECTED` after its decision event is written; `AUDIT_PENDING` if the event write fails | No; a new approval is required after resolution | No mutation | Event is written or reconstructed by `recover()` |
| Execution-denial audit write failure during invalidation | `INVALIDATED`; the denial result is preserved | No; a new approval is required | No mutation | Event is absent; `audit_error` is returned, and `recover()` does not reconstruct this event |

## Store schemas

### Approvals store

- `approval_id` TEXT PRIMARY KEY
- `proposal_id` TEXT NOT NULL
- `requester_id` TEXT NOT NULL
- `reviewer_id` TEXT NOT NULL
- `requester_tenant` TEXT NULL
- `reviewer_tenant` TEXT NULL
- `customer_id` TEXT NOT NULL
- `field_name` TEXT NOT NULL
- `proposed_value` TEXT NOT NULL
- `previous_value` TEXT NOT NULL
- `record_version` INTEGER NOT NULL
- `policy_hash` TEXT NOT NULL
- `created_at` INTEGER NOT NULL
- `expires_at` INTEGER NOT NULL
- `approved_at` INTEGER NULL
- `state` TEXT NOT NULL CHECK(state IN ('PENDING','APPROVED','EXECUTING','COMPLETED','AUDIT_PENDING','REJECTED','INVALIDATED'))
- `reason` TEXT NULL CHECK(reason IN ('expired','stale','revoked','policy_changed','scope'))
- `execution_id` TEXT NULL UNIQUE
- `approval_version` INTEGER NOT NULL DEFAULT 1
- `reviewed_at` INTEGER NULL

### CRM store

- CRM record fields include `customer_id`, `record_version`, `field_name`, `field_value`, and `updated_at`.
- The CRM ledger has `execution_id` TEXT UNIQUE and `approval_id` TEXT.
- The record mutation and ledger row commit in the same CRM-store transaction; the ledger is the source of truth for whether a write happened.

### Audit store

- Audit events include `audit_id`, `approval_id`, `execution_id`, `event_type`, `event_ts`, `crm_customer_id`, `crm_record_version`, `state_before`, `state_after`, `reason`, and `reconciled`.
- Audit is a recoverable record, not the authority for whether the CRM mutation occurred.

## Policy hash and live authorization inputs

Provider identity, status, and scope are checked live at the identity and scope steps and are NOT part of the policy hash. The injected clock `at` is an evaluation input, not part of the policy snapshot.

The canonical policy-hash input contains exactly:

- `PolicyRule`: `action`, `effect`, `priority`
- The `Grant` records for the requester and reviewer on the requested action: `principal`, `action`, `not_before`, `expires_at`, `revoked_at`. Do not hash grants for unrelated principals or actions.
- `AggregationConstraint`: `actions`, `reason`

There is no referral field in `authority_policy.py`; referral is represented by a `PolicyRule.effect` value of `refer`. Referral behavior is therefore covered by hashing the rule effects. The hash covers only these policy rules, the two relevant grants, and aggregation constraints.

For this workflow, `use_ticket()`, `evaluate_in_session()`, `prior_actions`, and ticket `ttl` are out of scope. The workflow does not issue or consume authority tickets and does not evaluate accumulated session actions; none of those inputs are included in the hash.

## Execution-time check order

1. Capture the evaluation time and load the approval; return `missing` if no row exists.
2. Match the supplied requester and reviewer IDs to the IDs bound to the approval.
3. Return unresolved for `EXECUTING` or `AUDIT_PENDING`; otherwise require `APPROVED`.
4. Resolve current requester and reviewer identities and check their current scopes and status.
5. Check approval expiry and the CRM record version bound at approval time.
6. Compare the saved policy hash with current rules, grants, and aggregation constraints; re-evaluate current policy.
7. Atomically claim the still-approved, unexpired row with a conditional update.
8. Write an `execution_started` audit event. If this fails, return unresolved before attempting a CRM mutation.
9. Perform the version-checked CRM write and insert its ledger row in one CRM transaction.
10. Write the success audit event and finalize the approval. If audit or finalization remains unresolved after a committed mutation, keep the operation unresolved for explicit recovery.

## Scenario matrix

| Scenario ID | Setup | Expected persisted state |
|---|---|---|
| S01 | Missing approval row | Approvals unchanged; CRM unchanged; no success audit |
| S02 | PENDING approval execution attempt | Approval remains `PENDING`; CRM unchanged; no success audit |
| S03 | Wrong scope at execution | `INVALIDATED` / `scope`; CRM unchanged; denial audit if available |
| S04 | Requester revoked before execution | `INVALIDATED` / `revoked`; CRM unchanged |
| S05 | Reviewer revoked before execution | `INVALIDATED` / `revoked`; CRM unchanged |
| S06 | Expired approval | `INVALIDATED` / `expired`; CRM unchanged |
| S07 | Stale record version | `INVALIDATED` / `stale`; CRM unchanged |
| S08 | Policy drift | `INVALIDATED` / `policy_changed`; CRM unchanged |
| S09 | Concurrent workers on one approval | One conditional claim wins; at most one CRM mutation |
| S10 | Crash or CRM write failure after claim with no ledger row | Approval stays `EXECUTING` until `recover()`, then becomes `APPROVED`; no mutation; retry uses a new execution ID and reruns checks |
| S11 | Approvals-store failure after CRM write | CRM mutation and ledger committed; approval may remain `EXECUTING`; report unresolved and recover later |
| S12 | Audit-store failure after CRM write | CRM mutation and ledger committed; approval is or remains unresolved (`AUDIT_PENDING` when writable); recover audit from ledger |
| S13 | Duplicate `execution_id` replay | Existing state; one mutation and one ledger row only; if state is `EXECUTING` or `AUDIT_PENDING`, caller receives `unresolved`, never success |
| S14 | Reviewer denial | Approval `REJECTED`; CRM unchanged; rejection audit if available |
| S15 | Rejection-audit failure | Approval remains `AUDIT_PENDING` and non-executable until recovery writes one rejection event, then becomes `REJECTED`; CRM unchanged |
| S16 | Successful execution | Approval `COMPLETED`; CRM row, ledger, and audit share the same approval and execution IDs |
| S17 | New `execution_id` against a `COMPLETED` approval | Execution rejected; approval remains `COMPLETED`; no additional CRM mutation or ledger row |

## Evidence-level assessment

This assessment applies to the implemented deterministic SQLite validation
baseline and its checked-in scenarios, not to the separate in-memory simulation
or a production service. It does not change the repository-level evidence field.

| Level | Status | Reason |
|---|---|---|
| L1 — Executable | met locally | SQLite approval, CRM-ledger, and audit stores plus the execution service are executable reference code. |
| L2 — Reproducible | met locally | The deterministic harness and tests reproduce bounded state/recovery behavior, including S15 rejection-audit recovery. |
| L3 — Environment validated | not met | No representative external CRM, real identity provider, or bounded non-production environment is included. Deterministic fakes alone are not L3 evidence. |
| L4 — Operational | not met | No deployment with telemetry, failure handling, and named operational ownership is evidenced. |
| L5 — Production validated | not met | No production or customer evidence is included. |

The repository's current CRM workflow stays at L2; these documents do not change its evidence-level field.

## What this does NOT guarantee

- Cross-store atomicity across approvals, CRM, and audit
- Tamper-proof or immutable audit
- Distributed concurrency or coordination across hosts
- Real identity-provider or CRM behavior
- Production readiness, production operation, or customer results

## Evidence criteria

A scenario requires its stable scenario ID, explicit identity/provider/scope and policy snapshots, approval and execution record versions, CRM pre-state and post-state, approval and ledger binding, audit/recovery outcome, persisted-state assertions, and raw command output. Pytest function names are not scenario identifiers.

The repository's CRM workflow remains at L2. This design does not change a repository evidence-level field and does not claim L3, L4, L5, production readiness, or customer results. Cross-store atomicity, tamper-proof audit, distributed coordination, real identity-provider semantics, and live CRM behavior are not guaranteed.
