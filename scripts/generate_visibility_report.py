#!/usr/bin/env python3
"""Build a weekly, evidence-based social visibility review from repository history.

This script does not call an AI API and does not publish or schedule content.
It reports repository activity and creates an approval checklist for human review.
"""

from __future__ import annotations

import os
import subprocess
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

REPO = "Hrithikesh-Computer/production-agentic-ai"
TIMEZONE = ZoneInfo("Asia/Kolkata")
OUTPUT = Path("weekly-visibility-review.md")


def git_output(*args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return result.stdout.strip()


def collect_activity() -> tuple[list[tuple[str, str, str]], list[str]]:
    raw = git_output(
        "log",
        "--since=7.days.ago",
        "--date=short",
        "--pretty=format:%h%x09%ad%x09%s",
        "--name-only",
        "--no-renames",
    )
    commits: list[tuple[str, str, str]] = []
    changed_files: set[str] = set()

    for line in raw.splitlines():
        if not line.strip():
            continue
        fields = line.split("\t", 2)
        if len(fields) == 3:
            commits.append((fields[0], fields[1], fields[2]))
        else:
            changed_files.add(line.strip())

    return commits, sorted(changed_files)


def markdown_list(items: list[str], empty: str) -> str:
    if not items:
        return f"- {empty}"
    return "\n".join(f"- `{item}`" for item in items)


def main() -> None:
    now = datetime.now(TIMEZONE)
    date_label = now.strftime("%Y-%m-%d %H:%M %Z")
    commits, changed_files = collect_activity()

    research_files = [
        path for path in changed_files
        if path.lower().endswith((".md", ".mdx", ".rst", ".ipynb"))
    ]
    code_files = [
        path for path in changed_files
        if path.lower().endswith((".py", ".ts", ".tsx", ".js", ".jsx", ".yml", ".yaml"))
    ]

    commit_lines = [
        f"- `{sha}` ({date}) — {subject}"
        for sha, date, subject in commits[:30]
    ]
    if not commit_lines:
        commit_lines = ["- No commits found in the last seven days."]

    file_links = [
        f"- [{path}](https://github.com/{REPO}/blob/main/{path})"
        for path in research_files[:50]
    ]
    if not file_links:
        file_links = ["- No changed research/documentation files detected."]

    report = f"""# Weekly Research Visibility Review

**Generated:** {date_label}  
**Repository:** [{REPO}](https://github.com/{REPO})  
**Review window:** Previous seven days  
**Status:** Draft for human review — nothing is published or scheduled.

## 1. Activity snapshot

- Commits detected: **{len(commits)}**
- Changed files detected: **{len(changed_files)}**
- Research/documentation files changed: **{len(research_files)}**
- Code/configuration files changed: **{len(code_files)}**

This packet is a repository-activity scan, not an AI-generated interpretation of the work. Verify each item and its evidence before turning it into a public claim.

## 2. Recent commits

{chr(10).join(commit_lines)}

## 3. Research and documentation changes

{chr(10).join(file_links)}

## 4. Code and workflow changes

{markdown_list(code_files[:50], "No code or workflow files changed in this review window.")}

## 5. Evidence and claim checks

Before drafting public content:

- [ ] Read the full source document, not only its filename or commit message.
- [ ] Link every technical claim to a specific repository file, test, benchmark, or reproducible result.
- [ ] Separate implemented behavior from proposed architecture, hypotheses, and future work.
- [ ] Check whether benchmarks are synthetic, local, or production-derived.
- [ ] Do not imply a live product, customer deployment, or production validation unless the repository explicitly proves it.
- [ ] Confirm that no confidential employer, customer, credential, or personal information is included.

## 6. Platform review checklist

The following are review destinations only. Drafts must be written and approved separately for each platform.

- [ ] LinkedIn research post — draft, fact-check, and approve.
- [ ] X technical thread — draft, fact-check, and approve.
- [ ] Instagram carousel and caption — prepare visual assets, verify claims, and approve.
- [ ] DEV / Hashnode article — prepare a long-form version and approve.
- [ ] Threads research note — draft and approve.
- [ ] Portfolio / GitHub evidence links — verify public URLs and wording.

## 7. Approval record

**Decision:** Pending

- [ ] Approve LinkedIn
- [ ] Approve X
- [ ] Approve Instagram
- [ ] Approve DEV / Hashnode
- [ ] Approve Threads
- [ ] Approve portfolio/evidence wording
- [ ] Request edits
- [ ] Reject this week's campaign

Add your decisions and requested edits in the issue comments. Approval here is for review tracking only; this workflow has no social publishing credentials and cannot publish or schedule posts.

## 8. Next step

After human review, create platform-specific drafts in a separate workflow. No platform integration, external AI API, or automatic publishing is enabled in this first phase.
"""

    OUTPUT.write_text(report, encoding="utf-8")
    print(f"Wrote {OUTPUT} ({len(commits)} commits, {len(changed_files)} changed files).")


if __name__ == "__main__":
    main()
