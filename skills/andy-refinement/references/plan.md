# Phase 2: plan

Read this when `state.md` says `spec-approved` or `ready-for-development` and the user wants the plan, or says `plan-ready`. The plan is implementation planning: it stays in the repository and never goes to Jira.

### Step 0: Resume if a plan exists

If `plan.md` already exists, read `state.md`, `spec.md`, `plan.md` and `docs/refinement/decisions.md` first. If `state.md` says `implementing` or later, do not rewrite the plan: slices may already be committed. Tell the user and ask whether they want a replan of the slices that are not committed yet.

### Step 1: Gate check

Run `scripts/validate_plan.py <task-dir> --spec-only`. It confirms that `spec.md` has the line `**Approved**: YYYY-MM-DD - user: "..."` and that its ACs are numbered.

If the spec is not approved, stop. Say so in one line and go back to `references/spec.md` for the gate. Never plan from a draft, and never add an approval line yourself.

### Step 2: Read everything the plan rests on

1. Read `spec.md`, the `## Decisions` of the task's `state.md` and `docs/refinement/decisions.md` completely. Every `active` `AD-NNN` constrains the plan.
2. Read the architecture docs named in `## Team sources` completely, as the spec phase did, and check the code layout against them. The plan follows the structure they describe; it never improvises one.
3. Read the code the spec touches, read-only, to find where each AC lands: entry points, data, existing tests and conventions. Subagents may do read-only side searches.
4. Ask which ACs to plan only if the user said "part of the spec" without naming them. Otherwise plan all of them.

### Step 3: Cut vertical slices

A slice is one outcome someone can watch: a request that now returns the new field, a screen that now shows the export button and downloads the file. It crosses every layer it needs (data, logic, interface, tests) to deliver that outcome.

- **Forbidden**: horizontal slices such as "create all the models", "write the migrations", "build the API layer", "add the frontend". They prove nothing on their own.
- Preparation that proves nothing alone (a nullable column, a client with no caller) belongs inside the first slice that uses it, not in a slice of its own.
- Order slices so each one leaves the product working. The first slice is the thinnest path that proves the core AC.
- Each slice lists the ACs it covers. Every AC in the spec is covered by at least one slice.
- One plan per story. When the spec has `## Tasks`, every slice belongs to one task: start its `Covers` line with the task id (`T-1: AC-1, AC-2`), and keep the slices of a task together, so each task can be built and reviewed on its own.

When a planning choice has more than one defensible answer and is hard to reverse (a migration strategy, a public contract), ask the user, add the answer as a `D-N` entry in the task's `state.md`, list it in the plan's `## Risks`, and append it to `docs/refinement/decisions.md` as an `AD-NNN` row when later tasks must follow it. Choices that are easy to change in the diff (names, placement inside the conventions) stay with the builder.

### Step 4: Write plan.md

Copy `assets/plan-template.md` to `docs/refinement/<task>/plan.md` and fill it. Section headings and field labels stay in English; prose follows the user's language. For each slice:

- **Covers**: the AC ids, comma separated (`AC-1, AC-3`)
- **Outcome**: what someone can watch once the slice lands
- **Changes**: the areas and modules touched, enough to orient the builder, not a file-by-file script
- **Tests**: "Every new behavior well tested", followed by the behaviors this slice must prove
- **Done when**: tests pass and the outcome is observable
- **Depends on**: earlier slices, or `none`

Then fill the sections the team's implementation skill uses as the draft of its own plan, so it confirms instead of starting from zero:

- **Docs read**: every architecture doc read in Step 2. The plan is not presented without this line.
- **Use cases and components**: the use cases, classes or handlers to add or change, by layer.
- **Layers affected**: each layer the slices touch, following the architecture docs.
- **Branch**: the task branch the spec was committed on, following the repository's convention and containing the Jira story key (`feature/PAY-1234-retry-refunds`), because the implementation skill finds the card by the branch. The check fails when the task folder is a story key and the branch section does not contain it.
- **Data changes**: migrations, new or changed queries and how each query plan will be checked, or `none`.
- **Tests outline**: the behaviors to prove per slice and the kind of test (unit, integration).
- **PR outline**: the title and the sections of the pull request description.

Fill `## AC coverage` so each AC row names its slices. Keep the `## Implementation handoff` section from the template.

### Step 5: Check the plan

Run `scripts/validate_plan.py <task-dir>`. Fix every error and rerun until it exits `0`. Read each warning: a warning about a possible horizontal slice means the title names a layer instead of an outcome; rename it or merge the slice.

### Step 6: Human gate for the plan

Set `state.md` to `plan-ready` and stop. Present, in this order:

1. The slices, one line each with the ACs they cover
2. Risks or planning decisions the user may want to change
3. The path to `plan.md`

Only when the user approves in their own words, replace the `**Status**: draft` line in `plan.md` with `**Approved**: YYYY-MM-DD - user: "their exact words"`, set `state.md` to `plan-approved`, and run `scripts/validate_plan.py <task-dir> --require-approved`. Never write an approval the user did not give. If they ask for changes, apply them and return to Step 5.

### Step 7: Commit the plan

Commit only the files under `docs/refinement/<task>/` (and `docs/refinement/decisions.md` if it changed), naming each path, so unrelated staged changes stay out. Follow the repository's commit convention; without one, use `docs(refinement): <task> plan approved`. Commit on the task branch, locally, never on the default branch; it is the branch the spec phase created, and the plan's `## Branch` names it. Never push: pushing needs the user's go-ahead for that action. Tell the user the commit hash and branch, because other worktrees see the plan once they are on that branch. Write that hash on the `Plan commit` line of `state.md`: the verify phase diffs the implementation from it.

### Step 8: Point the subtask to the plan and move the story to the sprint backlog

The plan stays in the repository; Jira gets a pointer to it, so the team's implementation skill finds it from the backend subtask the way it finds a linked document. Read `references/jira.md`, section "Stage 2: after the plan", and follow it. In short:

1. Read the story and the backend subtask from the `Jira story` and `Jira subtask` lines in `state.md`. If they are missing, ask; if there is no story, skip this step.
2. Propose, in one list: adding the plan pointer to the backend subtask (the repository-relative path `docs/refinement/<task>/plan.md`, the branch and the plan commit), moving the story to the sprint backlog, and assigning the story and every subtask that has no assignee. Ask who to assign when `docs/refinement/decisions.md` does not say.
3. Say that the commit is local: the implementation skill can read the plan once the branch is pushed or merged, and pushing needs the user's go-ahead.
4. Make the changes only after the user's yes in this session. A yes to the plan is not a yes to Jira. Read each item back after writing it.
5. Without a Jira connector, give the pointer text ready to paste and the same list as manual steps.

Set `state.md` to `in-sprint-backlog` once the story moved, or keep `plan-approved` when the user said not yet or did it by hand, and commit the updated `state.md` the same way as Step 7.

### Step 9: Stop for implementation

Set the next step in `state.md` to `implement Slice 1`. Do not implement, create branches or commit anything outside `docs/refinement/`. The implementation happens with the team's implementation skill, usually in a fresh window that starts from `plan.md`. Tell the user to come back to this skill for the verify phase once the slices are committed.
