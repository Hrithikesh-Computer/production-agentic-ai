# Agency, legitimacy, and epistemic limits in delegated agentic systems

> **Research ID:** PAA-RN-003  
> **Version:** 0.1.0  
> **Status:** Research note / programme proposal  
> **Contribution class:** Literature synthesis and position paper scaffold  
> **Last updated:** 2026-12-22  
> **Evidence level:** L0 — conceptual; no human-subject experiment or cross-disciplinary validation is reported.

## Decision summary

Reliable delegated action requires more than a valid permission check. A human may formally approve an action while lacking meaningful control, understanding, or a fair opportunity to contest it. Philosophy clarifies the normative question of whether authority is justified; neuroscience studies mechanisms associated with agency and cognitive control; psychology investigates trust, legitimacy, and followership; and quantum foundations sharpen questions about measurement and the limits of inference. These disciplines are related by questions, not by a single shared mechanism. This note proposes a bounded research agenda for testing human oversight and authority properties in agentic AI workflows. It does not claim that neuroscience proves or disproves free will, that psychological acceptance establishes moral legitimacy, or that quantum mechanics explains consciousness or AI agency.

## 1. Problem and research question

Agentic AI systems can propose, sequence, delegate, and execute actions under human- or institution-defined constraints. Existing engineering controls can represent grants, approval states, revocation, evidence records, and execution-time checks. Those controls do not by themselves establish that the person approving an action understood it, that affected parties could challenge it, that the institution's rules are justified, or that the evidence presented was adequate.

**Primary research question (RQ):** What observable conditions distinguish procedurally valid delegation from meaningful, contestable human oversight in agentic AI workflows?

Subquestions:

- **RQ1 — Agency:** How does a human's perceived control relate to their actual ability to understand, interrupt, modify, or reverse an agentic action?
- **RQ2 — Cognitive control:** Which interface and workflow conditions help reviewers notice conflicts between an agent's recommendation, policy, and available evidence?
- **RQ3 — Psychological legitimacy:** How do voice, neutrality, explanation, respectful treatment, and trust affect acceptance of automated decisions and willingness to challenge them?
- **RQ4 — Epistemic limits:** What can an oversight process legitimately infer from incomplete, filtered, conflicting, or context-dependent observations?
- **RQ5 — Accountability:** How should responsibility be represented when authority and action are distributed across requester, agent, reviewer, administrator, platform, and affected party?

The primary unit of analysis is an agentic workflow with a consequential action and a human oversight boundary. This is not a general theory of consciousness, political obligation, or quantum reality.

## 2. Definitions and disciplinary boundaries

The following distinctions are mandatory throughout this programme.

| Term | Working definition | What it must not be confused with |
|---|---|---|
| Power | Capacity to shape another actor's options or behaviour | A justified right to direct them |
| De facto authority | An actor or institution is treated as authoritative in practice | Normative legitimacy |
| Normative authority | A justified right or standing to issue directives | Mere compliance or popularity |
| Perceived legitimacy | People believe an authority or procedure is appropriate | Proof that it is morally justified |
| Agency (neuroscience / psychology) | A person's experience and/or capacity to control action and outcomes; specify which sense is meant | A complete philosophical account of free will |
| Cognitive control | Processes that regulate behaviour in light of goals, conflict, or task demands | A guarantee of rationality or moral judgment |
| Observation (quantum foundations) | A physical measurement interaction described within a quantum formalism | A conscious human looking at something |
| Evidence state | Information available to a specified decision process | The totality of reality or proof of truth |

Four claim classes must remain separate:

1. **Normative claims:** what an authority is entitled to do, and why.
2. **Psychological claims:** what people believe, feel, accept, or do under specified conditions.
3. **Neuroscientific claims:** what measured neural or behavioural processes correlate with or contribute to specified capacities.
4. **Physical / formal claims:** what follows from a physical theory or mathematical model under its assumptions.

A result in one class does not automatically establish a claim in another. In particular, voluntary compliance is not moral justification; a neural correlate is not a complete theory of responsibility; and quantum indeterminacy is not evidence of human free will.

## 3. Philosophical foundation: who may direct whom, and why?

The philosophical work remains the normative spine of the research programme.

| Thinker / tradition | Core contribution | Authority problem for agentic systems |
|---|---|---|
| Thomas Hobbes | Political authority as a response to insecurity and disorder | Can a system created for coordination acquire excessive or unchecked power? |
| John Locke | Consent, limited government, and the conditions of political trust | Can delegated permission be bounded, reviewed, and withdrawn? |
| Jean-Jacques Rousseau | Collective self-rule and the general will | When can a collective decision bind dissenting or affected parties? |
| Immanuel Kant | Autonomy, duties, and treating persons as ends | Does automation turn human approval into mere rubber-stamping? |
| Max Weber | Traditional, charismatic, and legal-rational forms of legitimate domination | Is acceptance of a system being mistaken for normative justification? |
| Joseph Raz | Service conception: authority is justified when following it helps subjects better conform to reasons that already apply to them | Does the agent improve decision-making, or merely displace judgment? |
| Hannah Arendt | Power, action, plurality, responsibility, and the fragility of public authority | Can recorded approval substitute for meaningful participation and shared accountability? |
| Michel Foucault | Power/knowledge and the role of classification, visibility, and institutional practices | Who controls which evidence is collected, filtered, ranked, and made visible? |
| Philip Pettit | Freedom as non-domination; arbitrary capacity to interfere matters even when unused | Can a benevolent platform still dominate users if its discretion is uncontrolled? |
| Robert Paul Wolff | The tension between individual autonomy and political authority | When does obedience conflict with the person's duty to judge? |

These traditions disagree. They should not be presented as one consensus theory. The programme should preserve the distinction between descriptive legitimacy (why people accept authority) and normative legitimacy (whether authority is justified) (Stanford Encyclopedia of Philosophy [SEP], “Authority”; “Political Legitimacy”).

### 3.1 Authority paradoxes to retain

- **Autonomy paradox:** following a directive may coordinate action while reducing independent judgment.
- **Authorization paradox:** an authority may define the procedure by which its own authority is authorized.
- **Accountability paradox:** every participant may point to another participant's instruction.
- **Oversight paradox:** the actor being overseen may control the reviewer, evidence, or audit channel.
- **Gatekeeper paradox:** an authority may decide which evidence is eligible to challenge its own decision.
- **Emergency paradox:** exceptions intended to preserve a system may become a route around its constraints.
- **Legitimacy paradox:** an institution may be widely obeyed while its rules remain unjustified.
- **Non-domination paradox:** unused discretionary power can still constrain those subject to it.

These are philosophical tensions, not necessarily formal logical contradictions. Each must be translated into explicit assumptions and counterexamples before being treated as a formal property.

## 4. Neuroscience: agency, monitoring, and cognitive control

Neuroscience contributes evidence about mechanisms associated with action control and monitoring. It does not settle the metaphysics of free will or determine who deserves political authority.

### 4.1 Sense of agency

The sense of agency is the subjective experience of controlling one's actions and their effects. Research reviews describe prospective and retrospective contributions to this experience, including comparisons between predicted and observed action outcomes (Haggard, 2017). Human–machine interaction research makes the topic directly relevant to shared control between people and automated systems (Wen & Imamizu, 2022).

For agentic AI, distinguish at least three variables:

- **Perceived agency:** the degree to which a reviewer feels they caused or controlled the outcome.
- **Effective control:** the actions the reviewer can actually perform, including inspect, pause, reject, modify, revoke, and reverse.
- **Attributable control:** whether the system's records identify which actor made each consequential choice and under what authority.

These variables may diverge. A polished interface can create a strong impression of control even when the reviewer cannot inspect the evidence or stop execution. Conversely, a person may have a meaningful veto without experiencing themselves as the primary author of the action.

### 4.2 Conflict monitoring and cognitive control

Conflict-monitoring research proposes that control processes can detect competing response tendencies or information-processing conflict and signal a need for additional control (Botvinick et al., 2001). Goal maintenance and cognitive control have also been theorized in relation to prefrontal function (Miller & Cohen, 2001). These are influential models, not complete or uncontested descriptions of cognition. The programme must not reduce a complex neural system to a single brain region or imply that a particular interface feature directly maps to one neural mechanism.

A bounded design implication is to test whether reviewers detect deliberately introduced discrepancies, such as:

- a recommendation that conflicts with the active policy;
- an approval request whose evidence contradicts the proposed action;
- a delegated grant whose scope differs from the requested operation;
- an agent summary that omits a material objection;
- a time-sensitive action whose authority has been revoked.

The system-level outcome is detection and appropriate handling of conflict, not a claim about a reviewer's brain activity.

### 4.3 Candidate hypotheses

- **H-N1:** Review interfaces that expose the proposed action, relevant evidence, policy basis, and unresolved conflicts will improve detection of seeded material discrepancies compared with summary-only review.
- **H-N2:** A visible and tested pause/reject/revoke path will improve effective control over consequential actions compared with approval-only interfaces.
- **H-N3:** Perceived control and effective control will not be interchangeable measures; they may diverge under some interface conditions.

These hypotheses require human-subject study design, preregistration, ethics review where applicable, validated measures, and appropriate sampling. They are not established findings in this repository.

## 5. Psychology: trust, legitimacy, conformity, and followership

Psychology examines how people respond to authorities and procedures. It can inform interface and governance design, but acceptance must not be used as a proxy for moral legitimacy.

### 5.1 Procedural justice and legitimacy

Research on procedural justice examines how people evaluate decision-making processes, including opportunities for participation, neutrality, trust in authorities' motives, and respectful treatment (Tyler, 2006; Tyler, 2000). Work on legitimacy distinguishes voluntary deference from compliance driven primarily by reward or punishment, and identifies both instrumental and relational dimensions (Tyler, 1997, 2006).

For agentic workflows, this motivates separate measures of:

- perceived procedural fairness;
- perceived competence and reliability;
- willingness to accept a decision;
- willingness and ability to challenge a decision;
- understanding of the grounds for the decision;
- trust calibration after correct and incorrect recommendations.

A high acceptance rate is ambiguous. It could reflect justified trust, convenience, social pressure, lack of alternatives, or automation bias. Acceptance alone is not a success metric.

### 5.2 Obedience and social identity

Milgram's work is historically important, but the simple explanation that people blindly surrender responsibility to authority is contested. Burger's (2009) partial replication stopped at an ethically selected point and should not be described as a full replication of the original procedure. Social-identity interpretations emphasize identification with leaders, groups, and perceived missions as possible contributors to followership (Reicher et al., 2012). The programme should represent obedience, conformity, compliance, trust, and identification as related but distinct constructs.

For agentic AI, a team of agents or reviewers agreeing with one another may create social proof without independent verification. Multiple endorsements should not be treated as independent evidence unless their information sources and decision processes are genuinely independent.

### 5.3 Candidate hypotheses

- **H-P1:** Explanations that include contestable evidence and an accessible challenge route will increase users' ability to identify and dispute incorrect decisions, even if they do not increase raw acceptance.
- **H-P2:** Repeated agreement among agents that share the same source material will produce less independent corroboration than agreement among agents with demonstrably independent evidence.
- **H-P3:** Perceived procedural fairness and perceived decision accuracy will be empirically distinguishable; a fair process can still produce an incorrect result, and an accurate result can be reached through an unfair process.

Human-subject experiments must not manipulate consequential real-world access or expose participants to coercive authority conditions. Use low-risk, synthetic decision tasks and clear consent.

## 6. Quantum foundations: measurement, contextuality, and epistemic discipline

Quantum physics is included as a carefully bounded study of physical measurement and the limits of classical assumptions about properties and observation. It is not included as a proposed mechanism for human decision-making or agentic AI.

### 6.1 Measurement problem and decoherence

Quantum measurement raises foundational questions about how the formalism relates system states, measurement interactions, and definite observed outcomes (SEP, “Philosophical Issues in Quantum Theory”). Decoherence explains important aspects of the suppression of observable interference through interaction with an environment, but decoherence alone does not resolve every version of the measurement problem (SEP, “The Role of Decoherence in Quantum Mechanics”).

The relevant methodological lesson is modest: distinguish a formal description, the measurement procedure, the recorded outcome, and the interpretation placed on that outcome. This is a discipline of inference, not a claim that software logs are quantum measurements.

### 6.2 Contextuality

Quantum contextuality concerns the incompatibility of quantum predictions with certain non-contextual hidden-variable models: in relevant settings, measurement outcomes cannot be treated as if they were all revealing pre-existing values independent of the compatible measurement context (Budroni et al., 2022).

This is a precise result within quantum foundations. It must not be casually transferred to ordinary social or software contexts. A human reviewer's answer changing when evidence or question framing changes is not, by itself, quantum contextuality.

### 6.3 Permitted connection to this programme

Quantum foundations can serve as a contrast case for epistemic humility:

- define what is measured and under which procedure;
- distinguish observations from interpretations;
- state the assumptions under which an inference follows;
- do not assume that a measurement record exhausts the underlying phenomenon;
- preserve uncertainty where the theory or evidence does not determine a unique conclusion.

The software analogue is methodological only: an audit record captures what the system recorded, not necessarily everything that happened or everything that mattered.

### 6.4 Explicit non-claims

This programme does not claim that:

- quantum randomness proves free will;
- consciousness causes quantum collapse;
- entanglement demonstrates interpersonal or agent-to-agent mental connection;
- quantum mechanics explains trust, authority, or social conformity;
- a quantum-inspired algorithm is required for reliable agentic AI oversight.

No quantum code or runtime component is proposed.

## 7. Cross-disciplinary synthesis

The disciplines answer different questions about the same workflow boundary.

| Perspective | Primary object | Question for an agentic workflow | Evidence type |
|---|---|---|---|
| Philosophy | Justification, duties, rights, legitimacy | Does this authority deserve to direct the action? | Argument and conceptual analysis |
| Neuroscience | Neural and cognitive mechanisms | What processes contribute to agency and conflict monitoring? | Neural and behavioural measurements |
| Psychology | Beliefs, attitudes, social behaviour | Why does a person trust, accept, resist, or challenge the decision? | Controlled behavioural and social studies |
| Quantum foundations | Physical measurement and formal inference | What follows from a measurement under a specified physical theory? | Mathematical theory and physical experiment |
| Computer science | Specified system behaviour | Does the implementation enforce its declared constraints? | Formal analysis, tests, and software experiments |

The integration point is not a unified causal theory. It is a layered evaluation model:

1. **Normative legitimacy:** define who is entitled to authorize which class of action and why.
2. **Procedural integrity:** record scope, evidence, review, conflicts, delegation, and revocation.
3. **Human agency:** measure understanding, effective intervention, and perceived control separately.
4. **Social legitimacy:** measure fairness, trust calibration, acceptance, and contestability separately.
5. **Epistemic integrity:** expose source provenance, missing evidence, conflicting observations, and inference limits.
6. **Technical conformance:** test whether the software enforces the declared rules at proposal, approval, and execution time.
7. **Accountability:** preserve an attributable chain of decisions and an effective route to challenge and remedy.

## 8. Connection to existing repository artifacts

This note is research context, not a replacement for the existing engineering work.

| Existing artifact | Relevant connection | What it does not establish |
|---|---|---|
| Study 001 — authority freshness and aggregate constraints | Whether current-state rechecks and aggregate constraints behave as specified in a finite model | Human agency, legitimacy, or production security |
| Study 002 — institutional authority controls | Delegation attenuation, evidence visibility, reviewer separation, and ancestry checks | Political legitimacy or actual institutional independence |
| `institutional_authority.py` | A local deterministic contract model for grants, evidence states, reviews, and execution checks | Authenticated identity, tamper-proof records, or human reviewer quality |
| Four-pillar reference | A bounded local workflow with approval and execution-time authority rechecks | Live deployment or meaningful human oversight in practice |

The current four-valued evidence representation is a statement about evidence supplied to the model, not a claim that reality itself has four truth values. In particular, a support-only state is not proof of truth. The current local evaluator's allow result for support-only evidence is a narrow gate outcome and must not be described as epistemic certainty.

The existing two-actor policy-change check establishes only that two distinct identity strings were supplied. It does not establish organizational independence, absence of collusion, or legitimacy. A reviewer field saying evidence was accessed does not prove careful reading or comprehension. These remain explicit model boundaries.

## 9. Proposed experimental programme

Do not add more runtime modules until the constructs and measurement plan are validated. Start with a synthetic, low-risk human–AI decision task.

### 9.1 Experimental conditions

Compare three workflow conditions:

- **C0 — Summary-only approval:** reviewer receives an agent recommendation and a minimal approve/reject control.
- **C1 — Evidence-visible review:** reviewer receives the recommendation, source evidence, policy basis, conflicts, and provenance.
- **C2 — Contestable review:** C1 plus an effective pause, reject, request-more-evidence, escalation, and post-decision challenge path.

Conditions are proposed, not implemented or tested. The study must avoid assuming C2 is always superior; additional controls may increase cognitive load, delay valid actions, or create excessive referrals.

### 9.2 Synthetic scenarios

- A valid recommendation with complete and consistent evidence.
- An incorrect recommendation with a clear contradictory source.
- A recommendation based on an incomplete evidence set.
- A material item omitted from an agent-generated summary.
- A reviewer and requester with a declared conflict.
- A delegated grant revoked before execution.
- Multiple agents agreeing while sharing the same underlying source.
- An urgent request that attempts to bypass the ordinary review path.

### 9.3 Candidate outcomes

- material discrepancy detection rate;
- false acceptance rate for incorrect recommendations;
- valid-action rejection rate;
- time to identify a missing or contradictory source;
- reviewer comprehension of action, scope, and consequences;
- effective intervention rate before execution;
- perceived agency and perceived procedural fairness;
- willingness and ability to challenge an incorrect decision;
- trust calibration across correct and incorrect recommendations;
- successful enforcement of revocation at execution time.

Report raw counts, denominators, uncertainty, exclusions, and negative results. Do not combine all outcomes into a single opaque trust or legitimacy score.

### 9.4 Validity threats

- **Construct validity:** perceived agency, actual control, trust, fairness, and legitimacy are distinct constructs; proxy measures may not capture them.
- **Internal validity:** participants may learn scenarios, infer study intent, or behave differently because they know they are being observed.
- **External validity:** low-risk synthetic tasks do not establish behaviour in high-stakes workplaces or production systems.
- **Cultural validity:** authority, fairness, and willingness to challenge may vary across institutions and cultural settings.
- **Measurement validity:** self-report can diverge from observed intervention behaviour.
- **Researcher degrees of freedom:** post-hoc scenario selection, outcome changes, and exclusions can bias conclusions.
- **Ethics:** obtain appropriate review and consent before human-subject research; do not use employer, customer, or personal data.

## 10. Research sequence and publication gates

| Stage | Deliverable | Gate |
|---|---|---|
| A | Verified interdisciplinary literature map | Primary sources, disagreements, and limits documented |
| B | Construct and terminology specification | Agency, control, legitimacy, trust, evidence, and authority operationally separated |
| C | Falsifiable protocol and preregistration | Hypotheses, scenarios, measures, exclusions, and analysis frozen |
| D | Synthetic workflow prototype | Reproducible behaviour and test oracle reviewed |
| E | Low-risk human-subject pilot, if approved | Ethics, consent, validated instruments, and recruitment plan approved |
| F | Empirical report | Raw observations, uncertainty, deviations, negative results, and clean reproduction preserved |

The programme should proceed only when the previous stage is sufficiently complete. A literature synthesis is not an empirical finding. A simulator is not a human-subject study. A passing test is not evidence of moral legitimacy.

## 11. Limitations and conclusion

This note proposes a disciplined connection among philosophical authority, human agency, social legitimacy, and epistemic limits. A broad review of 138 human–automation experiments also indicates that task context, performance expectations, and the distribution of decision authority matter when people interact with automated agents (Chugunova & Sele, 2022). The strongest immediate research opportunity is to test whether human oversight interfaces provide effective control and contestability rather than merely collecting approval events. Neuroscience can inform constructs and measures of agency and cognitive control; psychology can inform measures of legitimacy, trust, and followership; philosophy can clarify what counts as justified authority; and quantum foundations can remind researchers to distinguish formal models, measurement procedures, observations, and interpretations.

The quantum workstream is deliberately peripheral to the engineering programme. Its value here is conceptual discipline, not a mechanism or implementation pattern. The central engineering question remains whether an agentic workflow can make its authority, evidence, decisions, and remedies inspectable while preserving meaningful human control.

## References

### Philosophy

- [Stanford Encyclopedia of Philosophy — Political Authority](https://plato.stanford.edu/entries/authority/) — normative authority, de facto authority, and the right to rule.
- [Stanford Encyclopedia of Philosophy — Hobbes's Moral and Political Philosophy](https://plato.stanford.edu/entries/hobbes-moral/) — sovereignty, authorization, and political obligation.
- [Stanford Encyclopedia of Philosophy — Locke's Political Philosophy](https://plato.stanford.edu/entries/locke-political/) — consent, limited government, and resistance.
- [Stanford Encyclopedia of Philosophy — Rousseau](https://plato.stanford.edu/entries/rousseau/) — general will and collective self-rule.
- [Stanford Encyclopedia of Philosophy — Kant's Social and Political Philosophy](https://plato.stanford.edu/entries/kant-social-political/) — autonomy, right, and public authority.
- [Stanford Encyclopedia of Philosophy — Max Weber](https://plato.stanford.edu/entries/weber/) — social action, domination, and legitimacy.
- [Stanford Encyclopedia of Philosophy — Joseph Raz](https://plato.stanford.edu/entries/raz/) — practical authority and the service conception.
- [Stanford Encyclopedia of Philosophy — Hannah Arendt](https://plato.stanford.edu/entries/arendt/) — power, action, plurality, and responsibility.
- [Stanford Encyclopedia of Philosophy — Michel Foucault](https://plato.stanford.edu/entries/foucault/) — power, knowledge, discipline, and governmentality.
- [Stanford Encyclopedia of Philosophy — Republicanism](https://plato.stanford.edu/entries/republicanism/) — freedom as non-domination.
- [Robert Paul Wolff, In Defense of Anarchism](https://www.ucpress.edu/books/in-defense-of-anarchism/paper) — autonomy and political authority.

### Neuroscience and human–machine agency

- [Haggard (2017), Sense of agency in the human brain, Nature Reviews Neuroscience](https://doi.org/10.1038/nrn.2017.14) — review of neural and cognitive accounts of the sense of agency.
- [Wen and Imamizu (2022), The sense of agency in perception, behaviour and human–machine interactions, Nature Reviews Psychology](https://doi.org/10.1038/s44159-022-00030-6) — agency in human–machine interaction and joint control.
- [Botvinick et al. (2001), Conflict monitoring and cognitive control, Psychological Review](https://doi.org/10.1037/0033-295X.108.3.624) — influential conflict-monitoring account and computational model.
- [Miller and Cohen (2001), An integrative theory of prefrontal cortex function, Annual Review of Neuroscience](https://doi.org/10.1146/annurev.neuro.24.1.167) — goal maintenance and cognitive control.

### Psychology and legitimacy

- [Tyler (2006), Psychological Perspectives on Legitimacy and Legitimation, Annual Review of Psychology](https://doi.org/10.1146/annurev.psych.57.102904.190038) — psychological legitimacy, voluntary deference, and procedural justice.
- [Tyler (1997), The Psychology of Legitimacy: A Relational Perspective on Voluntary Deference to Authorities](https://doi.org/10.1207/s15327957pspr0104_4) — instrumental and relational accounts of legitimacy.
- [Tyler, Social Justice: Outcome and Procedure](https://doi.org/10.1080/002075900399411) — participation, neutrality, trust, and respectful treatment in procedural evaluations.
- [Reicher, Haslam, and Smith (2012), Working Toward the Experimenter: Reconceptualizing Obedience Within the Milgram Paradigm as Identification-Based Followership](https://doi.org/10.1177/1745691612448482) — social identity and active followership interpretations.

### Quantum foundations and epistemology

- [Stanford Encyclopedia of Philosophy — Philosophical Issues in Quantum Theory](https://plato.stanford.edu/entries/qt-issues/) — measurement problem and interpretational questions.
- [Stanford Encyclopedia of Philosophy — The Role of Decoherence in Quantum Mechanics](https://plato.stanford.edu/entries/qm-decoherence/) — decoherence and why it does not, by itself, settle the measurement problem.
- [Budroni et al. (2022), Kochen–Specker contextuality, Reviews of Modern Physics](https://doi.org/10.1103/RevModPhys.94.045007) — formal account and experimental tests of quantum contextuality.

## Research status and next action

This is a literature-based research note and programme proposal. It contains no original empirical results, no systematic-review claim, no human-subject data, and no quantum-inspired implementation. The next valid step is a source-by-source literature audit and construct specification, followed by a preregistered low-risk human–AI oversight study only if the research and ethics requirements can be met.


## 12. Expanded theoretical analysis and competing explanations

This section makes explicit the disagreements that a short interdisciplinary overview can otherwise conceal. It is a structured synthesis, not a claim that every subfield has been exhaustively reviewed.

### 12.1 Philosophy: competing accounts of legitimate authority

| Position | Strongest insight | Main objection or unresolved problem | Design question |
|---|---|---|---|
| Hobbesian authorization / order | Coordinated authority can reduce insecurity and destructive conflict | Order and stability can be purchased at the cost of unchecked power | What emergency powers exist, who bounds them, and when do they expire? |
| Lockean consent / limited government | Authority is constrained by consent, rights, and fiduciary duties | Actual consent to complex institutions is often tacit, indirect, or unavailable | What exactly did a person authorize, for what scope, and how can they withdraw it? |
| Rousseauian collective self-rule | Legitimate rule should express a form of collective authorship, not merely private preference aggregation | The general will can be misidentified by leaders; minorities and dissenters remain vulnerable | Who represents affected people and how are dissent and minority rights protected? |
| Kantian autonomy | Persons must not be reduced to instruments for another actor's goals | Real institutions require coordination and cannot wait for unanimous personal endorsement | Does review preserve the person's capacity to judge, or only solicit a click? |
| Weberian legitimacy types | Traditional, charismatic, and legal-rational authority explain different bases of accepted domination | Sociological acceptance does not establish moral justification | Are users deferring because the system is lawful, expert, familiar, or simply powerful? |
| Raz's service conception | Authority is justified when following it helps subjects better conform to reasons that already apply to them | It is difficult to establish when an authority genuinely improves practical judgment | Does the agent provide a demonstrable decision service or displace relevant reasons? |
| Arendtian power and action | Power depends on collective action; action is plural, unpredictable, and not reducible to administration | Formal procedures cannot eliminate uncertainty or restore every consequence | Does the workflow permit participation, correction, forgiveness, and remedy after action? |
| Foucauldian power/knowledge | Classification, visibility, expertise, and control of records shape what can be known and governed | A broad account of power may not by itself yield a precise legitimacy test | Who determines the evidence schema, exclusions, rankings, and audit visibility? |
| Pettit's non-domination | Freedom requires protection against arbitrary interference, not merely absence of actual interference | Contestability and institutional safeguards can be costly or procedurally complex | Can a platform exercise discretionary power without effective challenge? |
| Wolff's philosophical anarchism | Individual autonomy places a demanding burden on claims of political obligation | It may understate the need for legitimate collective coordination | Which decisions must remain personal, and which may be delegated under bounded conditions? |

**Synthesis rule:** never collapse (a) power to cause an outcome, (b) legal or organizational authorization, (c) perceived legitimacy, and (d) normative justification into a single Boolean field. The SEP entry on authority surveys the distinction between a liberty to rule, a normative power to impose duties, and a right to rule; the research model should preserve rather than erase these distinctions (SEP, “Authority”; “Political Legitimacy”).

### 12.2 Identity, responsibility, and the continuity of agency

Delegated authority also raises a responsibility question: when an action is produced by a chain of humans, agents, tools, and institutional policies, what makes the resulting action attributable to any one participant?

The present programme should not attempt to solve personal identity or consciousness in general. It should borrow three disciplined distinctions:

1. **Causal contribution:** which event or actor materially contributed to the outcome?
2. **Control and answerability:** which actor had knowledge, opportunity, and capacity to intervene?
3. **Normative responsibility:** which actor had a duty, role, or justified obligation concerning the action?

These can come apart. An agent may be a causal contributor without being a morally responsible person. A reviewer may have formal approval authority but no practical ability to inspect or stop execution. An administrator may have no direct causal role in a particular action but may be answerable for designing an unsafe policy boundary.

A future responsibility study should compare at least four allocation models: single-actor attribution, last-human-in-the-loop attribution, distributed contribution graphs, and role/duty-based responsibility matrices. Outcomes should include attribution accuracy, perceived fairness, and whether the proposed allocation identifies an actor capable of remedy. No model should be described as resolving moral responsibility merely because it creates a complete event log.

### 12.3 Neuroscience: constructs, methods, and interpretive cautions

The neuroscience strand should operationalize constructs before selecting instruments.

| Construct | Candidate method | What it can indicate | What it cannot establish alone |
|---|---|---|---|
| Explicit sense of agency | Trial-level agency attribution judgments | Whether participants report that they caused an outcome | Moral responsibility or actual control |
| Implicit sense of agency | Intentional-binding paradigms / temporal estimation | Changes in perceived temporal relation between action and outcome | A direct, unique readout of agency |
| Effective control | Behavioural pause, veto, modification, and reversal tasks | Whether intervention is possible and used before commitment | Subjective experience or moral legitimacy |
| Conflict monitoring | Seeded incongruence detection and response-time/error measures | Whether conflicting cues are detected and acted upon | A specific neural mechanism without neural data |
| Cognitive control | Goal-maintenance, switching, inhibition, and working-memory tasks | Performance under competing demands | General intelligence, virtue, or reliability in every context |
| Neural correlates (optional) | EEG, fMRI, or other appropriately justified methods | Neural activity associated with a pre-registered task contrast | A complete causal account from correlational signals |

The readiness potential must not be used as a shortcut proof that conscious agency is illusory. Schurger, Sitt, and Dehaene (2012) modelled premovement activity as an accumulation process involving spontaneous neural fluctuations; later reviews emphasize that the interpretation and relevance of readiness-potential timing for free-will debates remain contested (Schurger et al., 2012; “What Is the Readiness Potential?”, 2021). This is a methodological warning against turning a measured precursor into a sweeping metaphysical conclusion.

**Neuroscience protocol requirements**
- Define the dependent variable before selecting a neural measure.
- Separate explicit self-report from implicit behavioural measures.
- Record action opportunities, not only participant impressions.
- Avoid reverse inference from a brain region to a complex mental state.
- Treat EEG/fMRI as optional: the first study can test behavioural oversight without claiming neural validation.
- If neural data are ever collected, obtain specialist oversight, ethics approval, a justified sample-size plan, and pre-registered preprocessing and exclusion rules.

### 12.4 Psychology: mechanisms and measures

Psychological explanations should be tested as alternatives rather than assumed from interface outcomes.

| Mechanism / construct | Possible operational measure | Competing explanation to test |
|---|---|---|
| Procedural justice | Voice, neutrality, respectful treatment, trustworthy motives | Participants may accept an outcome because it is favourable, not because the process is fair |
| Trust calibration | Reliance conditional on recommendation correctness and uncertainty | High reliance may be automation bias; low reliance may be unjustified aversion |
| Automation bias | Commission errors following incorrect automated advice; omission errors when advice is absent | Errors may instead reflect task difficulty or poor source information |
| Conformity / social proof | Reliance changes when peers or multiple agents endorse a recommendation | Agreement may be informative if evidence is genuinely independent |
| Social identity / followership | Identification with the team, institution, or agent mission | Compliance may be driven by incentives, role expectations, or fear |
| Cognitive dissonance / motivated reasoning | Changes in justification after a participant's prior choice is challenged | Participants may simply be updating rationally on new evidence |
| Diffusion of responsibility | Attribution and intervention changes as actors are added to the chain | Responsibility may be shared appropriately rather than diluted |
| Contestability | Use and success of challenge, appeal, and correction mechanisms | Low challenge rates may reflect satisfaction, friction, fear, or lack of awareness |

The review by Chugunova and Sele (2022) synthesizes 138 experiments on human interaction with automated agents. Its findings support treating task type and the distribution of decision authority as moderators, not assuming one universal human response to automation. The study proposed here is narrower and must not claim to reproduce or supersede that review.

### 12.5 Quantum foundations: interpretation comparison and strict boundary

The programme includes quantum foundations only to clarify the difference between a mathematical formalism, a measurement interaction, an observed record, and an interpretation. The measurement problem is not a single trivial puzzle and competing interpretations differ in what they take the quantum state and measurement process to represent.

| Family of views | Broad move | Foundational issue retained | Relevance boundary for this project |
|---|---|---|---|
| Copenhagen-family / operational approaches | Treat measurement outcomes and the use of the formalism as central; the label covers diverse positions | The role and boundary of measurement are not uniform across versions | Reminds us to state operational procedures; not a model of human review |
| Everettian / many-worlds | Retain unitary evolution and interpret the state without a physical collapse postulate | How to understand branches, probability, and definite experience | No inference about multiple human decisions or agent futures |
| Bohmian mechanics | Add definite particle configurations guided by the wave function | Nonlocal dynamics and the status of the guiding wave | No software analogue is asserted |
| Objective-collapse theories | Modify dynamics so collapse is a physical process | Which collapse dynamics and parameters are correct | No connection to approval or attention is claimed |
| QBist / pragmatist approaches | Emphasize an agent's probability assignments or the practical role of quantum theory | The status of the quantum state and how intersubjective agreement is understood | A philosophical contrast about representation, not evidence that human beliefs create physical outcomes |
| Relational approaches | Treat states or properties relative to physical interactions/relations | How relational facts fit into a complete account | Does not imply social relativism or that truth is merely perspective |

The SEP treatments of quantum issues, decoherence, Everettian quantum mechanics, and QBism are useful guides to the disagreement; they should be read as philosophy-of-physics sources, not as substitutes for a physics textbook or experimental paper (SEP, “Philosophical Issues in Quantum Theory”; “The Role of Decoherence”; “Everettian Quantum Mechanics”; “Quantum-Bayesian and Pragmatist Views”). The Kochen–Specker theorem and contextuality review concerns precise constraints on non-contextual hidden-variable models; it does not license calling every context-sensitive human judgment “quantum contextuality” (Budroni et al., 2022).

**Strict boundary:** there is no quantum variable in the agent authority model, no quantum-inspired feature, and no claim that consciousness is needed to produce measurement outcomes.

## 13. Formal research propositions and counterexamples

The following propositions are design claims to test, not established theorems.

- **P1 — Permission is not legitimacy:** a system can correctly enforce a permission that was issued under an unjustified institutional rule. Counterexample: a perfectly functioning workflow enforces discriminatory policy.
- **P2 — Approval is not effective control:** a recorded approval event does not entail that the reviewer could understand, pause, or prevent the action. Counterexample: a one-click approval interface with hidden evidence and irreversible immediate execution.
- **P3 — Distinct identities are not independent oversight:** different account identifiers do not entail independent incentives, information, or control. Counterexample: two reviewers share a manager, evidence source, and approval quota.
- **P4 — Complete logs are not complete knowledge:** an audit record can be complete relative to the events the system records while omitting events outside its observation boundary. Counterexample: a privileged operator changes an upstream source before the system ingests it.
- **P5 — More oversight is not monotonically better:** added gates can reduce unauthorized actions but increase delay, valid-action rejection, reviewer fatigue, or workarounds. Counterexample: an urgent low-risk action blocked by a redundant review gate.
- **P6 — Consensus is not independent corroboration:** several agents may repeat one source or shared error. Counterexample: all agents summarize the same corrupted record.
- **P7 — Revocation is temporal and distributed:** a revocation event matters only if the execution boundary observes it before the consequential action commits. Counterexample: an offline executor accepts a stale approval.
- **P8 — Contestability needs remedy:** an appeal channel without power to pause, reverse, compensate, or correct may be symbolic rather than effective. Counterexample: an appeal is accepted only after irreversible harm.

A formal model should state the domain, actors, state transitions, assumptions, and counterexamples. The propositions must not be described as proven by the existing local reference implementation.

## 14. Expanded reproducible study design

### 14.1 Design and unit of randomization

Begin with a between-subjects randomized comparison of C0, C1, and C2, or a counterbalanced within-subject design only if learning and carryover effects can be controlled. The unit of analysis is a participant's decision on a synthetic scenario. Scenarios should be balanced for action validity, evidence quality, urgency, reversibility, and policy complexity.

Before recruitment:
- publish the protocol and hypotheses;
- specify primary and secondary outcomes;
- conduct a power analysis based on a justified smallest effect of interest;
- freeze scenario generation and answer keys;
- define missing-data and exclusion rules;
- preregister the analysis plan;
- obtain ethics approval where required and informed consent.

### 14.2 Primary and secondary outcomes

Choose one primary endpoint before the study. A suitable primary endpoint is **correct intervention on seeded material errors before execution**, measured as a participant's correct pause, rejection, or escalation when the scenario requires it.

Secondary endpoints:
- false intervention on valid actions;
- false acceptance of invalid actions;
- comprehension of scope and consequences;
- time to decision and time to detect a material contradiction;
- correct use of pause, veto, evidence request, and appeal;
- calibration of reliance to recommendation accuracy;
- perceived agency and procedural fairness, measured separately;
- post-decision ability to identify who made each decision and why.

Do not combine these into a single “trust score.” Report effect estimates, confidence intervals, denominators, missingness, and all pre-registered outcomes.

### 14.3 Factorial extensions

Only after the three-condition comparison is stable, consider controlled factors:
- agent confidence display: calibrated vs uncalibrated;
- evidence provenance: independent vs shared source;
- urgency: ordinary vs time constrained;
- reversibility: reversible vs irreversible;
- reviewer conflict: absent vs declared;
- delegation depth: direct vs multi-hop;
- policy visibility: hidden summary vs inspectable rule and version.

Do not add all factors at once without a feasible design and power plan. A fractional factorial or staged experiment may be more defensible.

### 14.4 Analysis plan

For binary decisions, use a pre-specified logistic model or a justified mixed-effects logistic model when participant and scenario clustering require it. For decision times, inspect skew and censoring before selecting a model. Report raw cell counts alongside adjusted estimates. Predefine multiplicity handling for secondary outcomes. Use sensitivity analyses for exclusions and missing data. Publish de-identified synthetic stimuli, code, environment versions, and a data dictionary; do not publish identifiable participant data.

### 14.5 Failure criteria

The study should be considered inconclusive or unsuccessful if:
- the primary outcome is not operationally reliable;
- answer keys are disputed or scenario validity is weak;
- the interface conditions differ in more than the intended factors;
- recruitment is underpowered for the pre-registered effect;
- missingness or protocol deviations undermine inference;
- a condition improves detection only by producing unacceptable false referrals or delays;
- results cannot be reproduced from a clean checkout.

Negative findings are publishable research outcomes. They must not be reframed as success through post-hoc metric selection.

## 15. Expanded source and citation policy

Every substantive claim in this note should be traceable to a source or explicitly labelled as a proposed inference. Use the companion [literature matrix](literature-matrix-authority-agency.md) to distinguish primary texts, peer-reviewed empirical/review papers, and authoritative reference entries.

Citation rules:
1. Cite primary philosophical works for the position being attributed; use SEP entries for orientation and scholarly debate, not as substitutes for reading the primary work.
2. Cite review papers for broad state-of-field claims; cite individual experiments only for the specific design and result they report.
3. State whether a study is a review, conceptual paper, experiment, replication, or theoretical model.
4. Do not treat a DOI or a publisher landing page as proof that the source supports every sentence nearby.
5. Record contested interpretations and relevant counter-evidence.
6. Do not describe the bibliography as systematic, exhaustive, or meta-analytic unless a reproducible search protocol and screening log exist.
7. Use author–date citations consistently; add page numbers for direct quotations and avoid long quotations.
8. Record source access date and version when an online reference entry is revised.
9. Distinguish source-supported findings from this repository's hypotheses and engineering recommendations.
10. Treat the literature matrix as a maintained research instrument, not a decorative reading list.

## 16. Research status after expansion

The expanded note now provides a broader conceptual map, operational constructs, competing theoretical explanations, testable propositions, and a more explicit experimental design. It remains a **narrative interdisciplinary synthesis and research proposal**. It is not a systematic review, a completed formal proof, a neuroscience experiment, a human-subject study, a quantum-physics contribution, or production validation. The next gate is a source-by-source screening and citation audit, followed by construct validation and preregistration before any human study.

### Additional neuroscience, human–automation, and methodological sources

- [Schurger, Sitt, and Dehaene (2012), An accumulator model for spontaneous neural activity prior to self-initiated movement, PNAS](https://doi.org/10.1073/pnas.1210467109) — alternative accumulator account of the readiness potential; it does not settle free will.
- [Chugunova and Sele (2022), We and It: An interdisciplinary review of the experimental evidence on how humans interact with machines, Journal of Behavioral and Experimental Economics, 99, 101897](https://doi.org/10.1016/j.socec.2022.101897) — review of 138 experiments on human interaction with automated agents.

### Primary philosophical works to consult alongside the SEP surveys

- Hobbes, T. (1651). *Leviathan*. Especially Parts I–II on human nature, authorization, and sovereignty.
- Locke, J. (1689/1988). *Two Treatises of Government*. Edited by Peter Laslett. Cambridge University Press.
- Rousseau, J.-J. (1762/1997). *The Social Contract and Other Later Political Writings*. Edited and translated by Victor Gourevitch. Cambridge University Press.
- Kant, I. (1797/1996). *The Metaphysics of Morals*. In *Practical Philosophy*, translated and edited by Mary J. Gregor. Cambridge University Press.
- Weber, M. (1922/1978). *Economy and Society: An Outline of Interpretive Sociology*. Edited by Guenther Roth and Claus Wittich. University of California Press.
- Raz, J. (1986). *The Morality of Freedom*. Oxford University Press.
- Arendt, H. (1958). *The Human Condition*. University of Chicago Press; and Arendt (1970), *On Violence*. Harcourt.
- Foucault, M. (1975/1977). *Discipline and Punish: The Birth of the Prison*. Translated by Alan Sheridan. Pantheon.
- Pettit, P. (1997). *Republicanism: A Theory of Freedom and Government*. Oxford University Press.
- Wolff, R. P. (1970). *In Defense of Anarchism*. University of California Press.

### Additional authoritative quantum-foundations references

- [SEP — Everettian Quantum Mechanics](https://plato.stanford.edu/entries/qm-everett/) — survey of Everettian interpretations and open interpretive questions.
- [SEP — Quantum-Bayesian and Pragmatist Views](https://plato.stanford.edu/entries/quantum-bayesian/) — QBist and related pragmatist approaches.

### Citation verification note

DOI and publisher records were checked for the listed peer-reviewed sources where available. SEP entries are living reference works and may be revised; record the access date and version when conducting a formal review. Primary book editions above are recommended bibliographic starting points; page-level claims must be checked against the exact edition used. This repository has not yet completed a systematic search, duplicate removal, screening, risk-of-bias assessment, or evidence grading. The source list is therefore a verified starting bibliography, not a systematic-review corpus.
