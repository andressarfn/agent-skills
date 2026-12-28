# AGENTS.md

What goes in the one file every agent loads on every task, and how to check each line.

## Contents

- [Principles](#principles)
- [What goes in and what stays out](#what-goes-in-and-what-stays-out)
- [Where a rule belongs](#where-a-rule-belongs)
- [The four tests](#the-four-tests)
- [Structure](#structure)
- [Commands](#commands)
- [Conventions to state when they apply](#conventions-to-state-when-they-apply)
- [Manual checklist](#manual-checklist)

## Principles

- **Short.** Target under 100 lines, never more than 150. Move facts to `docs/agents/` and procedures to `.agents/skills/` (see `progressive-disclosure.md`).
- **Verifiable.** Every rule can be checked by reading a diff or running a command.
- **Exact commands.** Each one is read from the project's config or CI. Never invent one.
- **No trees, no generated lists.** Folder structures and lists copied from code go stale.
- **No duplicates.** Do not restate what the linter enforces or what the README says.
- **No placeholders.** Remove every angle-bracket placeholder, comment, TODO and empty section before finishing.
- **Written from real mistakes.** Gotchas are added when a trap has cost time (see `gotchas.md`).
- **Guidance before, correction after.** AGENTS.md guides the agent before it acts; tests, lint and CI catch what slipped after. Point to the test and lint commands as the check instead of restating what they enforce.

## What goes in and what stays out

| Goes in | Stays out |
| --- | --- |
| Exact commands, with the flags the project uses | Folder trees and lists of paths |
| The project's tools (which runner, which test tool) | Text generated from the code |
| Rules someone can check in a diff or a run | Vague advice ("write clean code") |
| Short real examples, a line or two, from this repo | Instructions for one task (they go in the ticket or the prompt) |
| Pointers to `docs/agents/` and `.agents/skills/` | Anything the README already says |

## Where a rule belongs

| It is | It goes to |
| --- | --- |
| A rule that applies to every task | AGENTS.md |
| A fact or convention one kind of task needs (testing, architecture, stack) | `docs/agents/<topic>.md`, with a pointer under Docs |
| A procedure with steps (release, migration) | a repo skill in `.agents/skills/<name>/`, with a pointer under Skills |
| Access to an external system (tracker, database, cloud) | a connector |

A procedure found in AGENTS.md during an audit is a gap row: propose turning it into a repo skill and leaving one pointer behind. The same holds for a procedure found in a docs/agents file.

## The four tests

Every line must pass all four.

1. **Followed?** Does anyone follow it today? If not, delete it.
2. **Discoverable?** Would the agent find it by reading the code or running the linter? If so, do not write it.
3. **Verifiable?** Can someone check it was followed? If not, rewrite it until they can.
4. **Stable?** Does it change every week? If so, it does not belong here; sprint goals and current tasks go to the tracker.

## Structure

Start from `assets/AGENTS.template.md`. Sections, in this order:

| Section | Holds | Omit when |
| --- | --- | --- |
| Title + one line | what it is, who uses it, the problem it solves | never |
| Limits | ALWAYS, ASK FIRST, NEVER lists | never |
| Commands | task, exact command, source file | never; at least test and lint |
| Architecture | 3 to 5 lines on the shape the user confirmed | the shape is unknown |
| Conventions | only the rules below that apply | none apply |
| Sources of truth | where PRDs and design docs live, with the link | never in a repo that uses tlc-prd or tlc-discover; see below |
| Docs | one pointer per docs/agents topic | no docs/agents files yet |
| Skills | one pointer per repo skill | no repo skills yet |
| Gotchas | one line per real trap | no trap has happened yet |

Delete any section that does not apply. Never leave an empty heading.

Default limits, kept only when the user agrees:

- **ALWAYS:** run the test and lint commands from Commands before finishing a task, and both must pass; write or update a test for every change in behavior.
- **ASK FIRST:** changing the database schema or adding a migration; adding a dependency; touching credentials or secrets; changing the architecture or project shape.
- **NEVER:** push directly to `main` (open a pull request instead); put secrets or personal data in code, logs or tests (read secrets from environment variables, use fake data in tests).

Every NEVER line names what to do instead, so the agent is not left without a path.

## Sources of truth

PRDs and design docs (TDDs) do not live in the repository. The source of truth is an external space, such as a Notion space, with one page for PRDs and one for design docs, and AGENTS.md names it in one line:

```
## Sources of truth
- PRDs and design docs (TDD) do not live in this repository. The source of truth is the Notion space https://www.notion.so/..., under "PRDs" and "Design docs" (one child page per document; each design doc links its PRD). Local copies in `.prd/` and `.design/` are git-ignored and not versioned.
```

- **Layout of the space:** one page "PRDs" and one page "Design docs", each with one child page per document. Each design doc links the PRD it answers, so a ticket can reach both.

- **Why:** tlc-prd writes drafts to `.prd/<slug>.md` and tlc-discover to `.design/<name>.md`. Once a draft is published to the space, the space is the version people review. tlc-tickets reads AGENTS.md and puts the link in each ticket's Source.
- **Ask for the link** in the interview or the survey. Never guess one. If the space does not exist yet, write `link pending` in place of the link and list it as a gap in the summary.
- **Ignore the drafts:** propose `.prd/` and `.design/` in `.gitignore`, created only after the user's yes.
- **Never copy** the PRD or design doc into AGENTS.md or `docs/agents/`. Point to it.

## Commands

The table has three columns: `Task`, `Command`, `Source`.

- **Source** is the file the command was read from: `package.json`, `pyproject.toml`, `Makefile`, `Taskfile.yml`, `justfile`, `tox.ini`, `noxfile.py` or a CI file such as `.github/workflows/ci.yml` or `.gitlab-ci.yml`. The README is not a source.
- A command the user confirmed but no file holds yet gets `unverified` in Source. The summary says what would confirm it (usually: the config file is created).
- Use the stack's own runner exactly as the config defines it: `npm run test` only when `package.json` has a `test` script; `make lint` only when the Makefile has a `lint` target.
- Keep one command per task. When the config offers several ways to run, keep the one CI uses.
- This skill never creates a Makefile or another runner to make a command exist.

## Conventions to state when they apply

Write only the ones the project follows, each in a short line.

- **Tests:** every behavior change has a test. Pure logic gets a unit test. Anything crossing a boundary (database, HTTP, queue) gets an integration test with a real dependency. Mock only third-party services and the clock. Never mock the unit under test. A bug fix starts with a test that fails on the bug. Name the layer each kind of test lives in, because spec and plan skills (andy-spec, tlc-spec-lean) read AGENTS.md to decide where a rule is proven.
- **Commits:** Conventional Commits in English, title up to 72 characters, one commit per logical change.
- **Pull requests:** title `type/short-task`, for example `feat/cancel-order`.
- **Security:** secrets come from environment variables or the project's secret store. `.env` is git-ignored; `.env.example` is committed with names only. Validate input at the boundary. Use parameterized queries. Never disable TLS checks, not even in tests. Changes to auth or encryption: ask first.
- **Style:** follow the language's standard style guide and the linter. Do not reformat files you did not change.

When a convention needs more than two lines, it moves to `docs/agents/<topic>.md` with a pointer.

## Manual checklist

Use when the validator cannot run.

- [ ] Under 100 lines (never over 150)
- [ ] No angle-bracket placeholder, HTML comment, TODO or TBD outside code
- [ ] No heading without content under it
- [ ] No folder tree
- [ ] No section over 20 lines; longer ones moved to `docs/agents/`
- [ ] Every NEVER line names what to do instead
- [ ] Every command has a Source file that defines it, or says `unverified`
- [ ] Every path in AGENTS.md exists; every quoted section exists in its file
- [ ] Every Docs pointer has a "Read when" trigger
- [ ] Every docs/agents file and repo skill has a pointer from AGENTS.md
- [ ] Sources of truth has a link (or `link pending`), and `.prd/` and `.design/` are in `.gitignore`
- [ ] Every repo skill has a SKILL.md whose `name` matches its folder and whose description says when to use it
