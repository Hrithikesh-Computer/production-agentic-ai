# Changelog

## Unreleased

### Documentation

- Renamed the four-pillar example to **Four-Pillar Local Reference Integration** to distinguish a synthetic, offline demonstration from a production integration. Documentation only; runtime behavior is unchanged.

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