# D10 scope note

Date: 2026-10-09

This claim is narrowed to: "stable in this workspace on Windows with Python 3.14.6."

Evidence: the artifact regeneration script completed twice with exit code 0, and the checker reported `byte_equal=true` for all three generated artifacts on both runs. This is a verified local result, not a multi-platform guarantee.

Scope boundary: this does not establish byte-stable generation across operating systems, Python builds, or external tooling. The current evidence supports a single-platform, single-environment claim only.

Historical wording to avoid: "byte-stable across runs" or "fully deterministic across all environments."
