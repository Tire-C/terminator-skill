# Terminator v0.2.1

Quality hardening.

This release closes the residual findings from the pre-launch review: the repository
validator is now covered by its own test suite, and the release snapshot includes the
enriched README.

## Added

- **Validator test suite** (`tests/test_validate_repo.py`): eight unittest cases run the
  validator against synthetic repository fixtures and prove that it catches missing files,
  invalid or unclosed frontmatter, version mismatches, invalid JSON, non-English residue,
  and banned positioning phrases — and that a valid tree passes.
- Continuous integration runs the test suite before repository validation on every push and
  pull request.

## Improved

- The validator lists its own script and test suite among the required repository files.
- The README now ships in release snapshots with the protocol table, a representative run
  report, design principles, and the FAQ.
- The contributing guide documents the test command.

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
