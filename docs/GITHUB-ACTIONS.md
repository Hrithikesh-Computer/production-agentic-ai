# GitHub Actions and scheduled maintenance

Last audited: 2027-01-02

This page records the repository's scheduled automation. A configured schedule is
not proof that a run completed; use the workflow's Actions history and inspect
the latest run before treating a check as current evidence.

## Scheduled jobs

| Automation | Trigger | UTC | India time (IST) | Purpose |
|---|---|---:|---:|---|
| [Security](../.github/workflows/security.yml) | Weekly, Monday | 04:21 | 09:51 | Gitleaks secret scan, CodeQL analysis, SPDX SBOM generation |
| [Evidence Ledger](../.github/workflows/evidence.yml) | Weekly, Monday | 08:45 | 14:15 | Run tests, coverage, Ruff and dependency audit; refresh the measured status block in [EVIDENCE.md](EVIDENCE.md) |
| Dependabot — pip | Weekly; GitHub-managed timing | Not fixed in this repository | Not fixed | Check Python dependency updates; at most five open PRs for this ecosystem |
| Dependabot — GitHub Actions | Weekly; GitHub-managed timing | Not fixed in this repository | Not fixed | Check pinned action updates; at most five open PRs for this ecosystem |

GitHub Actions cron expressions are UTC. Dependabot's weekly interval does not
specify an exact execution time here.

## Operational expectations

- Security and evidence jobs run on the default branch schedule and can also be
  run through normal workflow triggers or manual dispatch where configured.
- The evidence workflow commits only when the measured status block changes.
  It preserves a failing exit code even when it commits the failure result, so
  a refreshed ledger does not turn a failed check green.
- The evidence workflow grants repository-content write permission only to its
  refresh job and serializes runs per ref to avoid overlapping ledger commits.
- Security workflow permissions are scoped to individual jobs; third-party
  actions are pinned to reviewed commit SHAs.
- Dependabot is configured for weekly checks and a maximum of five open update
  PRs per ecosystem.

## Verification record

The 2027-01-02 repository audit found these two cron workflows and the two
weekly Dependabot ecosystems in this repository. A workflow definition proves
that a schedule is configured, not that the schedule is enabled or has run.
The connected GitHub interface available during this audit did not expose the
repository-wide Actions run-history listing, so the most recent scheduled-run
timestamps and outcomes remain unverified. Do not infer a failed or disabled
schedule from that limitation.

For a live check, open the [Actions tab](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions)
and inspect the latest run of each workflow. Confirm the event is
`schedule`, its conclusion is `success`, and the commit SHA matches the
current default branch. For the Evidence Ledger, also confirm that
`docs/EVIDENCE.md` was updated when measured results changed.
