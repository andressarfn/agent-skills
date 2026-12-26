# Memory

The files hold the run; the chat does not survive a compaction. Read this before the first entry in `STATE.md`, `## Answers` or `progress.md`, and whenever you resume.

## Where each fact lives

Write each fact once, in its place. Every other file names it by its ID.

| Fact | Where | Written |
| --- | --- | --- |
| A decision later tasks must follow: a convention, a pattern, a constraint | `docs/refinement/STATE.md` `## Decisions`, as `AD-NNN` | when the choice is made |
| Team Jira conventions | `docs/refinement/STATE.md` `## Jira conventions` | once, when first asked |
| The user's answer to a gray area of this task | `spec.md` `## Answers`, quoted verbatim, as `A-N` | in the turn it arrives |
| An approval | the `**Approved**:` line of `spec.md` or `plan.md` | in the turn it arrives |
| Where the task stands, Jira keys, plan commit | `progress.md` | at every phase change |
| What was built | git | by the implementation skill |

## `docs/refinement/STATE.md`

One file for the whole repository, committed with the rest of `docs/refinement/`. Create it from `assets/state-template.md` the first time a decision or a Jira convention needs a home.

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
- Every Jira convention is one the user confirmed in their own words. Never fill a line from a guess; ask.

## `spec.md` `## Answers`

Each answer to a gray area goes here in the turn it arrives, with the criteria that carry it:

```markdown
## Answers

- **A-1** (AC-2): "limite de 50 mil linhas" - user, 2026-12-26
- **A-2** (BR-1, AC-1): "sim, respeita os filtros" - user, 2026-12-26
```

An answer is never edited. When the user changes their mind, add a new answer that says which one it replaces.

## `progress.md` (current state, overwritten)

`progress.md` holds only where the task stands now. Overwrite it; history lives in git. It is committed with the rest of the task folder at each gate.

| Phase | Meaning | Written in |
| --- | --- | --- |
| `research` | Reading sources and asking gray areas | spec |
| `spec-awaiting-approval` | spec.md passes the check; waiting for the user | spec |
| `spec-approved` | Approval line recorded in spec.md and committed | spec |
| `ready-for-development` | Refinement on the backend subtask, story moved to ready for development | spec |
| `plan-ready` | plan.md written and checked; waiting for the user | plan |
| `plan-approved` | Approval line recorded in plan.md and committed | plan |
| `in-sprint-backlog` | Story moved to the sprint backlog and assigned; the plan stays in the repository | plan |
| `implementing` | Slices being built, one commit each | team's implementation skill |
| `verifying` | A fresh subagent checks the diff against spec and plan; FAILs being fixed | verify |
| `verified` | verify.md has every AC PASS at the recorded head commit | verify |

Always update `Last updated` and `Next step`. Set `Blocked on` to the question or person when the task cannot move. `Jira story` holds the story key the user gave (`PAY-1234`) or `none`. `Jira subtask` holds the backend subtask key once Stage 1 creates or finds it. `Plan commit` holds the commit that recorded the plan approval; the verify phase diffs from it.

## Resuming work - a new session, or after a compaction

A compaction is a resume: the summary keeps the task and drops the rules. Re-read `SKILL.md` and the reference for the phase `progress.md` shows, then `STATE.md`, the task's files and `git log --oneline -10`, and reconcile them: the commits are fact; a note written before a crash is intent. Continue when the files and git agree, and stop only on a conflict. In a new session, propose the next step before acting.
