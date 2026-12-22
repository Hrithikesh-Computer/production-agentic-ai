# Formal model: delegated authority, evidence, contestability, and accountability

**Research ID:** PAA-RN-003-FM  
**Version:** 0.1.0  
**Status:** Proposed formalization; not a verified theorem or production policy

## 1. Purpose

Translate the philosophical research question into explicit properties that can be implemented and falsified in a bounded software model. This model does not prove political or moral legitimacy. It specifies operational properties for a workflow claiming to enforce delegated authority.

## 2. Actors and state

Actor set: originator, delegator, agent, reviewer, policy owner, executor, affected party.

A request is the tuple (subject, action, resource, purpose, context, deadline, evidence set). A grant contains issuer, grantee, scope, purpose, constraints, validity interval, parent grant, status, and version. Policy, evidence, and workflow state are time-indexed.

Decision function: D(request, time) ∈ {ALLOW, DENY, REFER}. REFER is not a weak allow. It means the system cannot safely decide under configured policy and protected execution must not occur.

## 3. Five separate dimensions

1. Provenance: trace a grant to its origin and delegation chain.
2. Scope: request fits every applicable constraint in the chain.
3. Freshness: grants, policy, identity status, and approval remain valid at execution.
4. Evidence: material sources, contradictions, provenance, and filtering are inspectable.
5. Contestability: an affected or authorized party can challenge the decision and receive a reasoned review.

Do not collapse these dimensions into one boolean called “authorized.”

## 4. Definitions

### 4.1 Scope attenuation

For child grant gc and parent grant gp, scope(gc) must be a subset of scope(gp), and child constraints must be at least as restrictive as parent constraints. A child grant must not widen authority.

### 4.2 Chain validity

ChainValid(g,t) holds only if every grant in the ancestry exists; each child is issued by the parent grantee or an explicitly authorized delegator; child scope is contained in parent scope; every grant is within its validity interval; no grant in the chain is revoked or suspended; and required policy versions remain applicable.

A syntactically valid chain is not proof that root authority is morally legitimate.

### 4.3 Evidence completeness

Let Required(r,P_t) be the material evidence classes required by policy for request r. Let Available(r,t) be evidence actually available to the decision process.

Complete(r,t) := Required(r,P_t) is a subset of Available(r,t).

Completeness is relative to an explicit policy. It does not establish truth, authenticity, fairness of selection, or completeness of the real-world record.

### 4.4 Contradiction-aware evidence

Represent support and contradiction as two independent bits:
- (1,0): support only;
- (0,1): contradiction only;
- (1,1): both;
- (0,0): neither.

This is a four-valued representation of recorded support and contradiction, not a probability and not a claim that reality itself has four truth values. Policy must define how each state maps to allow, deny, or refer. In ambiguous/high-impact cases, REFER may be required.

### 4.5 Effective human control

For reviewer h and action a, define Control(h,a) as the conjunction of:
- inspect the material decision basis;
- understand an intelligible, case-specific explanation;
- pause before irreversible execution;
- reject the proposed action;
- modify the proposal and trigger revalidation;
- revoke applicable authorization;
- contest and receive a reasoned response;
- recover through feasible rollback/remedy where possible.

A UI button alone does not establish working control. Test each capability end-to-end.

## 5. Operational invariants

**I-1 No authority amplification:** each child grant's scope is no broader than its parent.

**I-2 Full-chain revocation:** if any applicable ancestor grant is revoked, descendants cannot authorize execution.

**I-3 Execution-time freshness:** approval at ta cannot authorize execution at te unless all mutable relevant state is revalidated at te.

**I-4 Approval/request binding:** approval for r1 cannot be replayed for materially different r2.

**I-5 Referral is non-execution:** if decision is REFER, protected execution does not occur.

**I-6 Evidence provenance:** every material item has source identifier, timestamp/version, transformation history, and inclusion/exclusion status.

**I-7 Contestability:** a challenge can be submitted, tracked, and answered by a reviewer authorized to inspect the contested basis. The system under challenge cannot silently discard it.

**I-8 Accountability trace:** record who proposed, approved, modified, executed, revoked, and reviewed each action, including the authority basis for each role.

**I-9 Independence is not inferred from labels:** distinct usernames do not prove independent reviewers. Independence requires a threat model and evidence about shared control, incentives, information sources, and privilege.

**I-10 Policy change authorization:** policy changes are authorized under the prior policy or a separately specified constitutional process. A new policy cannot retroactively legitimize its own installation.

**I-11 Affected-party visibility:** where action materially affects a person, policy specifies notice, reasons, and appeal. Security exceptions require explicit scope and review.

**I-12 Risk-sensitive fallback:** for protected irreversible actions, REFER or DENY may be required under uncertainty. For low-risk reversible actions, bounded continuation may be permitted. Classification and fallback must be explicit.

## 6. Non-properties

These invariants cannot prove root authority is morally legitimate; consent is informed or uncoerced; evidence includes every affected perspective; reviewers are psychologically independent; an institution is democratic or non-dominating; recorded identity is the human who acted; logs are immutable; rollback repairs all harm; or an explanation faithfully represents internal computation.

These require institutional, legal, social, security, and empirical analysis beyond the reference model.

## 7. Adversarial counterexamples

1. Valid grant chain, invalid root: technically valid delegation originates from an issuer without legitimate standing.
2. Valid approval, stale policy: reviewer approved under v1; v2 revokes the action before execution.
3. Complete but biased evidence: all policy-required fields exist, but policy excludes affected-party testimony.
4. Independent identities, common control: two reviewer accounts are controlled by one administrator.
5. Contestability theater: appeal can be submitted but cannot pause execution or reach an independent reviewer.
6. Revocation race: authorization is checked, revoked, then executed from stale cached state.
7. Explanation without reason: fluent summary omits the actual evidence and rule that determined the decision.
8. Emergency capture: exception becomes permanent or is repeatedly renewed by the same authority.
9. Collective endorsement illusion: multiple agents repeat one upstream source and are counted as independent corroboration.
10. Irreversible action: interface offers rollback but the external effect cannot be undone.

## 8. Candidate decision pipeline

1. Authenticate actor and verify credential status.
2. Resolve request identity, action, resource, purpose, and context.
3. Validate complete delegation chain and scope attenuation.
4. Load current policy and verify provenance/version.
5. Bind approval to exact request and evidence version.
6. Evaluate required evidence and contradiction states.
7. Determine whether review is required and whether reviewer has actual authority and evidence access.
8. Revalidate mutable state immediately before execution.
9. Execute only if all mandatory predicates hold.
10. Record decision, evidence, policy version, authority chain, and outcome.
11. Preserve challenge and remedy pathways.

This sequence alone is not concurrency-safe. Time-of-check/time-of-use protection requires atomicity or an equivalent execution protocol.

## 9. Evaluation properties

Measure unauthorized execution, false denial, stale approval acceptance, revoked-chain acceptance, scope amplification, replay acceptance, referral propagation, material evidence omission, seeded contradiction detection, challenge availability/completion, time to pause/revoke/remedy, reviewer-independence violations, attribution completeness, and policy-change traceability.

Report denominators and confidence intervals. Separate software-contract tests from security assurance and real-world legitimacy.

## 10. Repository traceability

- authority_policy.py: map actual semantics to I-1 through I-5 and document gaps.
- prototypes/crm_operational_copilot/: test request binding and freshness.
- examples/four-pillar-reference/: consider race, challenge, and evidence-selection tests after design review.
- study-001-authority-freshness/: freshness and aggregate-action properties.
- study-002-institutional-authority/: provenance, review separation, and policy change.

Do not implement every invariant at once. First create a traceability matrix from invariant to existing code, tests, gaps, and threat assumptions.
