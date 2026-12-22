# Authority control matrix

| Institutional concern | Failure mode | Reference control | Test coverage | Residual limitation |
|---|---|---|---|---|
| Legitimacy vs power | Capability mistaken for permission | Separate grant, evidence, review, execution gates | Execution contract tests | Does not prove political legitimacy |
| Delegation | Privilege escalation | Exact-scope child grant attenuation | Delegation tests | No signed token or wildcard scopes |
| Separation of powers | Self-approval | Reviewer differs from requester/proposer | Review tests | Does not prevent collusion |
| Gatekeeper asymmetry | Hidden filtering | Intake/filter ledger with reason and rule | Gateway tests | Trusted intake custody is external |
| Rubber-stamping | Approval without evidence | Evidence-access and rationale requirements | Review tests | Does not measure intent |
| Revocation | Stale approval executes | Current ancestry revalidation | Revocation test | No distributed race guarantee |
| Policy capture | Unilateral boundary change | Distinct proposer and approver | Policy tests | No independent policy store |
| Oversight | Audit rewriting | Explicit custody boundary | Documentation/demo | Tamper-evident storage not implemented |
| Evidence conflict | Conflict collapsed to boolean | Four-valued evidence state | Evidence tests | No authenticity/freshness engine |

## Evidence levels

- L0: architecture and research proposal.
- L1: executable local model.
- L2: reproducible local contract tests after CI/clean-checkout validation.
- L3+: not established; no representative external environment or production integration.
