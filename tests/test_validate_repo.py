#!/usr/bin/env python3
"""Tests for scripts/validate_repo.py against synthetic repository fixtures."""
from __future__ import annotations

import io
import json
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import validate_repo  # noqa: E402

FRONTMATTER = """---
name: terminator
description: Test description.
license: MIT
metadata:
  version: "9.9.9"
---

# Body
"""

MANIFEST = {
    "name": "terminator",
    "slug": "terminator",
    "version": "9.9.9",
    "entrypoint": "SKILL.md",
}


def build_fixture(root: Path) -> None:
    """Create a minimal repository tree that passes validation."""
    for relative in validate_repo.REQUIRED_FILES:
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("placeholder\n", encoding="utf-8")
    (root / "skills/terminator/SKILL.md").write_text(FRONTMATTER, encoding="utf-8")
    (root / "skills/terminator/skill.json").write_text(json.dumps(MANIFEST), encoding="utf-8")
    (root / "CHANGELOG.md").write_text("# Changelog\n\n## 9.9.9 - 2026-01-01\n", encoding="utf-8")


class ValidateRepoTests(unittest.TestCase):
    def setUp(self) -> None:
        self._original_root = validate_repo.ROOT
        self._original_skill_dir = validate_repo.SKILL_DIR
        self._tmp = tempfile.mkdtemp()
        self.root = Path(self._tmp)
        build_fixture(self.root)
        validate_repo.ROOT = self.root
        validate_repo.SKILL_DIR = self.root / "skills" / "terminator"

    def tearDown(self) -> None:
        validate_repo.ROOT = self._original_root
        validate_repo.SKILL_DIR = self._original_skill_dir
        shutil.rmtree(self._tmp, ignore_errors=True)

    def run_validator(self) -> tuple[int, str]:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = validate_repo.main()
        return code, buffer.getvalue()

    def test_valid_fixture_passes(self) -> None:
        code, output = self.run_validator()
        self.assertEqual(code, 0, output)
        self.assertIn("VALIDATION OK", output)

    def test_missing_required_file_fails(self) -> None:
        (self.root / "LICENSE").unlink()
        code, output = self.run_validator()
        self.assertEqual(code, 1)
        self.assertIn("missing required file: LICENSE", output)

    def test_invalid_frontmatter_name_fails(self) -> None:
        skill = self.root / "skills/terminator/SKILL.md"
        skill.write_text(
            FRONTMATTER.replace("name: terminator", "name: Terminator"), encoding="utf-8"
        )
        code, output = self.run_validator()
        self.assertEqual(code, 1)
        self.assertIn("invalid name", output)

    def test_unclosed_frontmatter_fails(self) -> None:
        skill = self.root / "skills/terminator/SKILL.md"
        skill.write_text("---\nname: terminator\n", encoding="utf-8")
        code, output = self.run_validator()
        self.assertEqual(code, 1)
        self.assertIn("frontmatter", output)

    def test_version_mismatch_fails(self) -> None:
        (self.root / "CHANGELOG.md").write_text(
            "# Changelog\n\n## 1.0.0 - 2026-01-01\n", encoding="utf-8"
        )
        code, output = self.run_validator()
        self.assertEqual(code, 1)
        self.assertIn("version mismatch", output)

    def test_invalid_json_fails(self) -> None:
        (self.root / "skills/terminator/skill.json").write_text("{not json", encoding="utf-8")
        code, output = self.run_validator()
        self.assertEqual(code, 1)
        self.assertIn("invalid JSON", output)

    def test_non_english_residue_fails(self) -> None:
        (self.root / "docs/USAGE.md").write_text("Questo testo non passa.\n", encoding="utf-8")
        code, output = self.run_validator()
        self.assertEqual(code, 1)
        self.assertIn("non-English residue", output)

    def test_banned_phrase_fails(self) -> None:
        (self.root / "docs/USAGE.md").write_text("A terminal-first tool.\n", encoding="utf-8")
        code, output = self.run_validator()
        self.assertEqual(code, 1)
        self.assertIn("banned phrase", output)


if __name__ == "__main__":
    unittest.main()
