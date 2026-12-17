import subprocess
from pathlib import Path

from scripts.check_markdown_links import (
    check_repository,
    git_visible_paths,
    link_target_is_available,
    markdown_links,
)


def _init_git(root: Path) -> None:
    subprocess.run(
        ["git", "init", "-q"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    )


def _git_add(root: Path, *paths: str) -> None:
    subprocess.run(
        ["git", "add", *paths],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    )


def test_ignored_local_target_is_not_treated_as_available(tmp_path: Path) -> None:
    _init_git(tmp_path)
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
    _init_git(tmp_path)
    template_dir = tmp_path / ".github" / "ISSUE_TEMPLATE"
    template_dir.mkdir(parents=True)
    (template_dir / "bug.md").write_text("template", encoding="utf-8")

    visible_paths = git_visible_paths(tmp_path)

    assert link_target_is_available(tmp_path, template_dir.resolve(), visible_paths)


def test_link_target_outside_repository_is_unavailable(tmp_path: Path) -> None:
    _init_git(tmp_path)
    outside_target = tmp_path.parent / "outside.md"
    outside_target.write_text("outside repository", encoding="utf-8")

    assert not link_target_is_available(
        tmp_path, outside_target.resolve(), git_visible_paths(tmp_path)
    )


def test_extracts_inline_reference_and_html_links_but_not_code_examples() -> None:
    content = """\
[guide](docs/guide.md "Guide") ![diagram](images/diagram.png)
[guide][docs] [docs]
![photo][photo]
[docs]: <docs/index.md>
[photo]: images/photo.jpg
<a href="other.md">HTML link</a><img src="images/html.png">

```markdown
[fake](missing-fenced.md)
```
~~~markdown
![fake](missing-image.png)
~~~
`[fake](missing-inline.md)`
    [fake](missing-indented.md)
"""

    links = markdown_links(content)

    assert [(link.target, link.line, link.is_image) for link in links] == [
        ("docs/guide.md", 1, False),
        ("images/diagram.png", 1, True),
        ("docs/index.md", 2, False),
        ("docs/index.md", 2, False),
        ("images/photo.jpg", 3, True),
        ("other.md", 6, False),
        ("images/html.png", 6, True),
    ]


def test_checks_relative_files_directories_images_and_duplicate_heading_fragments(
    tmp_path: Path,
) -> None:
    _init_git(tmp_path)
    docs = tmp_path / "docs"
    assets = tmp_path / "assets"
    docs.mkdir()
    assets.mkdir()
    (docs / "target.md").write_text(
        "# Intro\n# Intro\n\nDetails\n-------\n", encoding="utf-8"
    )
    (assets / "diagram.svg").write_text("<svg/>", encoding="utf-8")
    (tmp_path / "README.md").write_text(
        "[directory](docs/) [file](docs/target.md#intro-1) "
        "[setext](docs/target.md#details) ![image](assets/diagram.svg) "
        "[missing](absent.md) [bad heading](docs/target.md#nope) "
        "![missing image](assets/missing.png) [missing directory](missing/)\n",
        encoding="utf-8",
    )
    _git_add(tmp_path, "README.md", "docs/target.md", "assets/diagram.svg")

    checked, problems = check_repository(tmp_path)

    assert checked == 2
    assert [(problem.line, problem.target) for problem in problems] == [
        (1, "absent.md"),
        (1, "docs/target.md#nope"),
        (1, "assets/missing.png"),
        (1, "missing/"),
    ]


def test_reports_line_number_fragments_beyond_target_length(tmp_path: Path) -> None:
    _init_git(tmp_path)
    (tmp_path / "target.md").write_text("# Heading\n", encoding="utf-8")
    (tmp_path / "README.md").write_text(
        "[line](target.md#L2)\n", encoding="utf-8"
    )
    _git_add(tmp_path, "README.md", "target.md")

    _, problems = check_repository(tmp_path)

    assert len(problems) == 1
    assert problems[0].line == 1
    assert "line fragment #L2" in problems[0].reason


def test_reports_undefined_reference_links_with_source_line(tmp_path: Path) -> None:
    _init_git(tmp_path)
    (tmp_path / "README.md").write_text(
        "Text before the link.\n[missing reference][not-defined]\n",
        encoding="utf-8",
    )
    _git_add(tmp_path, "README.md")

    _, problems = check_repository(tmp_path)

    assert len(problems) == 1
    assert problems[0].line == 2
    assert problems[0].target == "[not-defined]"
    assert "reference definition [not-defined] is missing" in problems[0].reason


def test_github_heading_slug_preserves_separator_hyphens(tmp_path: Path) -> None:
    _init_git(tmp_path)
    (tmp_path / "README.md").write_text(
        "## Lessons Learned / Trade-offs\n", encoding="utf-8"
    )
    (tmp_path / "docs.md").write_text(
        "[heading](README.md#lessons-learned--trade-offs)\n", encoding="utf-8"
    )
    _git_add(tmp_path, "README.md", "docs.md")

    _, problems = check_repository(tmp_path)

    assert problems == []
