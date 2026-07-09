#!/usr/bin/env python3
"""Repository validation for the Terminator Agent Skill.

Checks, using only the Python standard library:

1. Required files exist.
2. `skills/terminator/SKILL.md` frontmatter follows the Agent Skills specification.
3. Every JSON file parses, and the skill manifest is consistent.
4. Version numbers agree across SKILL.md, skill.json, and CHANGELOG.md.
5. Public Markdown files contain no obvious non-English residue.
6. No banned positioning phrases remain in public documentation.

Run from the repository root:

    python scripts/validate_repo.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "terminator"

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "install.sh",
    "install.ps1",
    "skills/terminator/SKILL.md",
    "skills/terminator/README.md",
    "skills/terminator/skill.json",
    "docs/SPECIFICATION.md",
    "docs/USAGE.md",
    "docs/TOOL_DISCOVERY.md",
    ".github/workflows/validate.yml",
    "scripts/validate_repo.py",
    "tests/test_validate_repo.py",
]

# Agent Skills spec: lowercase alphanumerics and single hyphens, no leading/trailing hyphen.
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")

# Conservative non-English residue detection for public Markdown files.
ACCENTED_RE = re.compile(r"[àèéìòóùáíúñç]", re.IGNORECASE)
NON_ENGLISH_RE = re.compile(
    r"\b(usa|però|perché|questo|questa|questi|queste|della|nella|"
    r"degli|delle|esempio|obiettivo|utilizzare)\b",
    re.IGNORECASE,
)
BANNED_PHRASES = ["terminal-first"]

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".github"}


def markdown_files() -> list[Path]:
    files = []
    for path in ROOT.rglob("*.md"):
        if not SKIP_DIRS.intersection(part for part in path.parts):
            files.append(path)
    return sorted(files)


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("SKILL.md frontmatter must be closed with ---")
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if line and not line.startswith((" ", "\t")) and ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    metadata_version = re.search(
        r'^\s+version:\s*"?(\d+\.\d+\.\d+)"?\s*$', text[4:end], re.MULTILINE
    )
    if metadata_version:
        fields["metadata.version"] = metadata_version.group(1)
    fields["body"] = text[end + 5 :]
    return fields


def main() -> int:
    errors: list[str] = []

    # 1. Required files.
    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            errors.append(f"missing required file: {relative}")

    # 2. SKILL.md frontmatter.
    skill_md = SKILL_DIR / "SKILL.md"
    frontmatter: dict[str, str] = {}
    if skill_md.is_file():
        try:
            frontmatter = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        except ValueError as exc:
            errors.append(f"SKILL.md: {exc}")
        name = frontmatter.get("name", "")
        description = frontmatter.get("description", "")
        if not NAME_RE.fullmatch(name) or len(name) > 64:
            errors.append(f"SKILL.md: invalid name {name!r}")
        if name != SKILL_DIR.name:
            errors.append("SKILL.md: name must match the parent folder name")
        if not 1 <= len(description) <= 1024:
            errors.append("SKILL.md: description must be 1-1024 characters")
        body_lines = frontmatter.get("body", "").count("\n")
        if body_lines >= 500:
            errors.append(f"SKILL.md: body has {body_lines} lines; keep it under 500")

    # 3. JSON files parse; manifest is consistent.
    manifest: dict = {}
    for path in ROOT.rglob("*.json"):
        if SKIP_DIRS.intersection(part for part in path.parts):
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid JSON ({exc})")
            continue
        if path == SKILL_DIR / "skill.json":
            manifest = data
    if manifest:
        if manifest.get("name") != "terminator" or manifest.get("slug") != "terminator":
            errors.append("skill.json: name and slug must be 'terminator'")
        if manifest.get("entrypoint") != "SKILL.md":
            errors.append("skill.json: entrypoint must be SKILL.md")
        if not SEMVER_RE.fullmatch(str(manifest.get("version", ""))):
            errors.append("skill.json: version must be semantic (X.Y.Z)")

    # 4. Version consistency.
    changelog = ROOT / "CHANGELOG.md"
    if changelog.is_file() and manifest:
        latest = re.search(r"^## (\d+\.\d+\.\d+)", changelog.read_text(encoding="utf-8"), re.MULTILINE)
        if not latest:
            errors.append("CHANGELOG.md: no version heading found")
        elif latest.group(1) != manifest.get("version"):
            errors.append(
                f"version mismatch: CHANGELOG has {latest.group(1)}, "
                f"skill.json has {manifest.get('version')}"
            )
        metadata_version = frontmatter.get("metadata.version")
        if metadata_version and metadata_version != manifest.get("version"):
            errors.append(
                f"version mismatch: SKILL.md metadata has {metadata_version}, "
                f"skill.json has {manifest.get('version')}"
            )

    # 5-6. English-only and positioning checks on public Markdown.
    for path in markdown_files():
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if ACCENTED_RE.search(line) or NON_ENGLISH_RE.search(line):
                errors.append(f"{path.relative_to(ROOT)}:{number}: possible non-English residue")
            for phrase in BANNED_PHRASES:
                if phrase in line.lower():
                    errors.append(f"{path.relative_to(ROOT)}:{number}: banned phrase {phrase!r}")

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print("VALIDATION OK")
    print(f"- required files: {len(REQUIRED_FILES)} present")
    print(f"- skill: {frontmatter.get('name')} v{manifest.get('version')}")
    print(f"- markdown files scanned: {len(markdown_files())}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
