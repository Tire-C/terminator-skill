# Terminator v0.2.0

Orchestration protocol refinement.

This release upgrades the skill instructions themselves — the core product — based on a design
review focused on how agents behave across small, large, and very different repositories.

## Added

- **Proportionality and scope rules.** The protocol now scales with the objective: small,
  low-risk goals compress context scan, discovery, and planning into one quick pass, while
  verification and the final report are never skipped. Discoveries outside the stated objective
  become recommendations, not actions.
- **Plan-presentation rule.** Large, ambiguous, or high-impact objectives get the orchestration
  plan before execution; small unambiguous objectives execute directly.
- **Tool selection rules.** Confirm availability before planning around a tool, prefer
  dedicated over generic tools, keep discovery read-only, parallelize independent steps where
  the environment supports it, and verify with deterministic checks.
- **Report STATUS vocabulary.** `STATUS` is now one of `Complete`, `Partial`, `Blocked`, or
  `Ready`, making reports comparable across runs and environments.

## Improved

- Verification is evidence-bound: success is never reported without at least one concrete
  check, and unverifiable results are stated under LIMITS.
- The compact Tool Registry field names now match the tool discovery guide.
- The specification reflects the refined protocol.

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
