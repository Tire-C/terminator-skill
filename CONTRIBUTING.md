# Contributing

Contributions are welcome.

Useful contribution areas:

- improving agent instruction clarity
- adding examples for new workflow categories
- improving installation notes for different agent environments
- adding validation patterns
- improving safety and confirmation workflows
- documenting tool discovery patterns

## Style

Use clear, professional language. All repository content is written in English.

Keep Terminator universal and environment-adaptive. Avoid references to private tools, personal workflows, or environment-specific assumptions.

## Before opening a pull request

Run the tests and the repository validation from the repository root:

```bash
python -m unittest discover -s tests
python scripts/validate_repo.py
```

The validation checks required files, SKILL.md frontmatter, JSON validity, version
consistency, and the English-only rule; the tests prove the validator itself catches
violations. Both run in continuous integration.
