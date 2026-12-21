# Research Publication Standard

**Status:** Active maintainer standard  
**Applies to:** Research claims, experiments, benchmark reports, technical papers, and research-derived articles.  
**Normative language:** MUST, MUST NOT, SHOULD, and MAY are requirements.

## 1. Purpose

This repository publishes evidence-led work on reliable agentic AI systems. A claim must be inspectable through its question, assumptions, method, evidence, uncertainty, and limits. Negative, null, and inconclusive results are publishable when the method is sound.

## 2. Contribution classes

Every substantial research artifact MUST declare one primary class:

| Class | Meaning | Permitted conclusion |
|---|---|---|
| Research proposal | Question and protocol; no completed experiment | Motivation, hypothesis, proposed method |
| Research note | Structured analysis or literature synthesis | Bounded interpretation of cited sources |
| Software artifact | Code, tests, reference implementation | Behavior demonstrated by specified tests |
| Empirical study | Protocol executed and data analyzed | Findings limited to sampled conditions |
| Replication | Existing method/result independently re-executed | Reproduction status under stated conditions |
| Position / design paper | Normative architecture argument | Recommendations, not empirical effectiveness |

Repository maturity, CI passes, unit tests, or synthetic demonstrations MUST NOT be described as peer review, external validation, or production evidence.

## 3. Claim discipline

Every material claim MUST trace to a primary source, authoritative specification, formal derivation, test with an explicit oracle, experiment with preserved observations, or clearly labeled engineering judgment.

Authors MUST distinguish specification correctness from empirical effectiveness; synthetic from real-world data; local from external validation; correlation from causation; observed results from interpretation; and intended design from implemented behavior.

Claims MUST be weakened or removed when evidence does not support them. Repetition does not turn a hypothesis into a finding.

## 4. Minimum research record

An empirical study MUST include:

1. Research identity: title, authors, date, version, status, contribution type.
2. Question: one primary research question and bounded subquestions.
3. Prior work: cited literature review identifying known results, disagreement, and the gap. State search method and coverage limits for systematic claims.
4. Hypotheses: directional or null hypotheses, rationale, and falsification conditions.
5. Operational definitions: variables, units, metrics, thresholds, and failure definitions.
6. Method: baselines, treatments, controls, workload, sampling, randomization, repetitions, exclusions, analysis plan.
7. Environment: OS, hardware, runtime, dependency lock, provider/model/version, network assumptions.
8. Reproducibility: exact commands, configuration, seeds, source commit, data provenance, artifact locations.
9. Results: raw or losslessly machine-readable data, summary statistics, uncertainty where appropriate, failures and exclusions.
10. Threats to validity: construct, internal, external, and conclusion validity.
11. Ethics and safety: privacy, authorization, data handling, dual-use considerations, review status.
12. Limitations and conclusion: what is and is not established.
13. References: complete, resolvable bibliographic records with DOI/URL and access date where relevant.

If an item is not applicable, say why. Do not silently omit it.

## 5. Literature and citation requirements

- Prefer primary papers, standards, official specifications, and original datasets.
- Cite the source supporting the exact claim.
- Include author(s), title, venue/publisher, year, persistent identifier, and access date for mutable web resources.
- Verify metadata against the source landing page. Never invent DOI, venue, page range, author, or publication status.
- Identify preprints as preprints and standards by exact version.
- Include a related-work comparison table for empirical or formal research papers.
- Explain differences from closest prior work. Novelty claims require a documented search strategy; casual browsing is insufficient.
- Keep citations adjacent to the claims they support.

## 6. Experimental rigor

- State a reasonable baseline.
- Choose metrics before inspecting outcomes and explain why they answer the question.
- Report the unit of analysis; avoid treating correlated samples as independent.
- Report distributions, effect sizes, and uncertainty, not only best-case values or averages.
- For stochastic systems, disclose seeds and sampling parameters; use multiple seeds where randomness materially affects results.
- Preserve raw data and scripts. Summaries alone are insufficient for a reproducibility claim.
- Record failed runs, exclusions, missing values, and deviations.
- Do not tune the baseline less carefully than the proposed method.
- Use justified uncertainty estimates; statistical significance is not practical importance.
- Do not compare unlike workloads or silently change hardware, runtime, model, or network conditions.

## 7. Software and artifact reproducibility

A release candidate SHOULD provide one documented environment setup, lockfile or exact dependency constraints, a single core experiment command, deterministic contract fixtures, checked-in configurations, raw results in a documented open format, an environment manifest, checksums for large data, and a clear distinction between synthetic and external data.

Attempt clean-checkout reproduction before publication. State exactly what was reproduced and what remains manual or unavailable.

## 8. Ethics, privacy, and security

Do not publish employer, customer, user, or third-party confidential information. Generalize case studies before writing. Do not upload secrets, credentials, private prompts, proprietary source, or personal data. Prefer synthetic or explicitly licensed datasets. For human-subject studies, document consent, ethics-review requirements, and data minimization. Security research requires responsible-disclosure and dual-use assessment.

## 9. Review and release gate

Before a research artifact is merged, scope and contribution class must be clear; claims must map to evidence; references must resolve; protocol and analysis must be independently inspectable; limitations and negative results must be visible; scripts must run from a clean checkout or failures be documented; data and code provenance/licensing must be clear; and empirical methods SHOULD receive review by someone other than the author.

A draft failing the gate may remain only if labeled Proposal, Work in progress, or Research note. It MUST NOT be presented as a completed study.

## 10. Publication status vocabulary

Use exactly one: Proposal; In progress; Preprint; Submitted; Accepted; Published; Withdrawn. Do not use “published research” for a GitHub article or repository release.

## 11. Required files for an empirical paper

At minimum: manuscript, machine-readable bibliography, protocol/preregistration, experiment configuration, runner and analysis scripts, raw results or documented access route, environment manifest, README reproduction commands, and CITATION.cff for the software release.

## 12. Review checklist

- [ ] Specific, answerable research question.
- [ ] Bounded novelty claim and closest-prior-work comparison.
- [ ] Hypotheses and falsification criteria set before outcome inspection.
- [ ] Fair baselines and justified metrics.
- [ ] Workload, sampling, repetitions, and exclusions explicit.
- [ ] Raw observations and exact configurations preserved.
- [ ] Uncertainty and practical effect reported.
- [ ] Negative results and deviations disclosed.
- [ ] References verified and resolvable.
- [ ] Validity threats and ethics documented.
- [ ] Conclusions do not exceed evidence.
- [ ] Clean-checkout reproduction attempted.
- [ ] Publication status accurate.

## 13. Relationship to repository standards

This document governs research claims and publication. The roadmap governs scope; CONTRIBUTING governs workflow; evidence ledgers record what implementations and studies demonstrate. The stricter evidence and claim-boundary requirement prevails.
