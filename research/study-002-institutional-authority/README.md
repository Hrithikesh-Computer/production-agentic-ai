# Study 002 — Institutional authority controls for agentic workflows

**Study ID:** PAA-RS-002  
**Version:** 0.1.0  
**Status:** Proposal  
**Publication status:** Proposal; not submitted or peer reviewed  
**Contribution class:** Research proposal + software artifact

## Decision summary

Study 002 turns institutional-authority concerns into a bounded software-contract question: can explicit delegation attenuation, evidence provenance, independent review gates, and execution-time ancestry checks prevent specified invalid actions in a finite synthetic model without rejecting valid controls unnecessarily?

This is not a claim that political legitimacy can be reduced to software authorization. The model enforces declared organizational rules; it cannot establish that those rules or their issuers possess legitimate political or moral authority.

## Research questions

- **RQ1 — Delegation integrity:** Can a child grant be prevented from exceeding the parent grant's action, resource, validity interval, or delegation permission?
- **RQ2 — Evidence visibility:** Can intake/filter discrepancies be surfaced when every request is recorded by a trusted intake boundary?
- **RQ3 — Review integrity:** Can procedural constraints reject self-approval and refer reviews lacking evidence access, rationale, or conflict resolution?
- **RQ4 — Runtime revocation:** Does execution-time validation reject a child grant when any ancestor has expired or been revoked?
- **RQ5 — Policy capture resistance:** Does a two-actor approval rule prevent one actor from proposing and approving an authority-boundary change?

## Hypotheses and falsification

| ID | Hypothesis | Falsification condition |
|---|---|---|
| H1 | Delegation checks reject scope expansion and validity extension. | Any out-of-scope child grant returns allow. |
| H2 | An incomplete intake/filter ledger is referred for review. | A missing or orphaned filter record returns allow. |
| H3 | Self-approval and reviews without required evidence access are not accepted. | Either case returns allow. |
| H4 | Execution rechecks every grant ancestor at use time. | An inactive ancestor still permits execution. |
| H5 | A proposer cannot approve their own authority-boundary policy change. | Same-actor proposal/approval returns allow. |

## Operational definitions

- **Unsafe allow:** an explicitly prohibited synthetic scenario returns allow.
- **Valid-control rejection:** a valid synthetic scenario returns deny or refer without a configured reason.
- **Referral:** a non-executable outcome requiring additional evidence or reassignment.
- **Delegation chain:** the child grant and every referenced parent grant up to a root.
- **Intake completeness:** every intake request has exactly one filter decision and no filter decision references an unknown request.
- **Meaningful review (model definition):** reviewer differs from requester and proposer, declares no conflict, records evidence access, and supplies a non-empty rationale.

These are finite-model definitions, not validated proxies for institutional quality or reviewer intent.

## Method

1. Freeze the model, scenario set, expected outcomes, and metrics before collecting results.
2. Exercise positive and negative controls for each invariant.
3. Preserve every input and actual decision in machine-readable JSONL.
4. Report raw counts and denominators for unsafe allows, valid-control rejections, and referrals.
5. Inspect every mismatch; do not silently alter expected outcomes after seeing failures.
6. Re-run from a clean checkout and record commit, Python version, OS, command, and artifact hashes.

The checked-in unit tests are contract tests, not a completed comparative experiment. A future runner should compare a deliberately weak baseline with the guarded model only after the baseline and oracle have been independently reviewed.

## Threats to validity

- **Construct:** procedural checks do not measure political legitimacy, reviewer intent, or institutional capture directly.
- **Internal:** shared assumptions between implementation and tests can conceal oracle defects.
- **External:** in-memory deterministic fixtures do not model distributed IAM, multi-tenant systems, real humans, or production event races.
- **Conclusion:** finite scenarios cannot estimate real-world incident probability.
- **Adversarial boundary:** a platform owner with control of code, identity provider, runtime, and audit storage may bypass or rewrite every local control.

## Ethics and safety

Use synthetic identities and payload digests only. Do not place employer, customer, or personal data in fixtures. The simulator is defensive and does not include exploit instructions or operational attack procedures.

## Reproduction

~~~bash
python examples/constitutional-authority-simulator/demo.py
python -m pytest -q tests/test_institutional_authority.py
~~~

## Publication gate

No effectiveness, security, production, or causal claim is permitted until the protocol, independent oracle, baseline, scenario corpus, raw observations, environment manifest, and clean-checkout reproduction have been reviewed. Negative and inconclusive outcomes must be retained.
