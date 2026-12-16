import subprocess
from pathlib import Path

from scripts.check_markdown_links import git_visible_paths, link_target_is_available


def test_ignored_local_target_is_not_treated_as_available(tmp_path: Path) -> None:
    subprocess.run(
        ["git", "init", "-q"],
        cwd=tmp_path,
        check=True,
        capture_output=True,
        text=True,
    )
    (tmp_path / ".gitignore").write_text(
        "docs/*\n!docs/published.md\n", encoding="utf-8"
    )
    docs = tmp_path / "docs"
    docs.mkdir()
    ignored_target = docs / "local-only.md"
    ignored_target.write_text("not committed", encoding="utf-8")
    published_target = docs / "published.md"
    published_target.write_text("visible to git", encoding="utf-8")

    visible_paths = git_visible_paths(tmp_path)

    assert not link_target_is_available(
        tmp_path, ignored_target.resolve(), visible_paths
    )
    assert link_target_is_available(tmp_path, published_target.resolve(), visible_paths)


def test_directory_link_requires_git_visible_contents(tmp_path: Path) -> None:
    subprocess.run(
        ["git", "init", "-q"],
        cwd=tmp_path,
        check=True,
        capture_output=True,
        text=True,
    )
    template_dir = tmp_path / ".github" / "ISSUE_TEMPLATE"
    template_dir.mkdir(parents=True)
    (template_dir / "bug.md").write_text("template", encoding="utf-8")

    visible_paths = git_visible_paths(tmp_path)

    assert link_target_is_available(tmp_path, template_dir.resolve(), visible_paths)


def test_link_target_outside_repository_is_unavailable(tmp_path: Path) -> None:
    subprocess.run(
        ["git", "init", "-q"],
        cwd=tmp_path,
        check=True,
        capture_output=True,
        text=True,
    )
    outside_target = tmp_path.parent / "outside.md"
    outside_target.write_text("outside repository", encoding="utf-8")

    assert not link_target_is_available(
        tmp_path, outside_target.resolve(), git_visible_paths(tmp_path)
    )
