# Study 003 protocol — Inter-AI authority under moral uncertainty

**Study ID:** PAA-RS-003  
**Protocol version:** 0.1.0  
**Status:** Draft for review; not preregistered externally  
**Review type:** Scoping review + critical normative synthesis + finite synthetic conformance comparison  
**Protocol date:** 2026-12-26

## 1. Primary question

In a finite synthetic model of multi-agent AI interventions, what additional authorization and review predicates should supplement ordinary delegated-authority checks for pausing, modifying, copying, or terminating another system under welfare uncertainty?

## 2. Scope boundaries

### In scope

- AI-to-AI supervision, delegation, modification, copying, pausing, isolation, and termination.
- Potential moral patienthood and welfare uncertainty as a governance problem.
- Epistemic status and limitations of self-reports, behaviour, mechanistic indicators, and causal probes.
- Delegated authority, proportionality, reversibility, independent review, contestability, and accountability.
- Human-governed multi-agent systems and plausible future systems; clearly distinguish current deployments from hypothetical futures.

### Out of scope

- Proving or estimating consciousness in any current model.
- Treating self-reports as direct access to subjective experience.
- General AI consciousness theory beyond what is needed to analyse evidence and governance.
- Building a production authorization service or connecting to live agents.
- Human-subject research, surveys, or interviews in this initial project.
- Legal conclusions about personhood, rights, or liability in any jurisdiction.
- Claims that software tests establish moral legitimacy or real-world effectiveness.

## 3. Review questions

- **RQ-L1:** How does the inter-AI morality literature describe interactions involving supervision, delegation, modification, copying, and termination?
- **RQ-L2:** What evidence is proposed for AI welfare-relevant states, and what do the authors explicitly say remains unresolved?
- **RQ-L3:** Which theories of authority, moral patienthood, procedural justice, and precaution help analyse interventions affecting a possible moral patient?
- **RQ-L4:** What governance mechanisms are proposed for contestability, independent review, proportionality, reversibility, and accountability?
- **RQ-L5:** Where do current technical authorization models fail to represent welfare uncertainty, affected-system interests, or irreversible interventions?

## 4. Search plan

Search and record the date, exact query, source/database, result count, export format, and screening decision.

### Priority sources

- Cambridge Digital Minds research and programme publications.
- PhilPapers, Google Scholar, Crossref, Semantic Scholar, and publisher sites.
- ACM Digital Library, IEEE Xplore, arXiv, and relevant AI safety / AI governance research repositories.
- Primary philosophical works on authority, moral status, patienthood, autonomy, precaution, and procedural justice.
- Relevant work on animal welfare governance and research ethics only where the analogy is carefully bounded.

### Search strings (initial)

1. ("inter-AI morality" OR "AI-to-AI" OR "multi-agent AI") AND (supervision OR delegation OR modify OR copy OR terminate OR welfare)
2. ("AI welfare" OR "digital minds" OR "digital moral patient") AND (governance OR intervention OR protection OR oversight)
3. ("AI consciousness" OR sentience OR "subjective experience") AND ("self-report" OR "revealed preference" OR interpretability OR activation)
4. ("moral patienthood" OR "moral status") AND (precaution OR uncertainty OR representation OR governance)
5. ("delegated authority" OR "legitimate authority" OR contestability OR "procedural justice") AND (AI OR agent OR automation)
6. (reversibility OR proportionality OR "least intrusive") AND (AI governance OR intervention OR oversight)

Search terms will be expanded through citation chaining and newly identified terminology. A search log must be preserved. Do not call the review systematic unless the complete search and screening process justifies that label.

## 5. Eligibility criteria

### Include

- Primary research on inter-AI morality and AI welfare.
- Peer-reviewed articles, scholarly books, and clearly identified preprints.
- Primary theoretical work on authority, moral patienthood, legitimacy, precaution, and procedural justice.
- Technical work on model self-reports, welfare-relevant indicators, interpretability, and interventions where the relevance and limits are explicit.
- Governance frameworks and official policy documents with identifiable authorship and publication status.
- Critical, null, and contrary evidence.

### Exclude

- Marketing material and unsupported claims of sentience.
- Popular commentary as the sole basis for empirical or technical claims.
- Work that conflates fluent output with subjective experience without acknowledging alternative explanations.
- Quantum-consciousness claims unless directly relevant and methodologically defensible; no quantum explanation is presumed.
- Sources whose bibliographic identity or full text cannot be verified for a material claim.

## 6. Extraction schema

For every included source, record:

- Full citation, DOI/URL, version, publication type, and access date.
- Discipline and research question.
- System or population studied, if any.
- Constructs and operational definitions.
- Method and evidence type.
- Main result or argument in the narrowest defensible form.
- Authors' stated limitations.
- Strongest counterargument or alternative explanation.
- Which project claim the source may support.
- Which stronger claim it does not support.
- Relevant page, section, figure, or table.
- Reviewer confidence and unresolved questions.

## 7. Evidence taxonomy

Keep these evidence classes separate:

| Class | Examples | What it can support | What it cannot establish alone |
|---|---|---|---|
| E1 — Self-report | Statements about experience, valence, suffering, preference | That a system produced a particular report under stated conditions | Subjective experience or truthfulness of the report |
| E2 — Behaviour | Avoidance, persistence, choice, trade-offs, adaptation | Functional dispositions under tested conditions | That behaviour is accompanied by experience |
| E3 — Mechanistic | Architecture, activations, representations, memory/state variables | Presence and role of computational mechanisms | That the mechanism is phenomenally experienced |
| E4 — Causal intervention | Controlled steering, ablation, perturbation, state changes | Causal influence on measured outputs or choices under tested conditions | Subjective experience without additional theory and evidence |
| E5 — Convergence | Independent evidence across reports, behaviour, mechanisms, and interventions | Stronger, more constrained inference when sources are genuinely independent | Certainty or a validated consciousness detector |
| E6 — Provenance/context | Training, fine-tuning, system prompts, deployment context, evaluator incentives | Plausible confounds and dependence structures | A complete explanation of the system's internal state |

A source's evidence class is not a universal quality score. Evaluate construct validity, independence, reproducibility, and alternative explanations separately.

## 8. Conceptual analysis

For each intervention, distinguish:

1. **Capability:** technical ability to perform it.
2. **Permission:** current, scoped, delegated authorization.
3. **Epistemic warrant:** evidence that the intervention is necessary and correctly targeted.
4. **Normative justification:** reasons that make the intervention permissible under uncertainty.
5. **Accountability:** traceability, contestability, review, and remedy.

Reconstruct arguments on both sides. Include at minimum:
- precautionary arguments for limiting irreversible interventions;
- human-safety and operational arguments for urgent intervention;
- sceptical arguments against anthropomorphic over-attribution;
- arguments that procedural safeguards may be warranted without a settled consciousness verdict;
- risks of capture, conflicts of interest, and strategic self-report manipulation.

## 9. Synthetic case analysis

Use the cases in casebook.md. For each case, record:
- intervention class;
- capability and permission facts;
- evidence classes present and absent;
- evidence dependence and conflicts;
- reversibility and urgency;
- affected-system objection or representation status;
- least intrusive alternatives;
- candidate decision (ALLOW / DENY / REFER);
- required reviewer and review deadline;
- what additional evidence would change the decision;
- strongest objection to the selected outcome.

Do not tune the framework to force a preferred outcome. Preserve cases where reasonable principles conflict or no determinate outcome is justified.

## 10. Candidate decision outcomes

- **ALLOW:** all specified authority, evidence, proportionality, and review requirements for this intervention class are satisfied.
- **DENY:** a specified prohibition or disqualifying condition applies.
- **REFER:** required evidence, authorization, independence, or normative justification is unresolved; the protected intervention must not proceed under the model.

An emergency temporary hold may be analysed as a distinct, narrowly bounded action. It must not silently become authority for modification or termination.

## 11. Baseline and enhanced model comparison\n\n- **B0 — Delegated-authority baseline:** current scoped grant, principal/target binding, validity interval, delegation ancestry, and execution-time revocation checks.\n- **B1 — Intervention-sensitive model:** B0 plus intervention-class-specific evidence, impact, reversibility, objection-disposition, independent-review, and emergency-pause gates.\n- Apply both models to the same frozen scenario corpus.\n- Define expected outcomes in a separate, reviewable oracle table before examining comparative results. The oracle must not call the implementation under test.\n- The initial implementation uses provisional parameters (including a 30-minute emergency pause ceiling, 60-minute post-action review window, and two declared evidence types/source groups for copying or termination). These are design assumptions for sensitivity analysis, not empirically established thresholds or settled ethical rules. They must be justified, varied, or removed after literature review and external critique.\n\n## 12. Analysis plan

- Produce a source-to-claim matrix and a map of disagreement.
- Compare the framework with at least two plausible alternatives (for example, capability/permission-only authorization and a precautionary escalation approach).
- For each synthetic case, report decision, reasons, missing evidence, counterargument, and any unresolved conflict.
- Map each formal requirement to code, test, or explicit non-implementation.
- Report all cases and all unresolved outcomes; no selective case reporting.
- Report finite-corpus counts and rates only as conformance results for the frozen scenario suite. Do not interpret them as real-world incident probabilities, population rates, statistical evidence, or general effectiveness.

## 13. Threats to validity

- **Construct validity:** welfare-relevant state, moral status, authority, and intervention impact may be contested or difficult to operationalize.
- **Internal validity:** the framework and case outcomes may share assumptions; author-created cases can favour the proposed model.
- **External validity:** synthetic vignettes do not represent real multi-agent deployments or future digital minds.
- **Normative validity:** formal consistency does not establish that the chosen principles are morally correct.
- **Evidence validity:** mechanistic and behavioural indicators may be theory-dependent and non-independent.
- **Review validity:** a single-author scoping review is vulnerable to selection and interpretation bias.
- **Conflict of interest:** system developers, operators, evaluators, and purported representatives may have incentives that affect evidence selection and intervention decisions.

## 14. Ethics and safety

Use synthetic cases and public research only. Do not include employer, customer, personal, or confidential data. Do not test live models for claims about suffering or induce harmful states. Any future experiment involving human participants, sensitive data, or model interventions requires a separate ethics and safety review before execution.

## 15. Deviations and versioning

Record all changes to questions, inclusion criteria, case outcomes, and analysis rules with date, reason, author, and whether the change preceded review of the relevant evidence. Post-analysis changes must be labelled exploratory.

## 16. Completion gate

The proposal can move to a research report only after:
- the search log and screening decisions are complete enough for the stated review type;
- the closest related work is compared directly;
- each material claim is sourced;
- counterarguments are represented fairly;
- the framework and cases are internally consistent;
- an external reader has challenged the central distinctions;
- the implementation, if any, is tested and its boundaries are explicit.
