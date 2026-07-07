# Terminator Skill Package

This directory is the installable Agent Skill package. Copy it as-is into the skills folder
used by your agent environment.

## Contents

| File | Role |
|---|---|
| `SKILL.md` | Main instruction file with YAML frontmatter (`name`, `description`) |
| `skill.json` | Optional manifest with version and package metadata |
| `README.md` | This file |

## Invoke

```text
Use Terminator to <objective>
```

```text
Terminator
```

Invoked without an objective, Terminator scans the current context and returns a short
readiness message asking for the goal.

## Verify installation

After installing, ask your agent to list or describe its available skills. A `terminator`
skill should appear, described as an environment-adaptive orchestration skill. Then run a
readiness check by invoking `Terminator` with no objective.

## Output

Terminator reports results in this structure:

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
