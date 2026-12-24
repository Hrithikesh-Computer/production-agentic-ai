# Agency, legitimacy, and epistemic limits in delegated AI systems

**Research ID:** PAA-RN-004  
**Version:** 0.2.0  
**Contribution class:** Research note / interdisciplinary synthesis  
**Status:** In progress  
**Scope:** Literature-led conceptual analysis; no empirical study or unified cross-disciplinary theory is claimed.

## 1. Research question

What can political philosophy, neuroscience, psychology, and quantum foundations contribute—within their respective limits—to the design and evaluation of legitimate human oversight and delegated authority in agentic AI systems?

The practical target is narrow: systems that receive bounded authority, make recommendations or take actions, and operate under human or institutional oversight. The note asks how to distinguish (a) formal permission, (b) actual capacity to intervene, (c) justified reliance, and (d) legitimacy of the rules and institutions that allocate authority.

## 2. Why these disciplines belong in one bounded inquiry

Delegated AI systems create several different questions that are often collapsed:

- **Authority:** who is entitled to permit, constrain, delegate, revoke, or review an action?
- **Agency:** who or what initiates an action, controls its execution, and can respond to reasons?
- **Legitimacy:** why should affected people accept the authority or procedure as justified?
- **Epistemic warrant:** what evidence supports a decision, and what uncertainty remains?
- **Effective oversight:** can a responsible person detect, challenge, pause, or prevent an action in practice?

Political philosophy primarily clarifies normative concepts and institutional arrangements. Neuroscience studies mechanisms associated with action, intention, monitoring, and experienced agency. Psychology studies judgment, trust, compliance, fairness, and group influence. Quantum foundations clarifies a technical epistemology of measurement and inference. These are complementary lenses, not interchangeable explanations.

## 3. Political philosophy: authority is not mere capability

The classical and modern literature offers competing accounts of why authority may be justified and where it ends.

| Thinker / work | Useful distinction for system design | Boundary when applied to AI |
|---|---|---|
| Hobbes, *Leviathan* (1651) | Authorization and representation: an agent may act in the name of another under an attributed authority. | A software delegation is not a social covenant and does not settle who bears moral or legal responsibility. |
| Locke, *Second Treatise of Government* (1689) | Entrusted power is limited by its purpose and remains accountable to those whose interests it serves. | A configured policy limit is not equivalent to a legitimate political trust. |
| Rousseau, *The Social Contract* (1762) | Collective self-rule cannot be reduced to an individual's private preference or delegated will. | A product owner or administrator cannot automatically speak for every affected party. |
| Kant, *Groundwork of the Metaphysics of Morals* (1785) | Persons must not be treated merely as instruments; reasons and respect constrain permissible action. | A system's explanation is not itself a moral justification or evidence of respect. |
| Weber, *Economy and Society* (1922) | Legal-rational authority depends on rules, offices, and recognized jurisdiction. | An access-control list models permissions, not the social recognition or justice of an institution. |
| Raz, *The Morality of Freedom* (1986) | The service conception asks whether authority helps subjects better conform to reasons that already apply to them. | Better task performance alone does not prove legitimate authority; the relevant reasons and domain must be established. |
| Arendt, *On Violence* (1970) | Authority, power, persuasion, and coercion should not be treated as synonyms. | A system's ability to enforce an action is not evidence that it has authority to do so. |
| Foucault, *Discipline and Punish* (1975) | Classification, observation, and institutional routines can shape conduct and normalize power. | Logging and monitoring can improve accountability but can also intensify surveillance and asymmetry. |
| Pettit, *Republicanism* (1997) | Freedom as non-domination requires protection from uncontrolled or arbitrary interference. | A nominal override button is inadequate if its use is inaccessible, costly, or subject to retaliation. |
| Wolff, *In Defense of Anarchism* (1970) | A demanding account of individual autonomy challenges presumptions of political obligation. | It is a critical challenge to authority, not a ready-made operational rule for every delegated workflow. |

**Synthesis.** A valid technical grant is necessary for controlled execution, but it is not sufficient for legitimacy. The system must represent the grant's issuer, subject, scope, purpose, duration, delegation path, and revocation state. The institution must separately justify why the issuer may allocate that authority, whose interests are represented, and how affected people can contest it.

This distinction supports four separate records: permission evidence, execution evidence, review evidence, and institutional justification. They should not be compressed into a single boolean such as `approved=true`.

## 4. Neuroscience: mechanisms of action and monitoring, not moral permission

Research on the sense of agency studies how people experience authorship and control over actions and outcomes. Haggard (2017) reviews neural and cognitive mechanisms associated with the sense of agency. Work on medial frontal systems and performance monitoring, including Botvinick et al. (2001) and Ridderinkhof et al. (2004), examines conflict, error, and control adjustment.

These findings are relevant to interface and evaluation design in limited ways:

- **Intention and execution are distinguishable.** A person's prior intention, a system's selected plan, and the action actually executed should be recorded as separate events.
- **Outcome monitoring matters.** Systems should expose action status, errors, unexpected effects, and opportunities to correct course.
- **Experienced control is not actual control.** A person may feel responsible or in control while lacking the technical ability, time, or authority to stop an action.
- **Post-hoc attribution is fallible.** A person's report of authorship or confidence should not be treated as a complete audit trail.

Neuroscience does **not** establish whether a delegation is morally legitimate, whether an agent deserves responsibility, or whether free will has been solved. Neural correlates of action preparation cannot be converted directly into access-control rules or legal conclusions. The design implication is to measure perceived agency separately from observable intervention capability and successful control.

## 5. Psychology: trust, compliance, fairness, and organizational conditions

Psychology provides constructs for studying how people rely on automated recommendations and how procedures are experienced.

- **Trust in automation.** Lee and See (2004) distinguish trust from simple system reliability and argue for designing reliance appropriate to system capabilities and context. The target is calibrated reliance, not maximum trust.
- **Automation misuse and disuse.** Parasuraman and Riley (1997) describe inappropriate use, overreliance, and underuse of automation. An approval rate alone cannot distinguish good judgment from automation bias.
- **Procedural justice.** Tyler (2006) and Colquitt (2001) provide influential accounts and measurement work concerning perceived fairness, voice, neutrality, respect, and trustworthy treatment. These constructs are context-sensitive and do not replace legal or moral analysis.
- **Social influence.** Kelman (1958) distinguishes compliance, identification, and internalization. Agreement with an AI recommendation may reflect incentives, authority pressure, or genuine acceptance; the observable choice alone does not reveal which.
- **Cognitive control.** Conflict and error-monitoring research suggests that review systems should make discrepancies and correction paths salient rather than burying them in long explanations.

Organizational conditions matter as much as interface affordances. A reviewer may have a reject button but lack time, expertise, evidence access, independence, or protection when exercising it. Affected parties may have no route to challenge the rules or categories used by the system. Oversight should therefore be evaluated at three levels:

1. **Interface:** what evidence, uncertainty, controls, and status information are available?
2. **Organization:** can the reviewer use those controls with sufficient time, authority, competence, and independence?
3. **Institution:** can affected parties question the rules, obtain reasons, appeal, and seek remedy?

The 2024–2026 literature matrix linked from the research index adds recent work on automation bias, procedural fairness, public engagement, trust calibration, and AI auditing. Those reviews and studies are evidence leads; their methods, populations, and limits must be inspected before stronger claims are made.

## 6. Quantum foundations: an epistemic boundary case only

Quantum theory provides a precise account of how physical systems, measurement arrangements, and probability assignments relate. The measurement problem and interpretations of quantum mechanics raise foundational questions about what a theory says about observed outcomes. Bohr's complementarity and later work such as QBism (Fuchs, Mermin, and Schack, 2014) illustrate that measurement and the status of probabilities are active interpretive topics.

For this project, the legitimate connection is methodological:

- distinguish a system's internal state estimate from an observed measurement;
- record the measurement procedure, evidence provenance, and uncertainty;
- avoid claiming more about an unobserved state than the measurement supports;
- make clear which statements are model outputs, observations, assumptions, or interpretations.

This is an analogy about disciplined inference, not a causal transfer from quantum physics to human cognition or AI architecture. Quantum indeterminacy does not demonstrate human free will, consciousness, moral agency, or an agent's autonomy. No quantum mechanism is proposed for oversight, delegation, or decision-making. Quantum foundations is included as a boundary case that helps prevent careless use of the word *observer*.

## 7. Cross-disciplinary synthesis: four layers that must remain distinct

| Layer | Core question | Evidence appropriate to the layer | Example system control |
|---|---|---|---|
| Normative authority | Who may authorize this action, and why? | Legal mandate, institutional rule, justified delegation, documented scope | Issuer, jurisdiction, purpose, scope, expiry, revocation |
| Empirical agency and control | Who can initiate, interrupt, or correct the action in practice? | Event logs, intervention success, error recovery, user studies | Pause/revoke gate, bounded execution, action receipts |
| Psychological legitimacy and reliance | Do people understand, trust, challenge, and experience the process as fair? | Validated measures, task performance, interviews, reliance calibration | Evidence access, contestation, explanation, escalation |
| Epistemic warrant | What is known, inferred, uncertain, or missing? | Provenance, source independence, uncertainty, measurement method | Claim-to-source lineage, contradiction handling, uncertainty display |

A design can perform well on one layer and fail on another. For example, an authorization check may be technically correct while the institution lacks a legitimate mandate. A reviewer may report high confidence while failing to detect an incorrect action. A well-calibrated model may still use an unjust decision rule. A transparent explanation may still be unsupported by independent evidence.

## 8. Propositions for agentic-system research

These are research propositions, not established findings.

- **P1 — Permission is not legitimacy:** technically valid authorization will not, by itself, establish that the authorizing institution has a justified mandate.
- **P2 — Perceived agency is not effective control:** self-reported control will imperfectly predict whether a person can successfully pause, modify, or revoke an action.
- **P3 — Evidence access supports verification only when usable:** adding provenance may improve detection when reviewers have sufficient time, competence, and task-relevant presentation.
- **P4 — Trust should be calibrated:** appropriate reliance should track system competence and uncertainty more closely than generalized trust ratings.
- **P5 — Contestability is organizational:** the presence of an appeal interface will not ensure meaningful contestation when review is costly, non-independent, or unable to change outcomes.
- **P6 — Shared-source endorsements are not independent corroboration:** repeated agent agreement should not increase evidential weight when outputs derive from the same underlying source.
- **P7 — Observation requires provenance:** an output should distinguish direct observation, measurement, inference, model-generated interpretation, and missing evidence.
- **P8 — Oversight has multiple levels:** interface, organizational, and institutional controls will explain different failure modes and should be measured separately.

## 9. Candidate evaluations and falsifiable hypotheses

The existing [meaningful oversight experiment protocol](experiment-protocol-meaningful-oversight.md) defines a synthetic C0/C1/C2 comparison. This note narrows the interdisciplinary contribution to measurable tests:

| Evaluation | Candidate hypothesis | Primary measure | Important validity threat |
|---|---|---|---|
| Perceived vs effective control | Self-reported agency will not perfectly predict successful intervention. | Correlation and calibration between agency ratings and pause/revoke success | Task familiarity may inflate both measures. |
| Evidence provenance | Independent source provenance will improve detection of duplicated-source endorsements. | Correct identification of independent vs shared evidence | Participants may learn superficial cues. |
| Trust calibration | Reliance will be better when confidence/uncertainty cues track measured error rates. | Appropriate acceptance and rejection by correctness stratum | Artificial uncertainty cues may not transfer to real workflows. |
| Contestability | A usable challenge path will increase justified challenges without indiscriminately rejecting valid actions. | Challenge quality, false rejection, remedy completion | A synthetic task cannot reproduce institutional power. |
| Procedural fairness | Voice, neutral review, reason-giving, and remedy will affect perceived procedural fairness differently. | Pre-specified validated or transparently exploratory scales | Scale validity may vary across language and culture. |
| Organizational oversight | Time, authority, and independence constraints will predict intervention failure beyond interface design. | Intervention success under randomized constraint conditions | Artificial constraints may not represent actual organizations. |

Before any human study: complete the literature review protocol, validate scenario ground truth, choose instruments with licensing checks, conduct power analysis, obtain required ethics review, preregister the design, and define data minimization and withdrawal procedures. No study is represented as executed or approved.

## 10. Engineering implications for the reference architecture

1. Bind approval to an exact action request, evidence snapshot, policy version, and expiry.
2. Revalidate authority immediately before execution; do not rely on stale approval tickets.
3. Preserve issuer, delegate, delegation chain, scope attenuation, revocation, and decision rationale.
4. Make pause, reject, modify, revoke, and escalation real state transitions—not decorative interface affordances.
5. Record who could intervene, who did intervene, and whether the intervention took effect.
6. Separate correctness, authorization, legitimacy, and uncertainty in status and audit records.
7. Preserve source lineage and identify correlated or duplicated evidence.
8. Provide contestability and reasoned remedy without treating an appeal decision as automatic execution authority.
9. State limitations: local in-process controls do not establish durable, distributed, legal, or institutional guarantees.

These implications are consistent with the repository's existing authority, execution-boundary, contestability, and meaningful-oversight artifacts. They are design recommendations, not proof that the current reference implementation satisfies every requirement.

## 11. Evidence boundaries and threats to interpretation

- Philosophical arguments clarify concepts and normative disagreements; they do not produce a single consensus theory of legitimate AI authority.
- Neuroscience findings about action preparation, monitoring, and experienced agency do not settle moral responsibility or metaphysical free will.
- Psychological findings are sensitive to task, population, culture, incentives, expertise, and organizational context.
- Systematic and scoping reviews inherit the search strategies, inclusion criteria, and heterogeneity of their source studies.
- Quantum interpretations are contested; no one interpretation is treated here as a settled account of consciousness or observation.
- Cross-disciplinary vocabulary can create false equivalence. *Agency*, *authority*, *control*, *trust*, *legitimacy*, and *observation* must retain their domain-specific definitions.
- Synthetic experiments can test bounded mechanisms but cannot establish institutional legitimacy or production generalizability.

## 12. Conclusion

A reliable delegated system needs more than a permission check and a human approval event. It needs bounded and revocable authority, evidence that can be inspected, effective intervention paths, calibrated reliance, and institutions that can justify and contest the allocation of power. The disciplines considered here illuminate different parts of that problem; none can substitute for the others.

The immediate research priority is not to claim a unified theory. It is to operationalize the distinctions, conduct a transparent literature review, and test narrow hypotheses under declared conditions.

## References and further reading

### Political philosophy
- Arendt, H. (1970). *On Violence*. Harcourt, Brace & World.
- Foucault, M. (1975). *Discipline and Punish: The Birth of the Prison*. Gallimard; English translation, 1977.
- Hobbes, T. (1651). *Leviathan*.
- Kant, I. (1785). *Groundwork of the Metaphysics of Morals*.
- Locke, J. (1689). *Two Treatises of Government*.
- Pettit, P. (1997). *Republicanism: A Theory of Freedom and Government*. Oxford University Press.
- Raz, J. (1986). *The Morality of Freedom*. Oxford University Press.
- Rousseau, J.-J. (1762). *The Social Contract*.
- Weber, M. (1922). *Economy and Society*.
- Wolff, R. P. (1970). *In Defense of Anarchism*. Harper & Row.

### Neuroscience and cognitive control
- Botvinick, M. M., Braver, T. S., Barch, D. M., Carter, C. S., & Cohen, J. D. (2001). Conflict monitoring and cognitive control. *Psychological Review, 108*(3), 624–652. https://doi.org/10.1037/0033-295X.108.3.624
- Haggard, P. (2017). Sense of agency in the human brain. *Nature Reviews Neuroscience, 18*, 196–207. https://doi.org/10.1038/nrn.2017.14
- Ridderinkhof, K. R., van den Wildenberg, W. P. M., Segalowitz, S. J., & Carter, C. S. (2004). Neurocognitive mechanisms of cognitive control: The role of prefrontal cortex in action selection, response inhibition, performance monitoring, and reward-based learning. *Brain and Cognition, 56*(2), 129–140. https://doi.org/10.1016/j.bandc.2004.09.016

### Psychology, trust, and procedural justice
- Colquitt, J. A. (2001). On the dimensionality of organizational justice: A construct validation of a measure. *Journal of Applied Psychology, 86*(3), 386–400. https://doi.org/10.1037/0021-9010.86.3.386
- Kelman, H. C. (1958). Compliance, identification, and internalization: Three processes of attitude change. *Journal of Conflict Resolution, 2*(1), 51–60. https://doi.org/10.1177/002200275800200106
- Lee, J. D., & See, K. A. (2004). Trust in automation: Designing for appropriate reliance. *Human Factors, 46*(1), 50–80. https://doi.org/10.1518/hfes.46.1.50_30392
- Parasuraman, R., & Riley, V. (1997). Humans and automation: Use, misuse, disuse, abuse. *Human Factors, 39*(2), 230–253. https://doi.org/10.1518/001872097778543886
- Tyler, T. R. (2006). *Why People Obey the Law* (2nd ed.). Princeton University Press.

### Quantum foundations and measurement
- Bohr, N. (1928). The quantum postulate and the recent development of atomic theory. *Nature, 121*, 580–590. https://doi.org/10.1038/121580a0
- Fuchs, C. A., Mermin, N. D., & Schack, R. (2014). An introduction to QBism with an application to the locality of quantum mechanics. *American Journal of Physics, 82*(8), 749–754. https://doi.org/10.1119/1.4874855

### Recent human–AI oversight literature
- Decker, M. C., Wegner, L., & Leicht-Scholten, C. (2024 online; 2025 issue). Procedural fairness in algorithmic decision-making: The role of public engagement. *Ethics and Information Technology*. https://doi.org/10.1007/s10676-024-09811-4
- Dharanikota, H., et al. (2024 online). Debiasing judgements using a distributed cognition approach: A scoping review of technological strategies. *Human Factors*. https://doi.org/10.1177/00187208241292897
- Romeo, G., & Conti, D. (2025 online; 2026 issue). Exploring automation bias in human–AI collaboration: A review and implications for explainable AI. *AI & Society*. https://doi.org/10.1007/s00146-025-02422-7
- Ruschemeier, H., & Hondrich, L. J. (2024). Automation bias in public administration: An interdisciplinary perspective from law and psychology. *Government Information Quarterly, 41*(3), 101953. https://doi.org/10.1016/j.giq.2024.101953
- Sebastian, G., Ravy, D. K., & Sahadevan, J. (2026). Is a human in the loop all you need? A systematic review of trust, oversight, and accountability in AI-assisted decision making. *Acta Psychologica, 271*, 108146. https://doi.org/10.1016/j.actpsy.2026.108146

**Citation note:** Bibliographic records are research leads and must be checked against publisher landing pages and full texts before submission. Publication-year conventions can differ between online-first and issue publication. The 2026 review's full methods, supplementary study table, and conflict disclosures require direct appraisal before relying on its detailed findings.
