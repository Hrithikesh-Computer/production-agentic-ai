# Related work and research positioning

**Study:** PAA-RS-001  
**Review status:** Initial targeted review, 22 December 2026  
**Search status:** Exploratory, not systematic  
**Scope:** Agent authorization, privilege control, delegated authority, usage control, and agent TOCTOU.

## Executive finding

The broad proposition that LLM agents need authorization controls, least privilege, delegation boundaries, or TOCTOU protection is already well established. This study must not claim novelty for any of those ideas.

The most directly overlapping work is *Mind the Gap: Time-of-Check to Time-of-Use Vulnerabilities in LLM-Enabled Agents* (Lilienthal and Hong, 2025), which introduces TOCTOU-Bench and evaluates defenses against changes in external state between agent tool operations. The proposed study is narrower and should be positioned as a bounded authorization-semantics conformance evaluation, not a new agent-TOCTOU defense or benchmark.

A second close line is *Progent: Programmable Privilege Control for LLM Agents*, which enforces programmable least-privilege policies over LLM-agent tool calls and evaluates security/utility on agent benchmarks. SAGA (NDSS 2026) addresses user-governed agent lifecycle and cryptographic access-control tokens for agent-to-agent interaction. Authenticated Delegation and Authorized AI Agents proposes auditable identity and delegation frameworks that extend existing OAuth/OIDC infrastructure.

Traditional usage-control work is also directly relevant: UCON explicitly models authorization, obligations, conditions, continuity, and mutability. NIST SP 800-178 compares ABAC enforcement approaches (XACML and NGAC). These establish that dynamic state, policy updates, and enforcement architecture are not new in access-control research. The 2026 joint cyber-security guidance also directly identifies stale privilege decisions when entitlements are checked only at startup, and recommends continuous runtime authorization checks. This is a particularly close operational motivation, not a novelty gap.

## Primary sources reviewed

| Work | Contribution relevant here | Overlap | Boundary / implication |
|---|---|---|---|
| Lilienthal & Hong (2025), *Mind the Gap* | TOCTOU-Bench (66 tasks) and defenses including state-integrity monitoring and tool fusion for LLM-agent workflows. | Direct overlap with stale state between check and use. | Our scope must distinguish authorization grant/policy state from external object/payload state; no claim to solve general agent TOCTOU. |
| Shi et al. (2025), *Progent* | Programmable privilege policies for agent tool calls, least privilege, fallbacks, evaluation on AgentDojo, ASB and AgentPoison. | Direct overlap with deterministic policy enforcement at tool-call time. | Compare semantics and state transitions, not broad claims of stronger agent security or utility. |
| Syros et al. (2026), *SAGA* | User oversight of agent lifecycle and cryptographic access-control tokens for inter-agent interaction; evaluated at NDSS 2026. | Delegation, access tokens, user control. | Our local finite-state evaluator is not a distributed identity/delegation architecture and has no cryptographic token claims. |
| South et al. (2025), *Authenticated Delegation and Authorized AI Agents* | Agent credentials, auditable delegation and mapping permissions into access-control configurations. | Delegation scope and accountability. | Our current study does not implement identity federation, OAuth/OIDC or multi-hop delegation. |
| Park & Sandhu (2004), UCONABC | Usage control includes authorizations, obligations, conditions, continuity and mutability. | Dynamic authorization state and ongoing control. | Our model is a small executable slice, not a new usage-control model. |
| Ferraiolo et al. (2016), NIST SP 800-178 | Comparison of XACML and NGAC ABAC policy expression/enforcement. | Policy decision and enforcement separation; standard access-control baselines. | The study needs a more explicit mapping to standard authorization concepts before claiming formal conformance. |
| Australian Signals Directorate et al. (2026), *Careful adoption of agentic AI services* | Guidance on least privilege, privilege scope creep, agent impersonation, confused deputy risks, and delegation ceilings. | Operational motivation and current practice guidance. | Guidance is not an empirical baseline or proof of effectiveness. |

## Research gap: cautious formulation

The initial evidence supports a *candidate* contribution, not a confirmed novelty claim. The joint Australian, US, Canadian, New Zealand and UK cyber-security guidance published in 2026 explicitly warns that evaluating entitlements only once at startup can leave stale allow decisions exploitable. That guidance makes the operational problem itself clearly recognized; our potential contribution is therefore an executable finite conformance suite that distinguishes the exact state transitions and decision outcomes, not the observation that stale authorization is risky:

> There is value in a small, transparent conformance suite that makes explicit the interaction between (a) issue-time authorization, (b) current grant expiry/revocation and policy changes at use time, (c) allow/deny/refer outcomes, and (d) aggregate action constraints, then checks a concrete reference implementation against an independent scenario oracle.

This is a claim about a useful evaluation artifact. It is not yet established that no existing system or paper already provides such a suite. A broader systematic review is required before a novelty claim.

## What this study is not

- Not a new general-purpose access-control model.
- Not a replacement for XACML, NGAC, UCON, OAuth, or OIDC.
- Not an agent TOCTOU benchmark.
- Not a defense against prompt injection, malicious tool descriptions, external file swaps, or payload substitution.
- Not an evaluation of semantic intent alignment.
- Not a production security assessment.
- Not a comparison with Progent or SAGA implementations; those systems have not been reproduced in this repository.

## Required positioning in the manuscript

1. Cite TOCTOU-Bench as the closest adjacent work and explicitly distinguish authorization-state changes from external object/payload mutation.
2. Cite Progent as the closest agent tool-privilege enforcement work.
3. Cite SAGA and authenticated delegation for lifecycle, identity and delegation boundaries.
4. Ground dynamic-state semantics in UCON and established ABAC standards.
5. State that the contribution, if supported by the results, is a bounded executable conformance/evaluation artifact and empirical characterization of the checked-in model—not a new access-control theory.
6. Do not use “first”, “novel”, “unexplored”, or “state of the art” without a documented systematic search and independent review.

## Search log and limitations

The initial search used targeted web queries for agent authorization, privilege control, delegation, TOCTOU, usage control, UCON, ABAC, XACML and NGAC. Sources were selected by relevance and primary-source availability. It was not a systematic review: no formal database protocol, duplicate screening, inclusion/exclusion flow, backward/forward citation search, or exhaustive coverage was performed. Search date: 2026-12-22.

Before external submission, expand this review through ACM Digital Library, IEEE Xplore, USENIX, NDSS, arXiv, Google Scholar/Semantic Scholar, and relevant standards repositories. Record search strings, date ranges, screening criteria, excluded papers, and citation chaining.
