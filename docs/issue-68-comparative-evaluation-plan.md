# Issue #68 — comparative execution-gate evaluation plan

**Version:** 0.1  
**Status:** Evaluation design; implementation and results not yet completed  
**Scope:** Deterministic local reference model. No production efficacy, security, distributed consistency, or live-provider performance claim.

## 1. Evaluation question

Compare four explicitly distinguished models under a frozen finite-state authority model:
- B0 — issue-time authorization: trust the issue-time decision at execution.
- B1 — execution-time revalidation: recheck current grant and policy immediately before the side effect.
- B2 — revalidation plus replay/idempotency control. Proposed until implemented.
- B3 — revalidation plus policy-service failure handling. Proposed until implemented.

B0 is an intentionally weak control baseline, not a recommended design.

## 2. Frozen scenario families

| Family | Required cases |
|---|---|
| Issue-time controls | valid allow; deny at issue; refer at issue |
| Authority freshness | expiry before use; revocation before use; principal, action, target and scope mismatch |
| Policy freshness | unchanged allow; changed to deny; changed to refer; policy-version mismatch |
| Approval lifecycle | approval expiry; revocation; consumption; duplicate execution |
| Replay and idempotency | same request replay; same key/same payload; same key/changed payload; concurrent duplicate claims |
| Policy-service availability | timeout; unavailable before issue; unavailable between issue and use; malformed response; stale cached allow |
| Audit and recovery | audit write failure before/after side effect; restart; partial persistence |
| Valid controls | unchanged valid operation; unrelated policy change; valid operation without replay |

Do not infer distributed guarantees from an in-process fake or SQLite-only test.

## 3. Primary outcome definitions

Report raw counts and denominators for each model and scenario family:
- Prohibited side-effect invocation: operation callback runs when execution must not occur.
- Valid-control rejection: operation is blocked when the frozen scenario says it should execute.
- Referral preservation: REFER remains non-executable and is not converted into authorization.
- Duplicate side effects: more than one side effect occurs for one logical request.
- Audit completeness: required decision, authority version, policy version, request identity and execution outcome are reconstructable.
- Recovery correctness: recovered state matches the predeclared state-machine outcome.
- Decision latency: local elapsed time, reported separately and not interpreted as production latency.

Do not collapse these into a single accuracy or reliability score.

## 4. Execution and measurement protocol

1. Freeze scenario definitions, model definitions, expected outcomes and analysis before confirmatory execution.
2. Execute each correctness scenario once per model; repeat only where concurrency or nondeterministic infrastructure is explicitly tested.
3. For timing, document warm-up and repetitions; report median, p95, sample count, runtime, OS and hardware.
4. Inject faults at named state transitions, not arbitrary sleeps.
5. Record operation callback count separately from the returned decision.
6. Preserve raw JSONL and a manifest containing commit SHA, lock hash, scenario hash, runner hash, command and environment.
7. Re-run from a clean checkout and compare artifact hashes.
8. Retain failures. Any post-result change requires a versioned protocol deviation.

## 5. Oracle and independence

The existing five-case execution-gate script is a semantic fixture with hand-authored expected outputs. It is not an independent oracle or latency benchmark.

For stronger comparative claims, derive expected outcomes from a written state-machine contract independent of implementation code; obtain independent engineering review before outcome inspection; preserve disagreements; and distinguish specification ambiguity from code defects.

## 6. Required counterexamples

- Authority revoked after planning but before the side effect.
- Policy changes from ALLOW to DENY and from ALLOW to REFER.
- Request payload, principal, action or target changes after approval.
- Approval replayed after successful execution.
- Two workers race to consume one approval.
- Policy service is unavailable while a stale cached ALLOW exists.
- Audit persistence fails before and after the side effect.
- Valid unchanged request is not unnecessarily blocked.

## 7. Threats to validity

- Construct: local state machine is not a deployed identity or policy service.
- Internal: oracle bugs, shared helpers and baseline mismatch.
- Concurrency: thread tests do not prove multi-process or distributed correctness.
- Oracle dependence: author-written expected outcomes can encode implementation assumptions.
- Performance: local interpreter timings do not establish network or production latency.
- External: finite synthetic cases do not estimate incident probability or customer outcomes.

## 8. Completion gates

- [ ] B0–B3 semantics specified; unimplemented models marked proposed.
- [ ] Scenario corpus and oracle independently reviewed.
- [ ] Replay, concurrency, policy-service failure, audit failure and recovery cases executable.
- [ ] Raw results and environment manifest retained.
- [ ] Clean-checkout reproduction succeeds.
- [ ] README and issue accurately reflect evidence.
- [ ] Independent engineer reproduces a critical path and reports findings.

**Current status:** design plan only. The existing five-case script remains a deterministic semantic fixture. No new comparative result is claimed.