# <Project name>
<One line: what it is, who uses it, what problem it solves.>

## Limits
**ALWAYS**
- Run the test and lint commands below before finishing a task. Both must pass.
- Write or update a test for every change in behavior.

**ASK FIRST**
- Changing the database schema or adding a migration.
- Adding a dependency.
- Touching credentials or secrets.
- Changing the architecture or project shape.

**NEVER**
- Push directly to `main`. Open a pull request instead.
- Put secrets or personal data in code, logs or tests. Read secrets from environment variables and use fake data in tests.

## Commands
| Task | Command | Source |
|---|---|---|
| Install | `<command>` | `<file>` or unverified |
| Run | `<command>` | `<file>` or unverified |
| Test | `<command>` | `<file>` or unverified |
| Lint | `<command>` | `<file>` or unverified |

## Architecture
<3 to 5 lines from the shape the user confirmed. Delete the section if unknown.>

## Conventions
<Only the conventions that apply, one short line each.>

## Sources of truth
- PRDs and design docs (TDD) do not live in this repository. The source of truth is the Notion space <link or link pending>, under "PRDs" and "Design docs" (one child page per document; each design doc links its PRD). Local copies in `.prd/` and `.design/` are git-ignored and not versioned.

## Docs
- <Topic>: `docs/agents/<file>.md`, section "<Heading>". Read when <kind of task>.

## Skills
- <Procedure>: `.agents/skills/<name>/SKILL.md`. Use when <kind of task>.

## Gotchas
- <What happens.> <What to do instead.>
