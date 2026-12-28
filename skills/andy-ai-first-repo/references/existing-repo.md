# Existing repository

For a repo with code, with or without an AGENTS.md. Audit first, change only what the user picks.

## Steps

1. **Survey.** Look for `AGENTS.md`, `CLAUDE.md` and other agent rule files, `docs/agents/`, repo skills (`.agents/skills/`, `.claude/skills/`, `.cursor/skills/`), the test and lint config, CI files, `.gitignore` and `.env.example`, and any `.prd/` or `.design/` folder. Read the project's commands from config and CI. Read `git log` for the commit convention in use. Look facts up; ask only what the code cannot answer.
2. **Run the validator** on the current AGENTS.md, if one exists. Its errors and warnings seed the gap table.
3. **Build the gap table.**

   | # | Item | Current state | Proposed change |
   | --- | --- | --- | --- |

   Include at least: a missing AGENTS.md or missing sections; files over 100 lines; folder trees; commands that no config or CI defines; placeholder text; lines that fail the four tests; detail that belongs in `docs/agents/`; Docs pointers without a trigger or to missing sections; orphan docs/agents files; no Sources of truth line; `.prd/` or `.design/` drafts committed or not git-ignored; sections over 20 lines; NEVER lines with no alternative; procedures in AGENTS.md or in docs/agents that belong in a repo skill; repo skills with no pointer; one-off task instructions; a CLAUDE.md or other rule file that repeats AGENTS.md; `docs/refinement/decisions.md` with no pointer, when it exists.
4. **Ask which rows to apply:** all, some or none. Ask instead of overwriting anything project-specific.
5. **Apply only the confirmed rows.** Keep the project's own content. Show each diff before writing it.
6. **Validate** until it exits 0, or until the only errors left are rows the user skipped.
7. **Summarize:** what changed, what was skipped and why, what could not be verified.

## Rule files besides AGENTS.md

A CLAUDE.md, `.cursorrules` or `.cursor/rules/` file that repeats AGENTS.md is a gap row: propose moving what is unique into AGENTS.md or `docs/agents/`. Never delete one without a yes; a tool or teammate may still read it.

## Do not

- Overwrite a file without showing the change and getting a yes.
- Create a Makefile or another runner to make a command exist.
- Install dependencies, run migrations, run commands that build or change data, commit or push. Reading files and `git log` are fine.
