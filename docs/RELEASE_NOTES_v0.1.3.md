# Terminator v0.1.3

Public release polish.

This release makes the repository easier to understand at a glance, strengthens automated
validation, and completes the English-only, vendor-neutral presentation.

## Improved

- README rewritten for a ten-second overview: badges, quickstart, installation verification,
  safety rules, output format, and an example index.
- SKILL.md frontmatter extended with `license` and versioned `metadata`, following the Agent
  Skills specification.
- Skill manifest description and version aligned with the instruction file.

## Added

- `scripts/validate_repo.py`: a single, locally runnable validation covering required files,
  SKILL.md frontmatter rules, JSON validity, version consistency across the package, an
  English-only scan of public documentation, and positioning checks.
- Continuous integration now runs the shared validation script on every push and pull request.

## Fixed

- Removed the last non-English lines from the skill package README and historical release
  notes.
- Renamed the readiness example to `examples/readiness-check.md`.
- Removed the hardcoded version pin from the CI workflow; versions are now checked for
  consistency instead.

## Install

```bash
git clone https://github.com/Tire-C/terminator-skill.git
cp -R terminator-skill/skills/terminator <your-skills-folder>/terminator
```

## Invocation

```text
Use Terminator to <objective>
```

```text
Terminator
```
