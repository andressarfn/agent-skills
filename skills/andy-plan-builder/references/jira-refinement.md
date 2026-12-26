# Publishing the refinement to Jira

Read this before Step 7 of `andy-plan-builder`. It covers the backend technical refinement only. Front-end subtasks, story creation and sprint planning beyond the move below are out of scope.

## Contents

1. Team conventions file
2. Read before proposing
3. Decide the changes
4. Refinement template
5. Confirm, write, read back
6. Without a Jira connector

## 1. Team conventions file

`.refinement/jira.md` keeps what is the same for every task, so the user answers it once. Read it first. If it does not exist, ask the questions it answers when they first come up, then create it. Example with made-up values:

```markdown
# Jira conventions

- **Project**: PAY
- **Subtask type**: Sub-task
- **Backend subtask title**: [BE] {story summary}
- **Technical refinement status**: Refinamento técnico
- **Sprint backlog transition**: Mover para Backlog da Sprint
- **Default assignee**: the user (Jira account name as the connector shows it)
- **Description format**: markdown
```

Every line is a convention the user confirmed in their own words. Never fill a line from a guess; ask. When the user changes one, update the line and append a decision to the task's `decisions.md`.

## 2. Read before proposing

With the story key from `progress.md`:

1. Read the story: summary, status, assignee, sprint, and its subtasks with their type, title, status and assignee.
2. Find an existing backend subtask: a title that starts with the backend prefix from `.refinement/jira.md`, or one the user points to. When unsure whether a subtask is the backend one, ask.
3. Note which of the story and its subtasks have no assignee.

If the story key does not exist or cannot be read, say so and ask for the right key. Do not search the whole project for a similar story.

## 3. Decide the changes

Build one list. Each item names its exact target.

| Condition | Change |
| --- | --- |
| No backend subtask | Create a subtask under the story with the backend title and the refinement as its description |
| Backend subtask exists | Update its description with the refinement; show what the current description holds before replacing it |
| Story status is the technical refinement status | After the refinement is written, move the story with the sprint backlog transition |
| Story or any of its subtasks has no assignee | Assign it to the person the user names (the default assignee when the conventions file has one) |
| Story status is anything else | Do not move it; mention its status in the report |

Never change a subtask that is not the backend one, never remove an existing assignee, and never move the story to any status other than the sprint backlog transition.

## 4. Refinement template

Write it in the user's language. Keep IDs (`AC-1`, `BR-1`) as they are, so the team can trace each line to the spec.

```markdown
## Problem
{spec Problem, one or two sentences}

## Why
{spec Why}

## Business rules
- BR-1: ...

## Allowed and not allowed
- Allowed: ...
- Not allowed: ...

## Acceptance criteria
- AC-1: ...

## Technical plan
1. Slice 1: {title} (AC-1, AC-4)
2. Slice 2: {title} (AC-2)

## Risks
- ...

## Open questions
- None
```

Leave out `Design notes`, `Sources`, file paths and anything internal to the agent's work. Do not paste the whole spec or plan: the subtask is read by people estimating and picking up the work.

## 5. Confirm, write, read back

1. Show the user the full list from section 3 and the refinement text, then ask one question: "Can I make these N changes in Jira?"
2. Act only on a yes from the user in this session that answers that list. A yes to the plan is not a yes to Jira. If the user changes the list, show it again.
3. Make the changes in this order: create or update the subtask, then the assignments, then the story move last. If one fails, stop, report Jira's message for that item and what was already done, and do not retry it silently.
4. Read each changed item back from Jira and confirm it holds what was approved.
5. Report: the subtask key, the story's new status, who is assigned to what, and anything left unchanged on purpose.

## 6. Without a Jira connector

When no Jira or Atlassian tool is available in the session, do not try another route (browser, API calls by hand). Give:

1. The refinement text in a code block, ready to paste into the subtask.
2. The list from section 3 as manual steps, in the order of section 5.

Keep `progress.md` at `plan-approved` and set the next step to "user publishes the refinement in Jira".
