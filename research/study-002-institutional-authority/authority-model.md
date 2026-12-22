# Authority model and invariants

## 1. Scope and distinction

This model concerns enforceable permission inside a declared software organization. It does not infer that the organization, its policies, or its administrators possess legitimate political or moral authority. Verified identity, capability, policy decision, human approval, and permission to execute are separate facts.

## 2. Actors

| Actor | Responsibility | Critical prohibited collapse |
|---|---|---|
| Principal/requester | Initiates an action | Cannot approve own request |
| Grant issuer | Issues bounded authority | Cannot create authority outside its mandate |
| Delegate/agent | Acts within attenuated grant | Cannot self-expand scope |
| Intermediary | Filters and routes evidence | Must preserve intake/filter provenance |
| Reviewer | Independently evaluates request | Cannot be requester or proposer |
| Executor | Performs authorized action | Must revalidate at execution |
| Policy proposer | Proposes policy changes | Cannot approve own boundary change |
| Auditor | Inspects provenance history | Requires a separately defined custody boundary |

## 3. Grant schema

A grant binds a unique identifier, issuer, principal, action, resource, not-before time, expiry, delegation permission, optional parent identifier, and optional revocation time.

The child grant must preserve the parent's action and resource, start no earlier than the parent, expire no later than the parent, and identify the parent principal as issuer. This version supports exact-scope attenuation only; wildcard/resource-set semantics are not implemented.

## 4. Invariants

1. Every grant has an identifiable issuer.
2. Child action/resource cannot expand or change parent scope.
3. Child validity cannot exceed parent validity.
4. Parent must explicitly permit delegation.
5. Child issuer must equal parent principal.
6. Delegation ancestry cannot contain repeated grant identifiers.
7. Every ancestor is rechecked at execution time.
8. Conflicting or absent evidence is referred; contradictory-only evidence is denied.
9. Requester and proposer cannot review their own request.
10. Conflict, missing evidence access, or missing rationale causes referral.
11. Policy proposer cannot approve own authority-boundary change.
12. Every intake request has one filter decision with reason and rule identifier.
13. Local logs are not tamper-proof; independent custody is a separate trust requirement.

## 5. Four-valued evidence semantics

| Supports | Contradicts | State | Default effect |
|---|---|---|---|
| yes | no | True | Continue to policy/review gates |
| no | yes | False | Deny |
| yes | yes | Both | Refer |
| no | no | Neither | Refer |

Evidence state is epistemic, not an authorization verdict. True does not independently grant permission; execution still requires valid grants, accepted review, request binding, and current ancestry.

## 6. Separation of powers

The workflow separates proposal, review, execution, and audit. The same actor must not unilaterally define policy, decide evidence, approve, execute, and certify the action. Separation is a risk control, not proof of independence; collusion, shared credentials, common ownership, and platform compromise remain possible.

## 7. Gatekeeper information asymmetry

Filtering is not inherently improper. The model records the intake set and a decision for each request, including forwarding status, reason, and rule identifier. This comparison is meaningful only if the intake boundary is independently trustworthy. An administrator able to rewrite both intake and filter ledgers can conceal omissions.

## 8. Rubber-stamping signals

The reference model enforces minimum procedural conditions. It does not infer intent from review duration, repeated phrasing, approval rates, or other behavioral signals. Such signals may support sampling and escalation in future work, but should not automatically accuse reviewers or determine permission without validation.

## 9. Trust boundaries and residual risk

The local Python model does not authenticate identities, sign grants, protect policy files, isolate administrators, or provide tamper-evident audit storage. A platform owner controlling application, identity provider, runtime, and storage can bypass or rewrite local controls. Stronger deployments require independently administered identity, policy, execution, and audit boundaries with tested recovery and key custody.

## 10. Decision sequence

1. Bind the request to a stable request identifier.
2. Resolve the evidence state.
3. Require meaningful review by a distinct actor.
4. Validate complete grant ancestry against current time and revocation state.
5. Execute only when every gate allows.
6. Record inputs, decision, policy version, actor identities, and outcome in an independently protected audit system (not implemented here).
