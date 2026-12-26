# Phase 1: research and spec

Read this when `STATE.md` is missing, says `research` or `spec-awaiting-approval`, or the user starts a new task. Paths to `assets/`, `scripts/` and `references/` are relative to the skill folder; task files live in `docs/refinement/<task>/` in the work repository.

### Step 0: Resume if the task already exists

If `docs/refinement/<task>/` exists, read `STATE.md`, `spec.md` and `docs/refinement/DECISIONS.md` before anything else, and continue from the phase `STATE.md` names. Never start a second spec for the same task. If `STATE.md` says `spec-approved` or later, the research is done: route by the table in `SKILL.md`.

### Step 1: Set up the task folder

1. Name the task folder after the Jira story key (`PAY-1234`). Without a story, use a kebab-case slug from the title (`export-orders-csv`). Ask only if two names are equally plausible.
2. Create `docs/refinement/<task>/` at the repository root (or the current folder when there is no repository).
3. Create the task's `STATE.md` from `assets/state-template.md` and set the phase to `research`. It is the first file read to orient yourself in this task. Read `docs/refinement/DECISIONS.md` if it exists: every `active` `AD-NNN` constrains this task. If it does not exist, create it from `assets/decisions-template.md` when the first decision or Jira convention needs a home.
4. Ask whether the task already has a Jira story, and its key (`PAY-1234`). Usually the story exists and its subtasks do not. Record the answer on the `Jira story` line of `STATE.md` (`PAY-1234` or `none`). Do not write to Jira yet: the refinement goes to Jira in Step 9, after the spec is approved.
5. `docs/refinement/` is committed to the repository, so every worktree and every later session can read it. Commits happen at the approval steps below, never during research.

### Step 2: Research

Read every source the user gave completely before forming a view: the request, linked tickets, threads, transcripts, docs, and the code that the task touches. Use the tools and MCP servers that are available; if a source the task needs cannot be reached, say which one and continue with the rest.

- Read the code read-only. Find the current behavior, the entry points, the rules already enforced, and the tests that cover the area.
- Use subagents only for read-only side searches. The spec is written in this window.
- Record every source you relied on, with where it is, for the `## Sources` section.
- Separate what the code already settles from what someone has to decide. Only the second becomes a question.

- **Read the team's architecture docs completely before writing the spec**, when `## Team sources` in `docs/refinement/DECISIONS.md` names them: no partial reads, no reading only the head of a file. Docs that line marks as relevant only in some cases (database changes, migrations, a new service) are read when the task has that case. If the line is empty, ask once where those docs live (or `none`) and save the answer there. Write the docs you read on the spec's `**Docs read**:` line.

Expected output: a short list of findings, a list of gray areas, the docs read, and the sources.

### Step 3: Ask the gray areas

A gray area is a decision that belongs to the user, has more than one defensible answer, and is not settled by the code or the sources. Never fill one with an assumption to save a question.

1. Ask all blocking gray areas in one message, numbered, each with your recommended answer and its tradeoff in one line.
2. Write each answer as a `D-N` entry under `## Decisions` in the task's `STATE.md` in the turn it arrives, quoting the user's words and naming the criteria it affects (format in `references/memory.md`). A compaction keeps the file, not the chat.
3. Gray areas that do not block the spec go to `## Open questions` with a recommended default.
4. When an answer is a decision later tasks must follow (a convention, a pattern, a constraint), also append it to `docs/refinement/DECISIONS.md` as an `AD-NNN` row.

### Step 4: Write spec.md

Copy `assets/spec-template.md` to `docs/refinement/<task>/spec.md` and fill it. Section headings stay in English; prose follows the user's language. Rules for the content:

- **Problem and Why**: the pain today and the reason it matters now, in plain words. Quote the source when the reason came from someone.
- **Business rules**: one rule per line, `BR-1`, `BR-2`. A rule says what must hold, not where the code goes.
- **Allowed and not allowed**: explicit boundaries, including what is out of scope.
- **Acceptance criteria**: one observable outcome each, numbered `AC-1`, `AC-2` in order, each with a concrete value that one run settles (a status code, a field, a count, a message, a limit). "Works properly", "handles errors gracefully" or "is fast" is not a criterion. Write them in a When/Then shape when it helps.
- **Contract**: the request and response, the event payload or the interface the task adds or changes, with the validation rule for each field. Delete the section when the task changes no contract.
- **Design notes**: only new design the agent could not discover by reading the code (a new state, a migration). Delete the section when there is none.
- **Docs read**: the architecture docs read in Step 2, or `none`.
- **Tests**: do not list individual tests. The rule for implementation is that every new behavior is well tested; the ACs say what behavior.
- Focus on requirements. Do not dictate file-by-file changes; the plan and the builder settle those.

### Step 5: Check the spec

Run `scripts/validate_spec.py` against the task folder. Fix every error it reports and run it again until it exits `0`. Then reread the spec cold and ask: could a builder with none of this conversation implement it without asking a product question? If not, go back to Step 3.

### Step 6: Human gate

Set `STATE.md` to `spec-awaiting-approval` and stop. Present, in this order:

1. The ACs, one line each
2. Questions that still block, with your recommendation
3. Defaults you picked that the user may want to correct
4. The path to `spec.md`

Do not write `plan.md`, do not start implementation, and do not treat silence or "looks good so far" as approval.

### Step 7: Record the approval

Only when the user approves in their own words:

1. Replace the `**Status**: draft` line in `spec.md` with `**Approved**: YYYY-MM-DD - user: "their exact words"`. Never write an approval the user did not give.
2. Set `STATE.md` to `spec-approved`.
3. Run `scripts/validate_spec.py --require-approved` and confirm it exits `0`.

If the user asks for changes instead, apply them, add each one as a `D-N` entry in `STATE.md` quoting what they said, and return to Step 5.

### Step 8: Commit the refinement

Commit only the files under `docs/refinement/<task>/` (and `docs/refinement/DECISIONS.md` if it changed), naming each path, so unrelated staged changes stay out. Follow the repository's commit convention; without one, use `docs(refinement): <task> spec approved`. Commit on the current branch, locally. Never push: pushing needs the user's go-ahead for that action. Tell the user the commit hash and branch, because other worktrees see the files once they are on that branch or it is merged.

### Step 9: Publish the spec to Jira

Read `references/jira.md`, section "Stage 1: after the spec", and follow it. In short: read the story from the `Jira story` line, find or propose the backend subtask with the refinement text, and propose moving the story from the technical refinement status to ready for development. Show every change at once and make them only on the user's yes in this session. Without a Jira connector, hand over the text ready to paste and the steps. Set `STATE.md` to `ready-for-development` once the story moved, and commit the updated `STATE.md` the same way as Step 8.

### Step 10: Ask whether to plan

Ask the user whether to make the plan now. On yes, continue with `references/plan.md`. On no, set the next step in `STATE.md` to `plan` and stop.
