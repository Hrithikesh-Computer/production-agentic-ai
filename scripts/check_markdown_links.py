"""Check local Markdown links and heading fragments without network access."""

from __future__ import annotations

import argparse
import bisect
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlsplit

REFERENCE_DEFINITION = re.compile(
    r"(?m)^ {0,3}\[([^\]]+)\]:[ \t]*(<[^>\n]*>|[^ \t\n]+)"
)
HTML_LINK = re.compile(
    r"""(?is)<(a|img)\b[^>]*?\b(href|src)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))"""
)
FENCE_START = re.compile(r"^ {0,3}(`{3,}|~{3,})")
ATX_HEADING = re.compile(r"^ {0,3}#{1,6}[ \t]+(.+?)\s*#*\s*$")
SETEXT_HEADING = re.compile(r"^ {0,3}(=+|-+)\s*$")


@dataclass(frozen=True)
class MarkdownLink:
    text: str
    target: str
    line: int
    is_image: bool = False
    missing_reference: str | None = None


@dataclass(frozen=True)
class LinkProblem:
    document: Path
    line: int
    target: str
    reason: str


def git_visible_paths(root: Path) -> set[Path]:
    result = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return {Path(name) for name in result.stdout.split("\0") if name}


def tracked_markdown(root: Path) -> list[Path]:
    return sorted(
        root / name
        for name in git_visible_paths(root)
        if Path(name).suffix.lower() == ".md"
    )


def link_target_is_available(
    root: Path, target: Path, visible_paths: set[Path]
) -> bool:
    if not target.exists():
        return False
    try:
        relative_target = target.relative_to(root.resolve())
    except ValueError:
        return False
    if relative_target in visible_paths:
        return True
    return target.is_dir() and any(
        relative_target in path.parents for path in visible_paths
    )


def _mask_range(chars: list[str], start: int, end: int) -> None:
    for index in range(start, end):
        if chars[index] != "\n":
            chars[index] = " "


def _prose_only(content: str) -> str:
    """Mask code blocks, code spans, and comments without shifting offsets."""
    chars = list(content)
    lines = content.splitlines(keepends=True)
    offset = 0
    fence_char = ""
    fence_size = 0
    for line in lines:
        line_end = offset + len(line)
        fence = FENCE_START.match(line)
        if fence_char:
            marker = fence.group(1) if fence else ""
            _mask_range(chars, offset, line_end)
            if marker and marker[0] == fence_char and len(marker) >= fence_size:
                fence_char = ""
                fence_size = 0
        elif fence:
            fence_char = fence.group(1)[0]
            fence_size = len(fence.group(1))
            _mask_range(chars, offset, line_end)
        elif line.startswith(("    ", "\t")):
            _mask_range(chars, offset, line_end)
        offset = line_end

    text = "".join(chars)
    for pattern in (
        re.compile(r"`+[^`\n]*?`+"),
        re.compile(r"<!--.*?-->", re.DOTALL),
        re.compile(r"(?is)<(pre|code)\b[^>]*>.*?</\1\s*>"),
    ):
        chars = list(text)
        for match in pattern.finditer(text):
            _mask_range(chars, match.start(), match.end())
        text = "".join(chars)
    return text


def _line_number(line_starts: list[int], offset: int) -> int:
    return bisect.bisect_right(line_starts, offset)


def _matching_bracket(text: str, opening: int, left: str, right: str) -> int | None:
    depth = 1
    index = opening + 1
    while index < len(text):
        char = text[index]
        if char == "\\":
            index += 2
            continue
        if char == left:
            depth += 1
        elif char == right:
            depth -= 1
            if depth == 0:
                return index
        index += 1
    return None


def _inline_destination(text: str, opening: int) -> tuple[str, int] | None:
    index = opening + 1
    while index < len(text) and text[index].isspace():
        index += 1
    if index >= len(text):
        return None

    if text[index] == "<":
        end = index + 1
        while end < len(text):
            if text[end] == "\\":
                end += 2
                continue
            if text[end] == ">":
                destination = text[index + 1 : end]
                close = end + 1
                while close < len(text) and text[close].isspace():
                    close += 1
                if close < len(text) and text[close] == ")":
                    return destination, close + 1
                return None
            end += 1
        return None

    start = index
    depth = 0
    while index < len(text):
        char = text[index]
        if char == "\\":
            index += 2
            continue
        if char == "(":
            depth += 1
        elif char == ")":
            if depth == 0:
                return text[start:index], index + 1
            depth -= 1
        elif char.isspace() and depth == 0:
            break
        index += 1

    if depth != 0:
        return None
    destination = text[start:index]
    while index < len(text):
        if text[index] == "\\":
            index += 2
            continue
        if text[index] == ")":
            return destination, index + 1
        index += 1
    return None


def _reference_key(label: str) -> str:
    return " ".join(label.split()).casefold()


def markdown_links(content: str) -> list[MarkdownLink]:
    prose = _prose_only(content)
    line_starts = [0]
    line_starts.extend(
        match.end() for match in re.finditer("\n", content)
    )

    references: dict[str, str] = {}
    chars = list(prose)
    for match in REFERENCE_DEFINITION.finditer(prose):
        destination = match.group(2)
        if destination.startswith("<"):
            destination = destination[1:-1]
        references[_reference_key(match.group(1))] = destination
        _mask_range(chars, match.start(), match.end())
    prose = "".join(chars)

    links: list[MarkdownLink] = []
    index = 0
    while index < len(prose):
        image = (
            prose[index] == "!"
            and index + 1 < len(prose)
            and prose[index + 1] == "["
        )
        opening = index + 1 if image else index
        if prose[opening] != "[" or (index > 0 and prose[index - 1] == "\\"):
            index += 1
            continue
        closing = _matching_bracket(prose, opening, "[", "]")
        if closing is None:
            index += 1
            continue
        label = prose[opening + 1 : closing]
        following = closing + 1
        if following < len(prose) and prose[following] == "(":
            parsed = _inline_destination(prose, following)
            if parsed:
                target, end = parsed
                links.append(
                    MarkdownLink(label, target, _line_number(line_starts, index), image)
                )
                index = end
                continue

        reference = None
        end = closing + 1
        if end < len(prose) and prose[end] == "[":
            reference_end = _matching_bracket(prose, end, "[", "]")
            if reference_end is not None:
                reference = prose[end + 1 : reference_end] or label
                end = reference_end + 1
        else:
            reference = label

        if reference is not None:
            destination = references.get(_reference_key(reference))
            if destination is not None:
                links.append(
                    MarkdownLink(
                        label, destination, _line_number(line_starts, index), image
                    )
                )
                index = end
                continue
            if end != closing + 1:
                links.append(
                    MarkdownLink(
                        label,
                        f"[{reference}]",
                        _line_number(line_starts, index),
                        image,
                        reference,
                    )
                )
                index = end
                continue
        index += 1

    for match in HTML_LINK.finditer(prose):
        element, attribute = match.group(1).lower(), match.group(2).lower()
        target = next(value for value in match.groups()[2:] if value is not None)
        links.append(
            MarkdownLink(
                f"<{element} {attribute}>",
                target,
                _line_number(line_starts, match.start()),
                element == "img" or attribute == "src",
            )
        )
    return sorted(links, key=lambda link: link.line)


def _slug_heading(heading: str) -> str:
    heading = re.sub(r"`([^`]*)`", r"\1", heading)
    heading = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    heading = re.sub(r"<[^>]*>", "", heading)
    heading = re.sub(r"[*_~]", "", heading).strip().lower()
    heading = re.sub(r"\s", "-", heading)
    return re.sub(r"[^\w-]", "", heading, flags=re.UNICODE)


def heading_anchors(content: str) -> set[str]:
    lines = _prose_only(content).splitlines()
    anchors: set[str] = set()
    used: dict[str, int] = {}
    for index, line in enumerate(lines):
        match = ATX_HEADING.match(line)
        heading = match.group(1) if match else ""
        if not heading and index + 1 < len(lines) and line.strip():
            if SETEXT_HEADING.match(lines[index + 1]):
                heading = line.strip()
        if not heading:
            continue
        base = _slug_heading(heading)
        duplicate = used.get(base, 0)
        used[base] = duplicate + 1
        anchors.add(base if duplicate == 0 else f"{base}-{duplicate}")
    return anchors


def _target_problem(
    root: Path,
    document: Path,
    link: MarkdownLink,
    visible_paths: set[Path],
) -> str | None:
    if link.missing_reference is not None:
        return f"reference definition [{link.missing_reference}] is missing"
    destination = link.target.strip()
    parsed = urlsplit(destination)
    if parsed.scheme or parsed.netloc or parsed.path.startswith("/"):
        return None
    if not parsed.path and not parsed.fragment:
        return None

    if parsed.path:
        decoded_path = unquote(parsed.path)
        target = (document.parent / decoded_path).resolve()
    else:
        target = document.resolve()
    if not link_target_is_available(root, target, visible_paths):
        return "target does not exist or is not visible to Git"
    if not parsed.fragment or target.is_dir() or target.suffix.lower() not in {
        ".md",
        ".markdown",
    }:
        return None

    fragment = unquote(parsed.fragment)
    if re.fullmatch(r"L\d+(?:-L\d+)?", fragment, re.IGNORECASE):
        lines = target.read_text(encoding="utf-8").splitlines()
        numbers = [int(value) for value in re.findall(r"\d+", fragment)]
        if numbers and max(numbers) > len(lines):
            return (
                f"line fragment #{fragment} exceeds target length "
                f"({len(lines)} lines)"
            )
        return None
    if fragment.lower() not in heading_anchors(target.read_text(encoding="utf-8")):
        return f"heading fragment #{fragment} does not exist"
    return None


def check_repository(root: Path) -> tuple[int, list[LinkProblem]]:
    root = root.resolve()
    visible_paths = git_visible_paths(root)
    documents = tracked_markdown(root)
    problems: list[LinkProblem] = []
    for document in documents:
        if not document.is_file():
            continue
        content = document.read_text(encoding="utf-8")
        for link in markdown_links(content):
            reason = _target_problem(root, document, link, visible_paths)
            if reason:
                problems.append(
                    LinkProblem(
                        document.relative_to(root),
                        link.line,
                        link.target,
                        reason,
                    )
                )
    return len(documents), problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check local Markdown links and heading fragments."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Git repository to check (defaults to this script's repository)",
    )
    args = parser.parse_args(argv)
    root = args.root.resolve()
    checked, problems = check_repository(root)
    if problems:
        print(f"Found {len(problems)} broken local Markdown links in {checked} files:")
        for problem in problems:
            print(
                f"{problem.document.as_posix()}:{problem.line}: "
                f"'{problem.target}' - {problem.reason}"
            )
        return 1
    print(f"Checked local Markdown links in {checked} files: all targets exist.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
