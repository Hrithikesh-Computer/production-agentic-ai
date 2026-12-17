# Weekly Research Visibility Review

This is the first, deliberately non-publishing stage of the repository visibility pipeline.

## What it does

- Runs every Monday at 10:07 AM India Standard Time (04:37 UTC).
- Can also be started manually with `workflow_dispatch`.
- Scans the previous seven days of Git history.
- Lists recent commits and changed research, documentation, code, and workflow files.
- Uploads a Markdown review packet as a GitHub Actions artifact.
- Opens one GitHub Issue per review date so the owner can record platform-specific approval decisions.

## What it does not do

- It does not call Claude, another paid AI API, or any external model.
- It does not generate finished platform copy.
- It does not connect to social accounts.
- It does not publish or schedule posts.
- It does not treat a commit message or filename as proof of a technical claim.

## Setup and activation

1. Review the branch `automation/weekly-research-visibility`.
2. Open a pull request into `main` when ready.
3. Merge the pull request to activate the scheduled workflow. GitHub scheduled workflows run from the default branch, so a workflow that exists only on this feature branch will not run on its weekly schedule.
4. After merge, open **Actions → Weekly Research Visibility Review → Run workflow** for an initial manual test.
5. The workflow needs repository Actions enabled and the default `GITHUB_TOKEN` permission to create issues. The workflow declares only `contents: read` and `issues: write`.

## Review cadence

The workflow creates an issue titled `Weekly research visibility review — YYYY-MM-DD`. Re-running it on the same India-local date will not create a duplicate issue.

Use the issue checklist to record decisions for LinkedIn, X, Instagram, DEV/Hashnode, Threads, and portfolio evidence wording. Any future publishing workflow must require explicit approval and separate platform credentials; it is intentionally out of scope here.
