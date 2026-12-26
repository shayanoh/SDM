#!/usr/bin/env python3
"""Prints the CHANGELOG.md section of one version; the release workflow uses it
as the GitHub release notes.

    scripts/release_notes.py 1.2.3
"""

import re
import sys
from pathlib import Path


def release_notes(changelog: str, version: str) -> str:
    """The body under `## [version]`; ValueError if it is missing or empty."""
    section = re.search(
        rf"^## \[{re.escape(version)}\][^\n]*\n(.*?)(?=^## |\Z)", changelog, re.S | re.M
    )
    body = section.group(1).strip() if section else ""
    if not body:
        raise ValueError(f"CHANGELOG.md has no notes under '## [{version}]'")
    return body


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    changelog = Path(__file__).resolve().parent.parent / "CHANGELOG.md"
    try:
        print(release_notes(changelog.read_text(encoding="utf-8"), argv[0]))
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
