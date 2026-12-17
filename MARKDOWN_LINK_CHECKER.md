# Local Markdown link checker

The dependency-free checker at `scripts/check_markdown_links.py` validates
repository-local links in tracked and non-ignored untracked Markdown files. CI
runs it with:

```sh
python scripts/check_markdown_links.py
```

The checker can be reused against another Git checkout without copying or
editing the implementation:

```sh
python /path/to/production-agentic-ai/scripts/check_markdown_links.py --root /path/to/checkout
```

It reports the source file, one-based line number, target, and failure reason;
a nonzero exit status indicates at least one invalid local target. It checks:

- Relative Markdown file and directory links.
- Inline links, reference-style links, and local `href`/`src` links in HTML.
- Local image references, whether written as Markdown images or HTML `img`
  elements.
- GitHub-style heading fragments in Markdown files, including duplicate-heading
  suffixes, and `#L<number>` / `#L<start>-L<end>` line fragments.
- Whether a target is tracked or is a non-ignored, untracked Git path. A
  directory is considered available when it contains a visible Git path.

The checker deliberately does not request external URLs. This keeps CI
deterministic and independent of network availability, rate limits, credentials,
and third-party outages. External URLs are outside its validation scope.

Code inside fenced or indented code blocks, inline code spans, HTML comments,
and HTML `pre`/`code` elements is ignored to avoid reporting examples as links.
The implementation is a focused standard-library Markdown link scanner, not a
complete CommonMark parser. It does not validate fragments in non-Markdown
targets, HTML element IDs, root-relative website paths, or every edge case in
Markdown extensions. Heading-fragment validation follows common GitHub slug
behavior, but uncommon heading markup may require manual verification.
