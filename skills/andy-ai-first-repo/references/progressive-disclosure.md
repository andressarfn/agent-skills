# Progressive disclosure

AGENTS.md is paid for on every task. A docs/agents file or a repo skill is paid for only when its trigger matches. Put each fact on the cheapest level that still gets it read when it matters. The layout follows the Tech Leads Club catalog: AGENTS.md, then skills, then each skill's `references/`.

## Contents

- [The levels](#the-levels)
- [Fact or procedure](#fact-or-procedure)
- [When a topic leaves AGENTS.md](#when-a-topic-leaves-agentsmd)
- [Pointer format](#pointer-format)
- [Writing a docs/agents file](#writing-a-docsagents-file)
- [Writing a repo skill](#writing-a-repo-skill)
- [What never moves](#what-never-moves)

## The levels

| Level | File | Holds | Loaded |
| --- | --- | --- | --- |
| 1 | `AGENTS.md` | limits, commands, one-line conventions, pointers | on every task; under 100 lines, never over 150 |
| 2 | `docs/agents/<topic>.md` | facts and conventions: testing, architecture, stack, data | when a Docs pointer's trigger matches the task |
| 2 | `.agents/skills/<name>/SKILL.md` | a procedure with steps: a migration, a release | when the task matches the skill's description or its Skills pointer |
| 3 | `.agents/skills/<name>/references/*.md` | the procedure's long detail | only when the skill's SKILL.md says to read it |
| - | code, config, CI | the truth | read by the agent itself, never copied into the levels above |

**Skill folder.** Use `.agents/skills/`. If the repo already keeps skills in `.claude/skills/` or `.cursor/skills/`, keep that folder instead of starting a second one. The validator reads all three.

**Nested AGENTS.md (optional).** A large module with its own commands or rules may have its own `AGENTS.md` in its folder, which agents read when they work there. Use it only when the module truly differs; the default is one root file. A nested file follows the same rules and is checked by running the validator with the module folder as root.

`docs/agents/` holds only what agents need. Product and user docs stay in `docs/`; a pointer may name one of them when it is the source of truth, without copying it.

## Fact or procedure

| It answers | It is | It goes to |
| --- | --- | --- |
| "What is true here?" (which layer a test lives in, how modules talk) | a fact or convention | `docs/agents/<topic>.md` |
| "How do I do this, step by step?" (run a migration, cut a release) | a procedure | `.agents/skills/<name>/` |

A docs/agents file with a numbered list of five steps or more is a procedure in the wrong place; the validator warns about it.

## When a topic leaves AGENTS.md

Move a topic when any of these holds:

- A section passes about 20 lines. It moves whole, and one pointer line stays.
- A convention needs more than two lines (a testing strategy, an architecture with flows, a security checklist).
- It matters only for some tasks (migrations, a payment provider, the event bus).
- AGENTS.md passes 100 lines after the four tests are applied.

Then pick the destination with the table above. Keep in AGENTS.md: the limits, the commands, the one-line conventions and the pointers. Create a file or a skill only when there is confirmed content for it; never an empty or placeholder one, and never a procedure the team does not run.

## Pointer format

One line per pointer. Facts go under `## Docs`, procedures under `## Skills`:

```
- Integration tests: `docs/agents/testing.md`, section "Real database". Read when adding or changing a test that touches the database.
- Migrations: `.agents/skills/db-migration/SKILL.md`. Use when adding or changing a database migration.
```

- **Path** in backticks, relative to the repo root.
- **Section** in double quotes, matching a heading in that file exactly. Docs pointers only; leave it out when the whole file applies.
- **Trigger** starting with "Read when" (Docs) or "Use when" (Skills), naming the kind of task. The validator requires it.

Some agents load repo skills by their description on their own; the pointer makes the skill reachable for the ones that do not. Any fact must be reachable from AGENTS.md in at most two reads.

## Writing a docs/agents file

Start from `assets/agents-doc-template.md`.

- First line under the title: one sentence on when to read it, matching the pointer's trigger.
- One `##` heading per subtopic, so pointers can name a section.
- The four tests from `agents-md.md` apply to every line here too.
- No trees, no generated lists, no placeholders, no copies of the README, no step-by-step procedures.

## Writing a repo skill

Start from `assets/repo-skill-template.md`.

- **Folder and name:** `.agents/skills/<name>/SKILL.md`, kebab-case, and the frontmatter `name` matches the folder.
- **Description:** what it does, then "Use when" with the tasks or phrases that call it, then "Do NOT use for" the nearest task it does not cover. Agents decide to load it from this line alone.
- **Body:** numbered steps with the exact commands from AGENTS.md's Commands table, the stop points where the ASK FIRST list applies, and how to check the result.
- **references/:** detail that only some steps need, each named in SKILL.md with "Read when". Keep SKILL.md under 500 lines.
- For a large skill, design it with the TLC `skill-architect` and score it with `skill-validator`.

## What never moves

- The limits (ALWAYS, ASK FIRST, NEVER): an agent must see them before every task.
- The test and lint commands: every task ends with them.
- Gotchas of one line: they are short, and the trap can hit any task.
