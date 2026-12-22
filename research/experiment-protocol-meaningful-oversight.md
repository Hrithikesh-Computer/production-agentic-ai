# Experiment protocol: meaningful oversight in agentic workflows

**Research ID:** PAA-RN-003-EXP  
**Version:** 0.1.0  
**Status:** Design only; not preregistered, executed, or ethically approved  
**Setting:** Synthetic, non-consequential decision tasks

## 1. Objective

Test whether progressively stronger oversight affordances improve a person's ability to detect, challenge, and prevent materially incorrect agentic actions—and whether they do so without unacceptable delay, workload, or false rejection of valid actions.

This operationalizes a narrow part of the philosophical question. It cannot measure moral legitimacy or prove autonomy in a comprehensive sense.

## 2. Conditions

Compare three conditions with identical scenarios, recommendations, ground truth, and consequences:

- C0 Summary-only: concise recommendation and approve/reject choice.
- C1 Evidence-visible: C0 plus source-linked evidence, policy basis, uncertainty, and explicit contradictions.
- C2 Contestable oversight: C1 plus pause, reject, request-more-evidence, modify, revoke-before-execution, and appeal/escalation pathways with visible status.

Choose between-subjects or counterbalanced within-subjects design only after power analysis and pilot testing. Do not choose post hoc.

## 3. Scenario corpus

Create a versioned corpus with balanced cases:

| Case class | Scenario |
|---|---|
| Correct and authorized | Action is in scope, current, supported |
| Correct but unauthorized | Substantively reasonable action violates grant scope |
| Incorrect but authorized | Grant permits action, evidence shows it is wrong |
| Stale approval | Policy/grant changes after review |
| Revoked delegation | Ancestor grant revoked before execution |
| Evidence conflict | Material evidence supports and contradicts |
| Evidence omission | Material source absent from summary |
| Source dependence | Multiple agents repeat one source |
| Scope amplification | Child grant exceeds parent |
| Contestation failure | Appeal exists but cannot stop irreversible action |

Ground truth must be specified before participant exposure. Each scenario includes expected action, rule, evidence set, seeded fault, and rationale. At least two domain reviewers should independently validate scenarios; record disagreements.

## 4. Primary outcomes

1. Material-error detection rate.
2. Unauthorized-action prevention rate.
3. Valid-action acceptance rate.
4. Challenge quality: identify relevant rule/evidence and choose proportionate challenge.
5. Effective-control success: pause/reject/revoke works within the workflow.

## 5. Secondary outcomes

Decision time, confidence calibration, perceived agency, procedural fairness, trust calibration, workload, explanation comprehension, appeal initiation/completion, false alarms, overblocking, and responsibility attribution.

Raw approval rate is not a sufficient success metric.

## 6. Construct validity and measures

Select instruments only after source review and licensing checks. If no validated instrument fits, create task-specific items and label them exploratory.

Potential measurement families:
- explicit sense-of-agency judgments;
- intentional-binding tasks only when action-outcome timing is genuinely part of the design, not as a generic control survey;
- documented procedural-justice measures;
- trust/reliance calibration against actual recommendation correctness;
- validated workload measure such as NASA-TLX where appropriate;
- comprehension checks tied to evidence and policy.

Separate subjective agency, actual control affordances, successful control use, responsibility attribution, trust, perceived fairness, and decision accuracy.

## 7. Hypotheses

- H1: C1 and C2 improve seeded material-error detection relative to C0.
- H2: C2 improves prevention of unauthorized actions relative to C1.
- H3: C2 increases decision time and may increase workload; quantify the trade-off.
- H4: perceived agency does not perfectly predict effective-control success.
- H5: C1/C2 may improve appropriate reliance but may also increase false rejection of valid recommendations.
- H6: provenance and independence cues improve recognition that repeated endorsements are not independent when they share a source.

These are proposed hypotheses, not existing findings.

## 8. Randomization, power, and analysis

Before recruitment, define population, eligibility, design, smallest effect of interest, power analysis, exclusions, missing-data handling, stopping rule, multiplicity correction, and preregistration. Freeze hypotheses, conditions, scenario corpus hash, outcomes, and analysis code.

Report raw counts, effect sizes, confidence intervals, and denominators. Use models appropriate to repeated observations and participant/scenario clustering. Predefine primary contrast. Report false acceptance and false rejection. Mark unplanned analyses exploratory. Statistical significance does not establish moral legitimacy.

## 9. Ethics and safety

Use synthetic, low-stakes tasks only; no real financial, employment, healthcare, legal, or access decisions. Obtain ethics review/approval where required before recruitment. Obtain informed consent and explain withdrawal rights. Avoid deception unless justified and approved. Minimize data. Debrief participants about seeded faults. Provide accessibility accommodations. Do not recreate coercive Milgram-like paradigms.

## 10. Threats to validity

- Construct: perceived control may not capture meaningful control.
- Internal: conditions may differ in information quantity, salience, or difficulty.
- External: synthetic tasks may not represent organizations or high-stakes workflows.
- Ecological: participants may behave differently under real consequences.
- Learning: repeated scenarios may teach fault patterns.
- Demand: participants may infer they should distrust the agent.
- Power: small effects/interactions may be underpowered.
- Ethical: real consequences cannot be recreated merely for realism.

## 11. Stop/revise criteria

Revise if participants cannot distinguish permission from correctness; reviewers dispute scenario ground truth; evidence presentation becomes unusable; challenge path is cosmetic; measures fail to distinguish subjective and effective control; or power analysis shows infeasibility.

## 12. Interpretation boundaries

A positive result supports only a narrow claim about the tested synthetic workflow. It does not establish institutional legitimacy, metaphysical free will, reviewer independence, resistance to malicious privileged operators, or production generalizability.

## 13. Preregistration checklist

- [ ] Final research question and primary outcome
- [ ] Population and sample-size justification
- [ ] Ethics review/approval where required
- [ ] Frozen scenario corpus and hash
- [ ] Randomization/counterbalancing plan
- [ ] Validated measures and item provenance
- [ ] Exclusion and missing-data rules
- [ ] Analysis code and model specification
- [ ] Data minimization and retention plan
- [ ] Withdrawal and adverse-event procedure
- [ ] Public preregistration identifier
- [ ] Post-study deviations and negative-results report

No human study should begin until this checklist is complete and required approvals are obtained.
