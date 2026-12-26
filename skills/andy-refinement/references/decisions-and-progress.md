# decisions.md and progress.md

Read this before writing the first entry in `decisions.md` or changing the phase in `progress.md`.

## decisions.md (append-only)

Each decision is one entry, numbered in order. Add entries at the end only.

```markdown
## D-003 - 2026-12-26 - Export respects current filters

- **Decision**: The CSV export uses the filters active on the orders list.
- **Why**: Users expect the file to match what they see.
- **Source**: user, in chat ("sim, com os filtros")
- **Supersedes**: none
```

Rules:

- **Source** is one of `user`, `code`, `doc`, `ticket`, `thread`, with where it came from. Quote the user's words when the decision is theirs.
- To change a decision, add a new entry with `**Supersedes**: D-00N` and say why. The old entry stays as it is.
- The approval of the spec is a decision too: `Spec approved`, source `user`, with their words.

## progress.md (current state, overwritten)

`progress.md` holds only where the task stands now. Overwrite it; history lives in `decisions.md` and git. It is committed with the rest of the task folder at each approval.

| Phase | Meaning | Written in |
| --- | --- | --- |
| `research` | Reading sources and asking gray areas | research and spec |
| `spec-awaiting-approval` | spec.md passes the check; waiting for the user | research and spec |
| `spec-approved` | Approval line recorded in spec.md and committed | research and spec |
| `ready-for-development` | Spec committed, refinement on the backend subtask, story moved to ready for development | research and spec |
| `plan-ready` | plan.md written and checked; waiting for the user | plan |
| `plan-approved` | Approval line recorded in plan.md and committed | plan |
| `in-sprint-backlog` | Story moved to the sprint backlog and assigned; the plan stays in the repository | plan |
| `implementing` | Slices being built, one commit each | team's implementation skill |
| `verifying` | A fresh subagent checks the diff against spec and plan; FAILs being fixed | verify |
| `verified` | verify.md has every AC PASS at the recorded head commit | verify |

Always update `Last updated` and `Next step`. Set `Blocked on` to the question or person when the task cannot move.

`Jira story` holds the story key the user gave in Step 1 (`PAY-1234`) or `none`. `Jira subtask` holds the backend subtask key once Stage 1 creates or finds it. `Plan commit` holds the commit that recorded the plan approval; the verify phase diffs from it.
