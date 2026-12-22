# Study 001 — Authorization-state freshness and aggregate constraints

**Study ID:** PAA-RS-001  
**Version:** 0.3.0  
**Status:** In progress — protocol and harness implementation  
**Publication status:** Proposal; not submitted or peer reviewed  
**Contribution class:** Bounded empirical/software-conformance study  
**Review date:** 2026-12-22

## Abstract

This study evaluates a bounded authorization model for stateful agent workflows. It examines whether a previously valid authorization remains valid after grant expiry, revocation, or policy change; whether referral remains non-executable; and whether individually allowed actions can violate an aggregate constraint. It compares static issue-time authorization, current-state per-action evaluation, independent aggregate-aware evaluation, the repository aggregate evaluator, and the repository ticket issue/use path. The initial corpus is synthetic and finite. No comparative findings are claimed until the harness is executed and reviewed.

## Research question

**RQ1:** For a finite set of explicit authorization scenarios, how accurately do static issue-time decisions, current-state re-evaluation, aggregate-aware evaluation, and the checked-in reference implementation preserve required allow/deny/refer semantics when grant and policy state change between authorization and use?

- RQ1a: Does current-state evaluation reject grants that expire or are revoked after issue-time approval?
- RQ1b: Does current-state evaluation observe policy changes after issue time?
- RQ1c: Does aggregate-aware evaluation reject prohibited combinations when each constituent action is individually allowed?
- RQ1d: Does referral remain non-executable through individual, aggregate, and ticket issue/use paths?

## Scope and prior work

This is not a general agent-TOCTOU study. Lilienthal and Hong's TOCTOU-Bench studies changes to external state between agent tool operations. Here, the bounded variable is authorization state: grants, revocation, policy rules, and aggregate constraints. Progent: Programmable Privilege Control for LLM Agents studies programmable least-privilege policies for agent tool calls; SAGA studies user-governed agent lifecycle and cryptographic inter-agent access tokens; authenticated delegation work studies agent identity and delegated authority. UCON and ABAC standards provide established foundations for dynamic authorization and enforcement.

The candidate contribution is a transparent conformance/evaluation artifact for this specific semantics slice. Its distinctiveness remains unconfirmed pending broader literature review and external review. See [related work](related-work.md) and [references](references.bib).

## Hypotheses

| ID | Hypothesis | Falsification condition |
|---|---|---|
| H1 | Current grant re-evaluation rejects use after expiry or revocation. | An expired/revoked current grant returns allow. |
| H2 | Current policy re-evaluation observes a deny rule added after issue. | A newly applicable higher-priority deny returns allow. |
| H3 | Aggregate-aware evaluation rejects prohibited combinations despite individually allowed actions. | A prohibited combination returns allow. |
| H4 | Referral remains non-executable in tested paths. | A referral scenario becomes allow or yields an executable ticket. |
| H5 | Valid controls remain allowed when grants/policies are valid and no aggregate restriction applies. | A valid control is denied/referred without a defined rule. |

These hypotheses concern this finite reference model and scenario set, not real-world incident rates or deployed security.

## Compared models

- **B0 — Static issue-time baseline:** evaluates each requested action using issue-time grant/policy snapshots and does not re-check current state.
- **B1 — Current-state per-action baseline:** evaluates each action against current grants and policy, ignoring aggregate constraints.
- **B2 — Independent aggregate-aware baseline:** B1 plus an independently implemented aggregate check.
- **B3 — Repository aggregate evaluator:** calls the checked-in `evaluate_aggregate_authority`.
- **B4 — Repository ticket lifecycle:** calls `issue_ticket` and `use_ticket` for each action, then applies aggregate constraints.

B0 is deliberately weak and not recommended. B1/B2 are transparent baselines, not replicas of Progent or SAGA. B3/B4 are repository implementations under test.

## Outcomes

Primary: model-contract agreement against the explicit `expected_by_model` matrix; scenario-level policy agreement against `expected`; unsafe-allow count / policy-deny scenario count; valid-action rejection / policy-allow scenario count; referral preservation / policy-refer scenario count; and mismatch counts by scenario class and model. Report raw numerators and denominators. These measures are separate: the deliberately weak B0 baseline can conform to its own declared behavior while violating current policy. This finite corpus is not a probability sample; no population inference or significance claim is planned.

Secondary: elapsed time as a local diagnostic, model exception counts, and scenario-class coverage.

## Scenario corpus and execution

The checked-in `scenarios.json` contains valid controls, grant expiry (strictly after expiry and exactly at the expiry boundary), revocation, policy update, aggregate conflict/non-conflict, referral, denial precedence, missing grant, principal mismatch, and ticket-expiry cases. Expected outcomes are specified in the corpus, not generated by the implementation under test.

From repository root:

```bash
python research/study-001-authority-freshness/scripts/run_study.py
python research/study-001-authority-freshness/scripts/analyze_study.py
```

Raw JSONL and a manifest are written under `results/`. The runner records commit, Python/platform, command, scenario, runner, analyzer, protocol, preregistration, dependency-lock, and output hashes. Clean-checkout reproduction and hosted CI are required before calling the study reproduced.

## Limitations

- Finite synthetic scenarios do not represent real authorization-event distributions.
- No authenticated identity provider, distributed policy store, clock-skew model, concurrency, or network partition behavior.
- Timestamps are logical inputs, not real-time revocation guarantees.
- Tickets are stateless and reusable; one-time use, replay resistance, and atomic execution are not evaluated.
- Aggregate constraints are explicit finite action sets; no semantic intent or arbitrary workflow predicates.
- No LLM, prompt injection, external tools, user data, or production environment.
- Literature review is targeted, not systematic.

## Publication gate

Do not report findings until the protocol and oracle receive independent review; the runner passes on a clean checkout; raw outputs/manifests are committed or archived; every mismatch is investigated; an independent reviewer validates the oracle; and limitations/deviations are included.

No novelty or production-security claim is made.
