# Progressive disclosure

AGENTS.md is paid for on every task. A docs/agents file is paid for only when its trigger matches. Put each fact on the cheapest level that still gets it read when it matters.

## Contents

- [The three levels](#the-three-levels)
- [When a topic moves to docs/agents](#when-a-topic-moves-to-docsagents)
- [Pointer format](#pointer-format)
- [Writing a docs/agents file](#writing-a-docsagents-file)
- [What never moves](#what-never-moves)

## The three levels

| Level | File | Loaded | Budget |
| --- | --- | --- | --- |
| 1 | `AGENTS.md` | on every task | under 100 lines, never over 150 |
| 2 | `docs/agents/<topic>.md` | when a pointer's trigger matches the task | one topic per file; split when a file serves two triggers |
| 3 | code, config, CI | read by the agent itself | never copied into levels 1 or 2 |

**Nested AGENTS.md (optional).** A large module with its own commands or rules may have its own `AGENTS.md` in its folder, which agents read when they work there. Use it only when the module truly differs; the default is one root file plus `docs/agents/`. A nested file follows the same rules and is checked by running the validator with the module folder as root.

`docs/agents/` holds only what agents need. Product and user docs stay in `docs/`; a pointer may name one of them when it is the source of truth, without copying it.

## When a topic moves to docs/agents

Move a topic when any of these holds:

- A section passes about 20 lines. It moves whole, and one pointer line stays.
- A convention needs more than two lines (a testing strategy, an architecture with flows, a security checklist).
- It matters only for some tasks (migrations, a payment provider, the event bus).
- AGENTS.md passes 100 lines after the four tests are applied.

Keep in AGENTS.md: the limits, the commands, the one-line conventions and the pointers. Common topics: `testing.md`, `architecture.md`, `security.md`, `data.md`, `integrations.md`. Create a file only when there is confirmed content for it; never an empty or placeholder file.

## Pointer format

One line per pointer, under `## Docs`:

```
- Integration tests: `docs/agents/testing.md`, section "Real database". Read when adding or changing a test that touches the database.
```

- **Path** in backticks, relative to the repo root.
- **Section** in double quotes, matching a heading in that file exactly. Leave it out only when the whole file applies.
- **Trigger** starting with "Read when", naming the kind of task. The validator requires it.

A docs/agents file may point to another one, but only one hop: the agent should reach any fact from AGENTS.md in at most two reads.

## Writing a docs/agents file

Start from `assets/agents-doc-template.md`.

- First line under the title: one sentence on when to read it, matching the pointer's trigger.
- One `##` heading per subtopic, so pointers can name a section.
- The four tests from `agents-md.md` apply to every line here too.
- No trees, no generated lists, no placeholders, no copies of the README.

## What never moves

- The limits (ALWAYS, ASK FIRST, NEVER): an agent must see them before every task.
- The test and lint commands: every task ends with them.
- Gotchas of one line: they are short, and the trap can hit any task.
