# Reproducing the repository

This guide describes the supported local reproduction path for the checked-in
reference implementations and tests. It does not imply production validation.

## Environment

- Python: 3.11 or newer (the CI workflow currently tests Python 3.11–3.15).
- Dependency installer: [uv](https://docs.astral.sh/uv/).
- Development dependencies: `requirements-dev.lock`, installed with hash
  verification.
- External services: not required for the local commands below.

The repository also contains `uv.lock`. The current Makefile and GitHub Actions
CI workflow install the development environment from
`requirements-dev.lock`; that is the authoritative lock for the commands in
this guide. Do not assume `make setup` or CI consumes `uv.lock`.

## Create the environment

Install uv:

```bash
python -m pip install uv
```

Create a virtual environment and install the hash-locked dependencies:

```bash
uv venv
uv pip install --require-hashes -r requirements-dev.lock
```

On Windows PowerShell, activate it with:

```powershell
.venv\\Scripts\\Activate.ps1
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

If GNU Make is available, the equivalent setup command is `make setup`.
The Makefile invokes uv and installs from the same hashed requirements file.

## Reproduction commands

Run from the repository root after environment setup.

| Target | Command | What it checks |
|---|---|---|
| Full test suite | `python -m pytest -q` or `make test` | Repository tests |
| Static lint | `python -m ruff check .` or `make lint` | Configured Ruff rules |
| Dependency audit | `python -m pip_audit` or `make audit` | Installed dependency vulnerabilities |
| CRM evidence | `make eval` | Deterministic CRM validation evidence |
| Adaptive response demo | `python 04-reference-implementation/adaptive-response-filter/demo.py` | Local response-filter demonstration |
| Authority policy | `python -m pytest -q tests/test_authority_policy.py` | Authority policy contract tests |
| NDJSON decoder | `python -m pytest -q tests/test_ndjson_stream.py tests/test_ndjson_guards.py` | Incremental decoding and input guards |
| CRM workflow demo | `python prototypes/crm_operational_copilot/approval_workflow.py` | In-memory synthetic approval walkthrough |
| Four-pillar reference | See [the example README](examples/four-pillar-reference/README.md) | Fake provider transport and synthetic approval scenarios |

For the public walkthrough and evidence interpretation, see
[docs/SHOWCASE.md](docs/SHOWCASE.md).

## Hosted CI

The [CI workflow](.github/workflows/ci.yml) runs on GitHub Actions and currently
covers Python 3.11, 3.12, 3.13, 3.14, and 3.15. In addition to tests and lint, it
checks Markdown links, evidence artifacts, coverage, typing, the reference demo,
and selected mutation checks.

A local pass is not the same as a hosted CI pass. When reporting validation,
record the command, Python version, operating system, and result. Link to the
specific GitHub Actions run for hosted results.

## Data and external-service assumptions

The demonstrations use synthetic/local data. No credentials, API keys, model
provider, CRM, identity provider, or production dataset are required for the
commands above. Do not add private customer data or employer material to
reproduction fixtures.

Some benchmark artifacts are environment-specific. Read the evidence file
alongside each result before comparing numbers across machines or treating a
synthetic measurement as representative production performance.

## Evidence boundaries

- CRM approval/recovery tests exercise local SQLite and deterministic
  scenarios, not a live CRM or distributed database.
- Authority tests exercise local policy logic, not authenticated identity or
  semantic alignment.
- NDJSON tests exercise a parser, not a deployed streaming transport.
- Adaptive response demos and browser benchmarks are distinct evidence
  surfaces; do not conflate the local demo with end-to-end browser delivery.
- No current research slice is claimed as environment-validated, operational,
  or production-validated.

See [EVIDENCE.md](EVIDENCE.md) for claim-to-artifact mapping and
[RESEARCH_STANDARD.md](RESEARCH_STANDARD.md) for publication and evidence
requirements.
