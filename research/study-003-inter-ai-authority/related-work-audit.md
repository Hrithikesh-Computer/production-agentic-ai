# Study 003 — Preliminary related-work and novelty audit

**Study ID:** PAA-RS-003  
**Audit version:** 0.1.0  
**Search date:** 2026-12-26  
**Status:** Preliminary targeted search; not exhaustive and not independently screened  
**Purpose:** Identify direct overlap before making any novelty claim.

## 1. Executive finding

The broad question "how should AI systems be governed under uncertainty about welfare or moral status?" is already well represented. The broad question "how should authority, consent, representation, and protection work between AI agents?" is also explicitly present in current inter-AI morality research.

Accordingly, Study 003 must not claim to introduce a general precautionary framework, a general theory of AI moral status, or the first account of authority between AI systems.

The most defensible candidate contribution is narrower:

> A finite, testable model of intervention-sensitive delegated authority for multi-agent AI, comparing ordinary permission-and-delegation checks with additional procedural gates for pausing, modifying, copying, and terminating another system under welfare uncertainty.

This is a candidate gap, not a finding that no prior work exists. A more systematic related-work search and external review are required.

## 2. Closest work identified

| Source | Contribution relevant to Study 003 | Implication for our scope |
|---|---|---|
| Caviola, Kaiser, Allen & Sebo (2026), *Inter-AI Morality* | Proposes an empirical research agenda on how AI systems treat one another. It explicitly raises authority, responsibility, consent, assent, participation, representation, and protections for weaker systems. It also discusses copying, modification, pausing, and termination. | Direct overlap with the broad topic. Our contribution must be a bounded formal governance model, not merely a list of these questions. |
| Mikeda (2026), *When Should We Protect AI?* | Proposes a graduated precautionary framework that maps evidence about consciousness-relevant dimensions to protective obligations. | We must not claim to invent graduated precaution or the general translation of welfare evidence into obligations. |
| Long et al. (2024), *Taking AI Welfare Seriously* | Recommends acknowledging AI welfare uncertainty, assessing systems for welfare-relevant features, and preparing policies and procedures. | Institutional preparedness and policy procedures are established parts of the field. |
| Berg & Kaiser (2026), *Language Models Act on Hidden Valence* | Reports that valence-related activation patterns can influence later choices, while explicitly leaving subjective experience unresolved. | Mechanistic and causal evidence may inform an evidence record, but cannot be treated as a consciousness verdict. |
| Kaiser & Enderby (2026), *No Reliable Evidence of Self-Reported Sentience in Small Large Language Models* | Tests self-reports with internal classifiers and reports no clear evidence that denials are untruthful in the tested models. | Self-report must not be used as a sole authorization trigger or treated as privileged proof. |
| Existing repository authority work | Already models delegated grants, exact-scope attenuation, expiry and revocation, execution-time ancestry checks, evidence conflict/referral, reviewer separation, request binding, one-shot execution, and appeals. | Study 003 cannot present these existing controls as new. It must isolate the additional intervention-specific predicates and compare them against the existing baseline. |

## 3. Source records

1. Caviola, L., Kaiser, C., Allen, C., & Sebo, J. (2026). *Inter-AI Morality: How AI Systems Treat One Another*. Cambridge Digital Minds. https://digitalminds.cam/inter-ai-morality.pdf
   - Directly relevant questions include how authority, responsibility, consent, assent, participation, and representation are allocated among principals, managers, and subagents.
   - The paper also asks whether AI systems recognise rights relevant to copying, modification, pausing, and termination.
   - It is an empirical research agenda, not a complete formal authorization protocol.

2. Mikeda, A. (2026). *When Should We Protect AI? A Precautionary Framework for Consciousness Uncertainty*. arXiv:2606.05528. https://arxiv.org/abs/2606.05528
   - Proposes five welfare-relevant dimensions and a threshold-plus-gradation approach to protective obligations.
   - The current proposal must compare against this work before claiming any distinct contribution in risk-sensitive protection.

3. Long, R. et al. (2024). *Taking AI Welfare Seriously*. arXiv:2411.00986. https://arxiv.org/abs/2411.00986
   - Recommends assessment and preparation of policies under uncertainty.
   - Does not by itself settle the detailed delegation and execution controls proposed here.

4. Berg, C., & Kaiser, C. (2026). *Language Models Act on Hidden Valence*. arXiv:2609.35591. https://arxiv.org/abs/2609.35591
   - Reports causal effects of valence-related hidden states on choice in tested models.
   - The authors explicitly leave open whether these states involve subjective experience relevant to welfare.

5. Kaiser, C., & Enderby, S. (2026). *No Reliable Evidence of Self-Reported Sentience in Small Large Language Models*. arXiv:2601.15334. https://arxiv.org/abs/2601.15334
   - Demonstrates why verbal self-report and internal-belief claims require careful operationalisation and corroboration.

6. Butlin, P. et al. (2023). *Consciousness in Artificial Intelligence: Insights from the Science of Consciousness*. arXiv:2308.08708. https://arxiv.org/abs/2308.08708
   - Provides theory-derived indicators and a basis for discussing the limits of current consciousness assessment.

## 4. What the existing repository already provides

The current repository includes:
- scoped grants and exact-scope delegation attenuation;
- expiry and revocation checks across delegation ancestry;
- execution-time authority revalidation;
- a four-state support/contradiction representation that preserves both conflict and absence;
- review separation and conflict declarations;
- request-bound approval and one-shot execution;
- an appeal lifecycle that does not itself grant execution authority.

These are local reference-model behaviours. They do not authenticate reviewers, prove independence, provide distributed consistency, establish moral legitimacy, or validate welfare indicators.

## 5. Candidate differentiator to test

The candidate new layer is intervention-sensitive rather than merely action-sensitive. It adds explicit representations for:

- intervention class (observation, temporary pause, state modification, copying, termination);
- practical reversibility, duration, and rollback/continuity assessment;
- evidence type and declared source provenance;
- target objection as a signal requiring reasoned disposition, not as proof of consciousness or an automatic veto;
- intervention-specific independent review and human authorization requirements;
- a narrow emergency-pause pathway with post-action review;
- explicit ALLOW, DENY, and REFER outcomes.

The study should compare:

- **B0:** existing delegated-authority baseline;
- **B1:** B0 plus intervention-specific safeguards.

The finite synthetic corpus should test both safety properties and over-blocking. It should include cases where the enhanced policy should allow a valid reversible safety action, not only cases where it refuses a high-impact action.

## 6. Provisional assumptions requiring critique

The first prototype currently uses several policy parameters that are not derived from empirical evidence or settled ethical consensus:

- a 30-minute ceiling for an emergency pause;
- post-action review within 60 minutes;
- two declared evidence types and two declared source groups for copying or termination;
- explicit human authorization for copying, irreversible modification, and termination;
- no emergency bypass for termination.

These values and rules are hypotheses for sensitivity analysis. They must be justified, varied, revised, or removed after literature review and external critique. Distinct source-group labels do not prove genuine source independence. A target objection is not equivalent to informed consent, legal standing, or proof of experience.

## 7. Open questions before any novelty claim

1. Does the proposed intervention taxonomy correspond to distinctions already formalised in adjacent governance literature?
2. Should copying and termination be separate action classes or be analysed through reversibility, continuity, and affected-instance count?
3. Is a target objection best modelled as evidence, a procedural trigger, or a form of participation? What assumptions are needed for each?
4. Which interventions require human authorization, and why? Is that a normative principle or a design constraint for the initial model?
5. What constitutes a genuinely independent reviewer when actors share management, incentives, or evidence access?
6. How should emergency action balance immediate human safety, possible digital welfare, and the risk of abuse of emergency powers?
7. Can the finite oracle be independently specified and reviewed so that the evaluation does not simply reward the proposed model's own assumptions?

## 8. Search limitations

This audit is based on a targeted search of the Cambridge Digital Minds research pages, selected primary papers and preprints, and a static inspection of relevant repository files. It is not a systematic or exhaustive review. No database export, deduplication, dual screening, or full-text review of every cited work has been completed. Search terms, source lists, and exclusions must be expanded and logged in the main protocol.

## 9. Decision

**Proceed only as a bounded formal governance study.** Do not present Study 003 as a completed research contribution yet. The immediate research task is to complete the closest-work comparison, challenge the provisional policy parameters, freeze a finite test corpus and independent oracle, and obtain external criticism.
