# Memory

The files hold the run; the chat does not survive a compaction. Read this before the first write to a task's `state.md` or to `decisions.md`, and whenever you resume.

## Where each fact lives

Write each fact once, in its place. Every other file names it by its ID.

| Fact | Where | Written |
| --- | --- | --- |
| Where the task stands: phase, next step, blocker, Jira keys, plan commit | `docs/refinement/<task>/state.md` | at every phase change |
| A decision of this task, including each answer the user gave to a gray area | `docs/refinement/<task>/state.md` `## Decisions`, as `D-N` | in the turn it is made |
| A decision later tasks must follow: a convention, a pattern, a constraint | `docs/refinement/decisions.md` `## Decisions`, as `AD-NNN` | when the choice is made |
| Team Jira conventions | `docs/refinement/decisions.md` `## Jira conventions` | once, when first asked |
| Where the team's story template and architecture docs live | `docs/refinement/decisions.md` `## Team sources` | once, when first asked |
| An approval | the `**Approved**:` line of `spec.md` or `plan.md` | in the turn it arrives |
| What was built | git | by the implementation skill |

## The task's `state.md`

The first file the model reads to orient itself in a task. Create it from `assets/state-template.md` when the task folder is created, and commit it with the rest of the folder at each gate, on the task branch. Like the whole task folder, it is a draft that the cleanup phase deletes before the merge; the branch history keeps it.

```markdown
# State: PAY-1234

- **Phase**: spec-awaiting-approval
- **Last updated**: 2026-12-26
- **Next step**: Wait for the user's approval of spec.md.
- **Blocked on**: nothing
- **Jira story**: PAY-1234
- **Jira subtask**: none
- **Plan commit**: none

## Decisions

- **D-1** (AC-2): Export refuses more than 50,000 rows. Source: user, "limite de 50 mil linhas", 2026-12-26.
- **D-2** (BR-1, AC-1): Export respects the active filters. Source: user, "sim, respeita os filtros", 2026-12-26.
- **D-3** (Slice 1): The CSV is streamed, not built in memory. Source: code, the orders list already streams; see AD-004.
```

- The status lines at the top are overwritten as the task moves; history lives in git.
- `## Decisions` is append-only. Each entry names the criteria or slices it affects and its source: the user's words quoted, or where in the code or docs it came from. To change a decision, add a new entry that says which one it replaces; never edit or delete an entry.
- A decision that later tasks must follow also gets an `AD-NNN` row in `decisions.md`, and the task entry cites it.

### Phases

| Phase | Meaning | Written in |
| --- | --- | --- |
| `research` | Reading sources and asking gray areas | spec |
| `skipped` | The size check found no spec is needed; the user agreed | spec |
| `spec-awaiting-approval` | spec.md passes the check; waiting for the user | spec |
| `spec-approved` | Approval line recorded in spec.md and committed | spec |
| `ready-for-development` | Refinement on the backend subtask, story moved to ready for development | spec |
| `plan-ready` | plan.md written and checked; waiting for the user | plan |
| `plan-approved` | Approval line recorded in plan.md and committed | plan |
| `in-sprint-backlog` | Story moved to the sprint backlog and assigned; the plan stays in the repository | plan |
| `implementing` | Slices being built, one commit each | team's implementation skill |
| `verifying` | A fresh subagent checks the diff against spec and plan; FAILs being fixed | verify |
| `verified` | verify.md has every AC PASS at the recorded head commit | verify |
| `cleaning-up` | Durable parts moving to tests, the PR description, ADRs, `decisions.md` and `docs/agents/` | cleanup |
| `ready-to-merge` | Durable parts committed; the task folder is deleted in the next commit | cleanup |

Always update `Last updated` and `Next step`. Set `Blocked on` to the question or person when the task cannot move. `Jira story` holds the story key the user gave (`PAY-1234`) or `none`. `Jira subtask` holds the backend subtask key once Stage 1 creates or finds it. `Plan commit` holds the commit that recorded the plan approval; the verify phase diffs from it.

## `docs/refinement/decisions.md`

One file for the whole work repository. It is the only file under `docs/refinement/` that reaches the default branch: changed on a task branch, it merges with the code. Create it from `assets/decisions-template.md` the first time a cross-task decision, a Jira convention or a team source needs a home. Team-specific names and paths live only here, in the work repository, never in the skill.

```markdown
## Decisions

| ID | Decision | Rationale | Status | Date |
| --- | --- | --- | --- | --- |
| AD-001 | Refund retries run in the payments worker, never in the API request | keeps the request under the gateway timeout | active | 2026-12-26 |
| AD-002 | Money is stored in integer cents | superseded by AD-005 | superseded by AD-005 | 2026-12-26 |
```

- Edit only the body of `## Decisions` and `## Jira conventions`; overwriting the file loses the log.
- Where the repository already keeps ADRs or a decision log, append there instead and do not start a second one.
- Every `active` `AD-NNN` constrains every task: conform, or append an entry that supersedes it (the old row's status becomes `superseded by AD-NNN`) and say why.
- Every Jira convention and team source is one the user confirmed in their own words. Never fill a line from a guess; ask.

## Resuming work - a new session, or after a compaction

A compaction is a resume: the summary keeps the task and drops the rules. Re-read `SKILL.md`, the task's `state.md` and the reference for the phase it shows, then `decisions.md`, the task's other files and `git log --oneline -10`, and reconcile them: the commits are fact; a note written before a crash is intent. Continue when the files and git agree, and stop only on a conflict. In a new session, propose the next step before acting.
