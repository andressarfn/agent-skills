---
name: andy-ai-first-repo
description: Sets up or audits the AI-first layer of a repository - a short AGENTS.md with verifiable rules and the project's real commands, docs/agents/ files for facts and conventions, and repo skills in .agents/skills/ for procedures, each opened only when a task needs it (progressive disclosure, as in the Tech Leads Club catalog). Modes - new repository, existing repository (gap table, then apply what the user picks) and add a gotcha after a real mistake. A script checks length, placeholders, empty sections, trees, NEVER lines with no alternative, commands against config and CI, every pointer and each repo skill's frontmatter. Use when the user says "cria o AGENTS.md", "prepara o repo para IA", "repositório IA first", "audita o AGENTS.md", "adiciona esse gotcha", "set up AGENTS.md" or "agent instructions". Do NOT use to create a Makefile or build tooling, to scaffold application code, to write a CLAUDE.md, or for a judged harness audit (use harness-eval).
license: CC-BY-4.0
metadata:
  author: Andressa Ribeiro - github.com/andressarfn
  version: 1.2.0
---

# Andy AI-First Repo

Give any coding agent the few facts it cannot read from the code, in a short file it follows, and keep the detail one hop away.

## Purpose

Make a repository AI-first: `AGENTS.md` is the only file every agent loads on every task, so it holds limits, commands and pointers, and nothing the code or the linter already says. Everything longer is one hop away: facts and conventions in `docs/agents/<topic>.md`, procedures as repo skills in `.agents/skills/<name>/`, each read only when its trigger matches the task.

## Overview

```
Level 1  AGENTS.md                              always loaded   limits, commands, pointers; under 100 lines
Level 2  docs/agents/<topic>.md                 on demand       facts and conventions (testing, architecture, stack)
Level 2  .agents/skills/<name>/SKILL.md         on demand       a procedure with steps (migration, release)
Level 3  .agents/skills/<name>/references/      on demand       the procedure's detail, read when SKILL.md says
         code, config, CI                       by the agent    never copied into AGENTS.md, docs or skills
```

| Mode | Starts when | Ends with |
| --- | --- | --- |
| New repository | no `AGENTS.md` and the folder is empty or nearly | AGENTS.md and any confirmed docs/agents files or repo skills, validated |
| Existing repository | the repo has code, or an `AGENTS.md` already exists | a gap table, then only the changes the user picked, validated |
| Add a gotcha | the user reports a trap that cost time | one gotcha line, or a pointer to the detail, validated |

## Rules

1. **Verifiable or deleted.** Every line passes the four tests in `references/agents-md.md`. "Keep quality high" is not a rule; "the test and lint commands in Commands pass before finishing" is.
2. **Real commands only.** Each command comes from the project's config or CI, with that file in the Source column. A command nobody could confirm is marked `unverified`. Never invent one.
3. **Facts you look up, decisions you ask.** Read the repo before asking; ask only what the code cannot answer, at most two questions a round, each with options and your recommendation.
4. **Show before writing.** No file is created or overwritten without showing the content or the diff and getting the user's yes.
5. **No trees, no generated text, no vague advice, no one-off task instructions, no copies of the README, no placeholders.** They go stale or say nothing checkable.
6. **PRDs and design docs live outside the repo.** AGENTS.md names their space (such as Notion) as the source of truth, and `.prd/` and `.design/` drafts are git-ignored.
7. **Every NEVER names what to do instead,** and no section passes about 20 lines; a longer one moves to `docs/agents/`.
8. **Rules in AGENTS.md, facts in `docs/agents/`, procedures in `.agents/skills/`, systems in connectors.** AGENTS.md guides before the work; tests, lint and CI correct after, so it points to their commands as the check.
9. **Gotchas come from real mistakes.** None are written in advance.

## Instructions

1. **Pick the mode** from the Overview table. When unsure, list the folder and ask.
2. **Read that mode's reference to the end** before acting: `references/new-repo.md`, `references/existing-repo.md` or `references/gotchas.md`.
3. **Write with the shared references:** `references/agents-md.md` for what goes in AGENTS.md, `references/progressive-disclosure.md` for what moves to `docs/agents/` and what becomes a repo skill.
4. **Validate** with the script below until it exits 0.
5. **Report** as the Output section says, and stop.

## Quick Start

```bash
python3 "<skill-dir>/scripts/validate_agents_md.py" <repo-root>
```

Exit codes: `0` pass (warnings may remain), `1` errors to fix, `2` no AGENTS.md at the root.

## Scripts

Resolve `<skill-dir>` as the directory containing this `SKILL.md`. Run the script rather than read it: each message names the line and what to change. On Windows, where `python3` may be the Microsoft Store alias, run `python` or `py -3`.

| When | Command |
| --- | --- |
| Before showing a new or changed AGENTS.md | `validate_agents_md.py <repo-root>` |
| Auditing an existing repo, to seed the gap table | `validate_agents_md.py <repo-root>` |
| After writing any docs/agents file | `validate_agents_md.py <repo-root>` |

It only reads files. It never runs the project's commands. For a nested `AGENTS.md` in a large module, run it with the module folder as root.

## Requires

| Needs | For | Without it |
| --- | --- | --- |
| Python 3.8+ (standard library only) | the validator | check the list in `references/agents-md.md` by hand, and say the script did not run |
| read access to the repo | the survey and the command sources | ask the user to paste the config and CI files |

## Output

Lead with the result. List the files created or changed, the commands still `unverified` and what would confirm each, the decisions you made yourself marked `decided by you`, the gaps the user skipped, and the validator's last result. Headings in AGENTS.md stay in English; prose follows the user; identifiers are never translated.

## When to Use

- "Cria o AGENTS.md desse repo" / "prepara esse repositório para IA" / "repositório IA first"
- "Audita o nosso AGENTS.md" / "o AGENTS.md está grande demais"
- "Adiciona esse gotcha" after a trap cost time
- Moving detail out of an oversized AGENTS.md into `docs/agents/`, or a procedure into a repo skill

Not for Makefiles or build tooling, scaffolding application code, a CLAUDE.md, or a judged harness audit (use `harness-eval`).

## Common Use Cases

| Situation | What to do |
| --- | --- |
| Empty folder for a new service | New repository mode: interview, then AGENTS.md with the commands marked `unverified` until their config exists |
| AGENTS.md of 300 lines | Existing repository mode: the gap table proposes what to cut and what to move to `docs/agents/` |
| A 25-line release procedure in AGENTS.md | Propose a repo skill in `.agents/skills/release/` and leave one pointer under Skills |
| A CLAUDE.md that repeats AGENTS.md | Propose merging what is unique into AGENTS.md; delete nothing without a yes |
| Repo uses andy-spec | Add a Docs pointer to `docs/refinement/decisions.md` |
| "O teste de integração quebrou por causa do fuso" | Add a gotcha mode: one line in Gotchas, or a pointer when the fix needs more than two lines |

## Best Practices

- **Write the trigger, not just the path.** "Read when adding an integration test" lets the agent skip the file on every other task.
- **One section per pointer.** Point to a heading, so the agent reads that section only.
- **Name the test layer.** Say which kind of test proves which kind of change; spec and plan skills read AGENTS.md for exactly this.
- **Delete before you add.** A line nobody follows costs every task.
- **Run harness-eval later** for redundancy and usefulness scores once the repo has a few months of agent use.

## Examples

### Example 1: New repository

User says: "cria um repo IA first para o serviço de notificações"

Actions: list the folder (empty), interview round 1 (what it is, who uses it, database, solo or team, with a stack proposal), round 2 (shape and commit convention), draft AGENTS.md with commands marked `unverified`, run the validator, show it, write it on the user's yes.

Result: a 60-line AGENTS.md, no docs/agents files yet, and a summary saying the four commands become verifiable once `pyproject.toml` exists.

### Example 2: Existing repository

User says: "audita o AGENTS.md desse repo"

Actions: survey AGENTS.md, CI and config, run the validator, build the gap table (a folder tree, a command missing from CI, 40 lines of testing detail), ask which rows to apply.

Result: the user picks rows 1 and 3; the tree is deleted, the testing detail moves to `docs/agents/testing.md` with a pointer, and the command row is left as it was and reported.

### Example 3: Add a gotcha

User says: "adiciona esse gotcha: os testes falham fora de UTC"

Actions: check the trap is real (the user hit it), write one line under Gotchas with what happens and what to do instead, run the validator.

Result: "Tests fail outside UTC. Run the test command with `TZ=UTC`."

## Troubleshooting

**Command not found in config or CI** - confirm the real command with the user and name its source, or mark it `unverified`. Never add it to a config file to make the check pass.

**Pointer to a missing section** - the doc's heading was renamed. Fix the pointer or the heading so they match exactly.

**Over 150 lines** - apply the four tests first, then move whole topics to `docs/agents/` as `references/progressive-disclosure.md` says.

**Orphan docs/agents file or repo skill** - add a pointer with a trigger, or ask whether to delete it.

**docs/agents file looks like a procedure** - five or more numbered steps belong in a repo skill. Propose moving them to `.agents/skills/<name>/`.

## Resources

- `references/agents-md.md` - the AGENTS.md structure, the four tests and the conventions to state. Read before writing or reviewing AGENTS.md.
- `references/progressive-disclosure.md` - the levels, when a topic moves to `docs/agents/`, when it becomes a repo skill, the pointer formats. Read before creating or moving a docs/agents file or a repo skill.
- `references/new-repo.md`, `references/existing-repo.md`, `references/gotchas.md` - each mode step by step. Read the one the mode points to, to the end.
- `assets/AGENTS.template.md`, `assets/agents-doc-template.md`, `assets/repo-skill-template.md` - starting files.
- `scripts/validate_agents_md.py` - the deterministic check in the Scripts table.
