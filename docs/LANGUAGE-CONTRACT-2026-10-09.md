# Language contract for evidence-bounded wording

Date: 2026-10-09

## Approved wording

- "reduces fail-open cases"
- "service-clock rollback is normalized in both local variants; a writer that backdates persisted audit timestamps remains an unresolved, offline-detected limitation"
- "research/reference quality"
- "stable in this workspace on Windows with Python 3.14.6"

## Wording to avoid

- "fully fixed"
- "durability solved"
- "production ready"
- "all invariants closed"

## Files currently containing avoided wording

- [REEVALUATION-REPORT-2026-10-09.md](../archive/review-artifacts-2026/REEVALUATION-REPORT-2026-10-09.md#L99-L106) — contains the avoided wording examples in a review-only section and should remain as a historical record of the prior audit posture.
- No current README or top-level summary file contained the avoided wording at the time of this check.

## Recommendation

- [REEVALUATION-REPORT-2026-10-09.md](../archive/review-artifacts-2026/REEVALUATION-REPORT-2026-10-09.md): leave as historical record; do not edit because it is explicitly preserved as prior-audit material.
- [README.md](../README.md): no change needed because the repo already uses the research/reference boundary language and did not contain the avoided wording.
