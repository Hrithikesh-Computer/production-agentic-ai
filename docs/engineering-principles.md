# Engineering Principles

## Decide

- Start with one bounded engineering question and state the hypothesis before
  building an experiment or reference implementation.
- Keep the repository within the scope and structure defined in
  [ROADMAP.md](../ROADMAP.md); remove or defer work before expanding themes.
- Choose the smallest implementation that can test the architectural claim.

## Review and test

- Align every article, diagram, ADR, and implementation claim with the evidence
  present in the repository.
- Label design intent, local simulations, measured results, and deployed
  production behavior distinctly.
- Use reproducible tests and experiments; report negative results and
  limitations as well as successful outcomes.
- Never include customer-identifying data, secrets, or proprietary workflows.

## Keep the work reproducible

- Provide the command, inputs, and evidence needed to rerun local checks.
- Keep benchmarks scoped to what they actually measure; local contract
  scenarios are not agent-quality or production-readiness evaluations.
- Update diagrams and decision records when the implementation or evidence
  changes.

## Version and release

Use semantic versions (`MAJOR.MINOR.PATCH`) for releases and matching `vX.Y.Z`
Git tags. Update `CHANGELOG.md` from verified changes. Create a release only
from a reviewed, clean commit; the package version in `pyproject.toml` does not
by itself mean a GitHub release exists.
