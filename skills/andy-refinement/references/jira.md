# Publishing the refinement to Jira

Stage 1 runs at the end of the research and spec phase, Stage 2 at the end of the plan phase. Stage 1 writes the backend technical refinement; Stage 2 adds a pointer to the plan on the backend subtask and moves the story into the sprint. Front-end subtasks and story creation are out of scope.

## Contents

1. The flow on the board
2. Team conventions in decisions.md
3. Read before proposing
4. Stage 1: after the spec
5. Stage 2: after the plan
6. Refinement template
7. Confirm, write, read back
8. Without a Jira connector

## 1. The flow on the board

```
Refinamento técnico ──(spec approved, user's yes)──► Pronto para desenvolvimento ──(plan approved, user's yes)──► Backlog da sprint
```

This skill never moves a story past the sprint backlog. Later statuses, such as in development or waiting for code review, belong to the team's implementation and pull request skills; never transition into them, even when the user asks in passing. The status names above are the team's defaults. The exact names and transitions live in `docs/refinement/decisions.md`, section `## Jira conventions`.

## 2. Team conventions in decisions.md

The `## Jira conventions` section of `docs/refinement/decisions.md` keeps what is the same for every task, so the user answers it once. It is committed with the rest of `docs/refinement/`. Read it first. If a line is empty, ask its question when it first comes up, then fill it. Example with made-up values:

```markdown
## Jira conventions

- **Project**: PAY
- **Subtask type**: Sub-task
- **Backend subtask title**: [BE] {story summary}
- **Technical refinement status**: Refinamento técnico
- **Ready for development transition**: Pronto para desenvolvimento
- **Sprint backlog transition**: Backlog da sprint
- **Default assignee**: the user (Jira account name as the connector shows it)
- **Description format**: markdown
```

Every line is a convention the user confirmed in their own words. Never fill a line from a guess; ask. When the user changes one, update the line and add a `D-N` entry with their words in the task's `state.md`.

## 3. Read before proposing

With the story key from `state.md`:

1. Read the story: summary, status, assignee, sprint, and its subtasks with their type, title, status and assignee.
2. Find the backend subtask: the key on the `Jira subtask` line of `state.md`, a title that starts with the backend prefix, or one the user points to. When unsure whether a subtask is the backend one, ask.
3. Note which of the story and its subtasks have no assignee.

If the story key does not exist or cannot be read, say so and ask for the right key. Do not search the whole project for a similar story. If there is no story at all, give the refinement as text ready to paste and stop.

## 4. Stage 1: after the spec

Runs once the spec carries its approval line and is committed.

| Condition | Change |
| --- | --- |
| No backend subtask | Create a subtask under the story with the backend title and the Stage 1 refinement as its description; with `## Tasks` in the spec, one backend subtask per task, each with only its own ACs |
| Backend subtask exists | Update its description with the Stage 1 refinement; show what it holds now before replacing it. With more tasks than backend subtasks, propose the missing ones |
| Story status is the technical refinement status | Move the story with the ready for development transition |
| Story status is anything else | Do not move it; mention its status in the report |

Record the subtask key on the `Jira subtask` line of `state.md` (with more than one task, `T-1 PAY-1240, T-2 PAY-1241`). Then ask the user whether to make the plan now.

Never change a subtask that is not the backend one, and never remove an existing assignee.

## 5. Stage 2: after the plan

Runs once the plan carries its approval line and is committed. The plan stays in the repository: Stage 2 never copies it into Jira. It only appends the plan pointer below the refinement on the backend subtask, leaving the Stage 1 text as it is.

| Condition | Change |
| --- | --- |
| A backend subtask has no plan pointer, or an older one | Append the plan pointer (below) to every backend subtask of the story, or replace only the old pointer |
| Story status is ready for development | Ask whether to move the story with the sprint backlog transition |
| Story or any of its subtasks has no assignee | Assign it to the person the user names (the default assignee when the conventions file has one) |
| Story status is anything else | Do not move it; mention its status in the report |

Never remove an existing assignee, and never move the story to a status other than the one its stage names.

## 6. Refinement template

Write it in the user's language. Keep IDs (`AC-1`, `BR-1`) as they are, so the team can trace each line to the files in `docs/refinement/<task>/`.

When `## Team sources` in `decisions.md` names a story template, Stage 1 writes the refinement in that template's sections and order, filling its contract and validation rules from the spec's `## Contract`, so the team's implementation skill reads it as its main spec. Map each spec section to the template's closest section, and keep every `AC-N` and `BR-N` id. If the line is empty, ask once where the template lives (or `none`) and save the answer there.

The subtask carries four things and nothing else: what and why, the criterion to check it, what is out of scope, and the decisions. The what and why belong to the user; the how belongs to the implementation skill. So the text never lists steps, layers, classes or files; the plan holds the how. With a team template, keep those four blocks inside its sections.

Without a template, Stage 1 writes this for each backend subtask, which is the whole Jira text for that task:

```markdown
## What and why
{spec Problem and Why, two to four sentences, quoting the source of the reason}

## Business rules
- BR-1: ...

## Contract
{spec Contract, with the validation rule per field; leave out when there is none}

## Acceptance criteria
- AC-1: ...

## Out of scope
- {each line of the spec's Scope > Out and Not allowed}

## Decisions
- D-1: {the decision}, decided by {who}, {date}

## Open questions
{only when one is left; otherwise leave the section out}

Refinement files: docs/refinement/{task}/ on branch {branch} (commit {hash})
```

With `## Tasks` in the spec, each subtask gets only its task's ACs and the business rules, decisions and out of scope lines those ACs touch. `## Decisions` lists the `D-N` entries of `state.md` that change what is built or checked, with who decided; leave out entries about the agent's own work.

Stage 2 appends this pointer below the refinement, the way the team links an ADR or an RFC:

```markdown
## Implementation plan
- File: docs/refinement/{task}/plan.md
- Branch: {branch where the plan commit lives}
- Commit: {plan commit hash}
```

The commit is local until the user pushes the branch; say so when you propose Stage 2.

Leave out `Design notes`, `Sources` and anything internal to the agent's work. Do not paste the whole spec: the subtask is read by people estimating and picking up the work, and the full files are on the task branch until the cleanup before the merge.

## 7. Confirm, write, read back

1. Show the user the full list of changes for the stage and the refinement text, then ask one question: "Can I make these N changes in Jira?"
2. Act only on a yes from the user in this session that answers that list. An approval of the spec or the plan is not a yes to Jira. If the user changes the list, show it again.
3. Make the changes in this order: create or update the subtask (Stage 1) or append the plan pointer (Stage 2), then the assignments, then the story move last. If one fails, stop, report Jira's message for that item and what was already done, and do not retry it silently.
4. Read each changed item back from Jira and confirm it holds what was approved.
5. Report: the subtask key, the story's new status, who is assigned to what, and anything left unchanged on purpose.

## 8. Without a Jira connector

When no Jira or Atlassian tool is available in the session, do not try another route (browser, API calls by hand). Give:

1. In Stage 1, the refinement text in a code block, ready to paste into the subtask.
2. The list of changes as manual steps, in the order of section 7.

Leave the phase in `state.md` as it was and set the next step to "user updates Jira".
