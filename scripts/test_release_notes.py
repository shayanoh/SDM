"""Tests for scripts/release_notes.py.

    python3 -m unittest scripts/test_release_notes.py
"""

import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "release_notes", Path(__file__).resolve().parent / "release_notes.py"
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

CHANGELOG = """# Changelog

## [Unreleased]

## [1.10.0] - 2026-01-02

### Added

- new thing

## [1.1.0] - 2026-01-01

- old thing
"""


class ReleaseNotesTests(unittest.TestCase):
    def test_returns_only_the_asked_section(self):
        self.assertEqual(module.release_notes(CHANGELOG, "1.10.0"), "### Added\n\n- new thing")
        self.assertEqual(module.release_notes(CHANGELOG, "1.1.0"), "- old thing")

    def test_missing_or_empty_section_is_an_error(self):
        for version in ("9.9.9", "Unreleased", "1.1"):
            with self.assertRaises(ValueError):
                module.release_notes(CHANGELOG, version)


if __name__ == "__main__":
    unittest.main()
