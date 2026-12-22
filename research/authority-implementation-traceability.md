# Authority research: implementation traceability and gap register

**Research ID:** PAA-RN-003-TRACE  
**Version:** 0.1.0  
**Status:** Static source inspection of the current research branch; not a security audit  
**Inspected:** 2026-12-22

## 1. Purpose

Connect the philosophical and empirical research questions to the current reference implementation without claiming the code establishes moral legitimacy or production security.

Inspected:
- 04-reference-implementation/authority_policy.py
- 04-reference-implementation/institutional_authority.py
- tests/test_institutional_authority.py

This is a static reading of repository files. No local test command, adversarial runtime test, dependency audit, or deployment validation is claimed here.

## 2. Existing behavior observed

### 2.1 Basic authority evaluator

authority_policy.py represents a single principal/action grant with a validity interval and optional revocation timestamp. It evaluates matching policy rules by highest priority; equal-priority deny takes precedence over refer, and refer over allow. It includes aggregate action constraints, session aggregation, and a time-limited ticket whose use re-evaluates current grant state.

Important boundary: this module's Grant does not contain issuer, resource, purpose, delegation ancestry, policy version, identity proof, or evidence provenance. The ticket is reusable until expiry and does not consume itself or prevent repeated authorized executions; the source docstring says so. It is a bounded deterministic reference evaluator, not a complete authority protocol.

### 2.2 Institutional authority reference

institutional_authority.py currently includes:
- exact-action/resource delegation attenuation for one parent-child edge;
- chain traversal with cycle, missing ancestor, and active/revoked checks;
- support/contradiction evidence states;
- intake/filter records and a completeness check;
- a reviewer gate based on distinct actor strings, evidence-access flag, rationale, and conflict declaration;
- a two-distinct-actor policy-change check;
- request-ID binding and execution-time ancestry validation.

Important boundary: exact scope equality is narrower than a general partial-order scope model. Actor identity is represented by strings; there is no authentication or proof of distinct human control. The evidence gateway is append-only only by convention and is mutable in memory. A completeness result means every ingested item has a filter record, not that the evidence universe is complete or unbiased. The policy-change function checks two different strings and a rationale, not whether approval was valid under a constitutional change procedure.

### 2.3 Current tests

The inspected test file covers delegation attenuation, parent revocation, missing ancestor/cycle, four evidence states, intake/filter completeness, review gates, policy-change separation, execution-time checks, and request replay mismatch.

These are contract tests for the local model. They do not establish resistance to malicious privileged operators, race-free execution, independent reviewers, or real-world legitimacy.

## 3. Invariant-to-code traceability

| Research invariant | Current evidence in code/tests | Gap / next test |
|---|---|---|
| I-1 No authority amplification | delegate_grant checks action/resource equality and validity interval; tests reject widening | Add explicit scope lattice or document exact-match scope; test every scope dimension |
| I-2 Full-chain revocation | validate_delegation_chain traverses parents; parent revocation test | Add multi-hop chain tests, revocation at each depth, and concurrent revocation/execution race |
| I-3 Execution-time freshness | authorize_execution validates chain at execution time; use_ticket re-evaluates current grant | No atomic check-and-commit protocol; test TOCTOU with stateful executor |
| I-4 Approval/request binding | Request ID comparison in authorize_execution; replay test | Bind approval to canonical request digest, action/resource/purpose, policy version, and evidence snapshot |
| I-5 Referral is non-execution | Evidence/review gates can return REFER; basic evaluator has refer precedence | No executor boundary shown here; add integration contract proving REFER cannot invoke transport |
| I-6 Evidence provenance | Intake source and payload digest; filter rule ID/reason | No signed provenance, source authentication, transformation history, timestamp/version policy, or immutable ledger |
| I-7 Contestability | No full challenge/appeal lifecycle in inspected modules | Add appeal object, status transitions, reviewer assignment, execution hold, outcome, and remedy record |
| I-8 Accountability trace | Some actor fields exist in Review and PolicyChange | No complete event ledger linking proposal, approval, modification, execution, revocation, and remedy |
| I-9 Reviewer independence | Distinct requester/proposer/reviewer strings and conflict flag | No proof of identity, common manager, common incentives, shared control, or source independence |
| I-10 Policy change authorization | Proposer and approver strings must differ | No policy version chain, constitutional amendment rule, quorum, or rollback protection |
| I-11 Affected-party visibility | Not represented in inspected code | Define notice, reason, representation, appeal, and security-exception policy |
| I-12 Risk-sensitive fallback | ALLOW/DENY/REFER result type | No explicit risk/reversibility classification or calibrated fallback policy |

## 4. Evidence-model caution

The local Evidence class is a four-state encoding of two booleans. Its current decision() maps support-only to ALLOW, contradiction-only to DENY, both to REFER, and neither to REFER.

This is a policy choice, not a truth oracle. Support-only means no contradiction was represented in the current record; it does not prove truth, source reliability, completeness, or legitimacy. The model must not be described as implementing full paraconsistent reasoning or a complete four-valued logic unless its inference rules and semantics are formally specified.

## 5. Prioritized engineering work

### P0 — Correctness and contract boundaries
1. Add an execution adapter contract that makes REFER and DENY non-executable by construction.
2. Bind approval to a canonical request digest and immutable/versioned evidence and policy references.
3. Add tests for multi-hop delegation, revocation at each ancestor, stale policy, request mutation, and duplicate ticket use.
4. Verify test file syntax and run the full repository test/format/lint/security workflows on the branch; preserve exact run URLs and results.
5. Add a stateful test harness for the check/revoke/execute race; do not claim atomicity from sequential unit tests.

### P1 — Governance and review
1. Specify reviewer identity and independence threat model.
2. Implement a challenge/appeal state machine with execution hold and reasoned disposition.
3. Add affected-party notice and remedy requirements for consequential actions.
4. Define a policy-change version chain and authorized amendment process.
5. Separate evidence completeness, evidence quality, and evidence-selection legitimacy.

### P2 — Assurance
1. Threat-model privileged administrator, compromised identity provider, malicious agent, reviewer collusion, source poisoning, and audit-log tampering.
2. Consider signed grants, authenticated principals, append-only external audit, and key rotation only after a concrete threat model.
3. Add property-based/state-machine tests and concurrency testing.
4. Obtain independent review before making security or governance claims.

## 6. Research interpretation

The current code can test whether a declared rule is enforced in the model. It cannot answer whether the institution had the right to create the rule, whether the affected party consented, or whether a reviewer could safely exercise discretion. Those questions require separate normative analysis, organizational evidence, and human-subject research.

## 7. Sources and conceptual anchors

- Raz, J. (1986), The Morality of Freedom, Oxford University Press — authority as service and reasons.
- Pettit, P. (1997), Republicanism: A Theory of Freedom and Government, Oxford University Press — non-domination and contestability.
- Tyler, T. R. (2006), Psychological Perspectives on Legitimacy and Legitimation, Annual Review of Psychology. https://doi.org/10.1146/annurev.psych.57.102904.190038
- Sebastian, G., Ravy, D. K. & Sahadevan, J. (2026), Is a human in the loop all you need?, Acta Psychologica, 271, 108146. https://doi.org/10.1016/j.actpsy.2026.108146
- Romeo, G. & Conti, D. (2025 online; 2026 issue), Exploring automation bias in human–AI collaboration, AI & Society. https://doi.org/10.1007/s00146-025-02422-7

## 8. Validation status

Static inspection only. The latest GitHub Actions runs for the current PR head were observed as queued for CI and Security. No passing result is claimed. Recheck the exact run before treating validation as complete.
