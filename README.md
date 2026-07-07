<h1 align="center">Terminator</h1>

<p align="center">
  <strong>Give it a goal. It builds and runs the multi-tool workflow.</strong>
</p>

<p align="center">
  <a href="https://github.com/Tire-C/terminator-skill/releases"><img src="https://img.shields.io/github/v/release/Tire-C/terminator-skill?color=blue" alt="Latest release"></a>
  <a href="https://github.com/Tire-C/terminator-skill/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/Tire-C/terminator-skill/validate.yml?label=validate" alt="Validation status"></a>
  <img src="https://img.shields.io/badge/Agent%20Skills-open%20standard-blueviolet" alt="Agent Skills open standard">
  <img src="https://img.shields.io/badge/dependencies-none-green" alt="No dependencies">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT License"></a>
</p>

**Terminator** is an environment-adaptive orchestration skill for AI agents. You state the
objective; Terminator scans the context, discovers the tools that actually exist in your
environment, plans the workflow, coordinates execution, resolves blockers, verifies the result,
and reports back in a fixed, scannable format.

```text
Goal → Context Scan → Tool Discovery → Tool Registry → Plan → Orchestration → Execution → Verification → Report
```

## Why Terminator exists

Modern agent environments are crowded: skills, MCP servers, CLI tools, plugins, project
scripts, build and test commands. For a multi-step goal, the hard part is no longer any single
tool — it is choosing the right tools, sequencing them, handling what breaks, and proving the
result. Terminator packages that orchestration discipline as a portable Agent Skill: one stable
protocol that adapts to whatever each environment actually provides.

- **Environment-adaptive** — it discovers what is available and authorized, never assuming a
  fixed toolset.
- **Plan-first** — the workflow is designed before execution, with fallbacks per phase.
- **Verified** — every objective ends with concrete checks and an honest list of limits.

## Quickstart

**1. Install.** Copy the skill package into the skills folder used by your agent environment:

```bash
git clone https://github.com/Tire-C/terminator-skill.git
cp -R terminator-skill/skills/terminator <your-skills-folder>/terminator
```

Or use the included installers with your destination of choice:

```bash
bash install.sh ~/.ai/skills          # macOS / Linux
```

```powershell
.\install.ps1 -Destination "$HOME\.ai\skills"   # Windows PowerShell
```

Skill-aware environments that install from a repository URL can also be pointed directly at
`https://github.com/Tire-C/terminator-skill`. Reload the agent session after installation.

**2. Invoke** with a clear objective:

```text
Use Terminator to audit this project, fix the main blockers, and verify the result.
```

**3. Verify the installation.** Ask your agent to list its available skills — `terminator`
should appear. Then run a readiness check by invoking it without an objective:

```text
Terminator
```

It scans the current context and answers with a short readiness message asking for the goal.

## What it orchestrates

Terminator coordinates whatever operational capabilities the current environment exposes,
including:

| Category | Examples |
|---|---|
| Agent capabilities | local skills, internal agent tools, plugins |
| Integrations | MCP servers, research and document tools |
| System | CLI tools, local scripts, shell commands |
| Project | build tools, test runners, project scripts, validation tools |
| Quality | diagnostics, security checks, structural validation |

Every environment is different. Terminator builds its Tool Registry from what actually exists
and is authorized — it never fakes a capability.

## Safety rules

- Destructive, irreversible, privileged, credential-related, or mass-modification actions
  require explicit user confirmation before execution.
- Changes are minimal and reversible where possible; valuable files are backed up before risky
  edits.
- Secrets and credentials are never exposed in output.
- Blockers that need private authorization (logins, tokens, permissions) are handed back to the
  user instead of being worked around.

## Output format

Every run ends with a concise operational report:

```text
STATUS:
OBJECTIVE:
CONTEXT:
TOOLS ORCHESTRATED:
ACTIONS:
VERIFICATION:
LIMITS:
NEXT STEP:
```

## Examples

| Example | Objective |
|---|---|
| [Project recovery](examples/project-recovery.md) | Inspect a repository, fix the main blocker, verify it runs |
| [Research workflow](examples/research-workflow.md) | Research a topic and produce a structured paper draft |
| [Document generation](examples/document-generation.md) | Build a professional presentation from local sources |
| [Readiness check](examples/readiness-check.md) | Invoke with no objective and get a context-aware readiness reply |

More patterns in the [usage guide](docs/USAGE.md).

## Repository structure

```text
terminator-skill/
├─ skills/terminator/     # installable skill package (SKILL.md, skill.json, README.md)
├─ docs/                  # specification, usage guide, tool discovery guide, release notes
├─ examples/              # worked orchestration examples
├─ scripts/               # repository validation (validate_repo.py)
├─ install.sh             # macOS/Linux installer
├─ install.ps1            # Windows installer
└─ .github/workflows/     # continuous validation
```

The installable package is `skills/terminator/`; its main instruction file is
`skills/terminator/SKILL.md`, which starts with the YAML frontmatter (`name`, `description`)
defined by the [Agent Skills open standard](https://agentskills.io/specification).

## Validation

The repository validates itself locally and in CI:

```bash
python scripts/validate_repo.py
```

Checks: required files, SKILL.md frontmatter rules, JSON validity, version consistency across
`SKILL.md`, `skill.json`, and the changelog, and an English-only scan of public documentation.

## Documentation

- [Specification](docs/SPECIFICATION.md)
- [Usage guide](docs/USAGE.md)
- [Tool discovery](docs/TOOL_DISCOVERY.md)
- [Changelog](CHANGELOG.md)
- [Release notes](docs/)

## Contributing and issues

Contributions are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md) and run
`python scripts/validate_repo.py` before opening a pull request. Report bugs and request
features through [GitHub issues](https://github.com/Tire-C/terminator-skill/issues); report
vulnerabilities according to [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE)
