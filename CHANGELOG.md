# Changelog

## 0.1.3 - 2026-07-07

Public release polish.

- Rewrote the README around a ten-second overview: badges, quickstart, verification steps,
  safety rules, and example index.
- Added `license` and versioned `metadata` to the SKILL.md frontmatter per the Agent Skills
  specification.
- Added `scripts/validate_repo.py`: required files, frontmatter rules, JSON validity, version
  consistency, English-only documentation checks, and positioning checks.
- Replaced the inline CI checks with the shared validation script and updated the workflow
  actions.
- Removed the last non-English lines from the skill package README and historical release
  notes.
- Renamed the readiness example to `examples/readiness-check.md`.
- Aligned the skill manifest description and version with the skill instruction file.

## 0.1.2 - 2026-06-14

Package format fix.

- Added required YAML metadata to the main instruction file.
- Improved discovery by compatible agent environments.
- Added repository validation for required metadata.
- Updated documentation for the installable package format.

## 0.1.1 - 2026-06-14

Compatibility wording update.

- Clarified Terminator as an environment-adaptive orchestration skill for compatible AI agent environments.
- Removed terminal-only positioning from public documentation.
- Made public-facing repository content fully English.
- Updated the skill manifest version to 0.1.1.

## 0.1.0 - 2026-06-14

Initial public release.

- Added Terminator skill instructions.
- Added portable skill structure.
- Added installation scripts.
- Added specification, usage guide, discovery guide, and examples.
