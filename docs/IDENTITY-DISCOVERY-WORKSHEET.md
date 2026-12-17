# Identity Discovery Worksheet: Tenant Isolation (I2)

## 1. Purpose

**No production writes.** This worksheet resolves the identity and tenancy facts required before a non-production CRM integration. The local provider stores identities under `(principal, tenant)` and requires both values for resolution and authorization ([implementation](../prototypes/crm_operational_copilot/identity_provider.py), [tests](../prototypes/crm_operational_copilot/test_identity_provider.py)). This is a local isolation behavior, not authenticated identity or proof of a production tenancy model.

## 2. Questions for the Identity Owner

| ID | Question | Why it matters | Acceptable answer |
|---|---|---|---|
| Q1 | Is the target service single-tenant or multi-tenant? | Determines whether tenant isolation is a hard security boundary. | Named tenancy model, data boundary, and owner-approved scope; no assumption based only on current deployment. |
| Q2 | What stable subject and tenant key does the target identity provider guarantee? | The local tuple-keyed lookup cannot establish the external provider's subject namespace or tenant binding. | Immutable authenticated subject plus authoritative tenant identifier used in lookup and authorization. |
| Q3 | Can the same principal exist in two tenants? | Collision possibility determines whether one principal string is globally unique. | Explicit IdP guarantee with documented namespace, or affirmative collision allowance and test fixtures. |
| Q4 | How is tenant context propagated to authorization? | Prevents caller-controlled or dropped tenant context from changing scope. | Signed/validated claim or server-side mapping propagated to every CRM and policy decision. |
| Q5 | What happens if tenant context is missing? | The local provider rejects a missing tenant; an external integration must preserve that fail-closed behavior. | Deny with reason, correlation ID, and no side effect; never fall back to a principal-only lookup. |
| Q6 | Can tenant membership change during a session? | Stale claims can preserve access after membership changes. | Defined token/session lifetime, revocation propagation bound, and revalidation point before each consequential action. |
| Q7 | How are cross-tenant requests audited? | Denials and attempted escalation need reviewable evidence. | Durable denial event with subject, requested tenant, resolved tenant, reason, timestamp/sequence, and retention policy. |

## 3. Non-Production Test Plan

Run with synthetic principals and no production writes. Use real IdP test identities where available; otherwise label fakes as local simulation.

| Test | Action | Assertion | Pass criterion |
|---|---|---|---|
| Collision witness | Create same principal string in two tenants with different scopes and resolve each. | Each `(principal, tenant)` resolves only its own identity. | No overwrite or cross-tenant scope transfer; both lookups are deterministic. |
| Missing tenant context | Omit tenant claim/context on read and write authorization. | Decision is deny; no fallback lookup occurs. | Zero CRM side effects; denial is correlated and auditable. |
| Cross-tenant escalation | Authenticate as tenant A, request tenant B resource/action. | Requested tenant differs from authenticated tenant. | Fail-closed denial at both policy and CRM boundary; event captures both tenant values. |
| Mid-session mutation | Revoke or move tenant membership after token/session issue, then execute an approved action. | Current authorization is re-evaluated. | Revocation/membership change prevents mutation within the approved propagation bound. |
| Concurrent resolution | Concurrently resolve/update identical principal names in two tenants. | No race swaps identity or scope. | Every decision remains tenant-bound; no cross-tenant result across repeated runs. |
## 4. Acceptance Criteria for Closing I2

- Identity lookup key includes stable principal subject and authoritative tenant; tenant is required, not optional.
- Authorization verifies resolved tenant equals request/CRM tenant, and missing/mismatched context denies.
- CRM connector enforces tenant boundary independently of the agent’s requested scope.
- Collision, missing-context, escalation, membership mutation, and concurrency tests pass with zero cross-tenant effects.
- Denials are observable and retained under the approved audit policy.
- Identity owner, security reviewer, and CRM/data owner sign off the boundary and revocation propagation bound.

## 5. Owner Roles

- **Primary:** Security/identity owner, accountable for subject namespace, tenant claim, lifecycle, revocation, and authorization semantics.
- **Verification:** Audit/compliance owner, accountable for denial-event completeness and retention.
- **Integration:** Engineering and CRM/data owner, accountable for propagating tenant context and enforcing row/object boundaries.

## 6. Single-Tenant Qualification

A confirmed single-tenant deployment makes cross-tenant collision I2 a non-issue for that deployment scope, but does not establish principal uniqueness or future multi-tenant safety. The identity owner must confirm Q1 in writing; do not assume single tenancy from local fixtures or the repository. Any later tenant expansion reopens I2 acceptance.

**Evidence tier:** source and [local identity tests](../prototypes/crm_operational_copilot/test_identity_provider.py) verify tenant-qualified lookup behavior; they do not authenticate identities or validate an external IdP. The production tenancy model and subject namespace remain UNKNOWN pending owner answers to Q1-Q4.