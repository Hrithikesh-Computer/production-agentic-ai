# Changelog

## Unreleased

### User experience

- Added source/profile/portfolio navigation and documented the hosted simulator URL, cold-start guidance, and the observed source-to-host title mismatch. The Streamlit deployment itself is not changed by this repository update.

### Documentation

- Renamed the four-pillar example to **Four-Pillar Local Reference Integration** to distinguish a synthetic, offline demonstration from a production integration. Documentation only; runtime behavior is unchanged.

### Agent authority replay

- Added a deterministic `--matrix` CLI replay for pending, approved, and revoked-after-approval outcomes. The matrix asserts that pending and revoked scenarios do not mutate the synthetic record, while an approved scenario does. The hosted replay workflow passed on Python 3.11, 3.12, 3.13, and 3.14. This is a local reference regression check, not a production authorization or reliability claim. ([PR #56](https://github.com/Hrithikesh-Computer/production-agentic-ai/pull/56), [run #51796987646](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/51796987646))


### Simulator presentation

- Updated the authority simulator page title and added the canonical light theme (`#F7F8FA` canvas, `#FFFFFF` surface, `#172033` text, `#3157D5` primary accent). This is a visual consistency change; it does not alter simulator semantics. ([PR #55](https://github.com/Hrithikesh-Computer/production-agentic-ai/pull/55), [commit](https://github.com/Hrithikesh-Computer/production-agentic-ai/commit/46d118c6ff859f3874682f1041756c25869803c5))

- Architecture, security, evaluation, observability, reliability, and
  engineering-principles documentation now links claims to the local evidence
  boundary.
- Receiver outcome events use a fixed vocabulary and contain no payloads, IDs,
  keys, tags, limits, or callback text.
- Receiver outcome sink failures are now discarded without changing protocol
  control flow; original exceptions and retained state continue unchanged.
- Added canonical principles and stronger PR/issue evidence and risk
  checklists, with a short good-first-issue onboarding path.
- The manager's aggregate active-memory cap now includes a conservative
  96-byte charge for each retained chunk; per-message payload limits are
  unchanged.
- Identical duplicate response chunks no longer refresh a reassembly session's
  idle TTL; only a chunk that adds a new sequence refreshes activity.