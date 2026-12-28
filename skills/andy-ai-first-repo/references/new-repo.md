# New repository

For a folder with no AGENTS.md and little or no code.

## Steps

1. **List the folder.** If it is not empty, show its contents and ask how to proceed before writing anything. If it has real code, switch to `existing-repo.md`.
2. **Interview, at most two rounds, at most two questions a round.** Each question gives concrete options and your recommendation with a one-line reason.
   - **Round 1:** what the project is, who uses it, whether it has a UI, events or a database, whether it is solo or team work, and the link to the space that holds its PRD and design docs (recommend a Notion space as the source of truth). Propose the stack as one block: runtime and version, framework, package manager, and the test, lint and run tools.
   - **Round 2:** the project shape (modular monolith, monorepo or isolated service) and the commit convention.
   - Anything still unknown is named as a gap in the summary, not guessed.
3. **Draft AGENTS.md** from `assets/AGENTS.template.md` with confirmed values only.
   - Commands come from the confirmed stack's own tools, with `unverified` in Source, because no config file defines them yet.
   - Architecture: 3 to 5 lines from the confirmed shape, or no section.
   - Conventions: only the ones the user confirmed (see `agents-md.md`).
   - Sources of truth: the space's link, or `link pending` (see `agents-md.md`).
   - No Gotchas section: nothing has gone wrong yet.
4. **Draft docs/agents files or repo skills** only for confirmed facts or procedures that do not fit in two lines, as `progressive-disclosure.md` says. Most new repos have none yet; never invent a procedure the team does not run.
5. **Validate.** Run `validate_agents_md.py <repo-root>` on the drafts until it exits 0 (warnings for `unverified` commands are expected).
6. **Show and write.** Show every file in full and write only after the user's yes.
7. **Propose a `.gitignore` and a `.env.example`** for the stack when they do not exist. The `.gitignore` includes `.prd/` and `.design/`, where tlc-prd and tlc-discover keep local drafts. Create each only after confirmation. `.env.example` holds variable names only.
8. **Summarize:** files created, commands still `unverified` and the file that would confirm each, gaps with reasons, decisions marked `decided by you`.

## Do not

- Create a Makefile, a config file or application code.
- Install dependencies, run migrations, commit, push or create a remote repository.
- Write outside the repository.
