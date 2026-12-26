# Phase 4: clean up before the merge

Read this when `state.md` says `verified` or `cleaning-up`, or the user asks to prepare the branch for the merge. The spec, the plan and the rest of the task folder are a draft: they lived on the task branch so any session and worktree could pick the work up, and they must not reach the default branch. An old spec on the default branch breaks nothing, but it becomes wrong context for the next agent. So before the merge, everything that lasts moves to its durable home and the rest is deleted.

## What goes where

| From the task folder | Durable home | How |
| --- | --- | --- |
| Acceptance criteria | tests | every AC already has a test that proves it; `verify.md` names it |
| Decisions about this delivery | the pull request description | text ready for the user or the team's pull request skill |
| Decisions that later work must follow | an ADR, where the repository keeps them; otherwise `docs/refinement/decisions.md` as `AD-NNN` | one entry per decision, with who decided |
| Know-how for a kind of task (how to test an area, how to run a migration) | a doc under `docs/agents/`, read on demand | add to the doc that covers the topic; a new doc gets one pointer line in `AGENTS.md` |
| A rule every task in the repository must follow, learned the hard way | `AGENTS.md`, rarely | one testable line, only under the conditions in Step 2 |
| Everything else: spec.md, plan.md, state.md, verify.md | deleted | one commit that removes `docs/refinement/<task>/` |

`docs/refinement/decisions.md` is the only file under `docs/refinement/` that reaches the default branch. The Jira subtask keeps the refinement, so nothing the team reads is lost.

`AGENTS.md` is loaded into every request of every session, so each line costs on every task and dilutes the rest. By default the cleanup does not touch it: most tasks add nothing there.

### Step 0: Resume

Read `state.md`, `spec.md`, `plan.md`, `verify.md` and `docs/refinement/decisions.md`. If `state.md` says `cleaning-up`, continue from what is still in the task folder.

### Step 1: Check the criteria are tests

For every AC, find the test that `verify.md` names as its evidence. When an AC was settled only by a throwaway probe, propose a test that proves it, written by the team's implementation skill or by you on the user's yes. A criterion that exists only in `spec.md` disappears with it.

### Step 2: Sort the decisions and the rules

Read every `D-N` entry in `state.md`, the plan's `## Risks` and the findings in `verify.md`. Put each one in exactly one row of the table above:

- **This delivery only** (why this approach, what was left for later): a line for the pull request description.
- **Later work must follow it**: an ADR when the repository has an ADR folder, following its format; otherwise an `AD-NNN` row in `decisions.md`. Skip it when an `active` entry already says the same.
- **Know-how for a kind of task** (how to test an area, a migration routine, a gotcha of one module): add it to the doc under `docs/agents/` that covers the topic, read only when a task needs it. A new doc gets one pointer line in `AGENTS.md`, saying when to read it; nothing else goes there.
- **A rule for every task in the repository**: propose an `AGENTS.md` line only when all of these hold: it applies to any task, not one kind of task; the agent got it wrong in this task, or would without the line; it fits one testable line ("money is stored in integer cents", not "be careful with money"); and `AGENTS.md` does not already say it. Pair a prohibition with what to do instead ("never call the gateway from the request; enqueue a retry job"), because prohibitions alone make the agent stall. When `AGENTS.md` is near 150 lines, propose cutting or moving a line to a doc instead of adding one. In doubt, leave it out.
- **Neither**: it goes with the folder.

### Step 3: Propose the cleanup

Show the user, in one message:

1. The tests found per AC, and any test still missing
2. The pull request description text
3. The ADR or `AD-NNN` entries to add
4. Lines for `docs/agents/` docs, and an `AGENTS.md` line only in the rare case above (usually none)
5. The commit that deletes `docs/refinement/<task>/`

Make the changes only on the user's yes in this session. They may take part of the list. Set `state.md` to `cleaning-up` while you work.

### Step 4: Commit

On the task branch, commit the durable changes (ADR, `decisions.md`, `docs/agents/`, and `AGENTS.md` in the rare case) and the removal of the task folder, following the repository's commit convention (without one, `docs(refinement): <task> cleaned up`). Name every path. Never push: the push and the merge are the user's or the team's pull request skill's.

Before the deleting commit, write `state.md` as `ready-to-merge` and commit it, so the last state of the task stays in the branch history. The Jira plan pointer names a commit, so the plan stays readable in history while that commit exists; when the team squashes on merge, it lasts as long as the branch.

### Step 5: Report

Say what moved where, what the user chose to leave out, and that the branch now carries only code, tests and durable docs. Hand over the pull request description text.
