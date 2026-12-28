# Vertical tasks

Read this when the size check in the spec phase finds more than one task, or when a task in `## Tasks` feels like a layer.

## The test

A task is vertical when, after it lands, someone can watch something new happen: a request returns a new field, a screen shows a new state, a job now retries. If the only proof is "the code exists", the task is horizontal.

Ask of each task:

1. What can someone observe after it lands that they could not before?
2. Which ACs does that observation settle?
3. Would the product still work if the next task never landed?

Three yes answers make a vertical task.

## Before and after

| Horizontal (forbidden) | Vertical |
| --- | --- |
| T-1: Database migrations | T-1: Admin sees the retry count on the order page |
| T-2: Service layer | T-2: A failed refund retries up to 3 times and the count goes up |
| T-3: API endpoints | T-3: After 3 failures the refund shows status "manual_review" |
| T-4: Frontend | (absorbed into the tasks above) |

## Preparation work

A nullable column, a feature flag, a client with no caller: these prove nothing alone. They belong to the first task that uses them, not to a task of their own.

## Size

One task should fit one reviewable pull request and one working session. If it needs more, it is usually two outcomes: split it by outcome, not by layer.

## Order

The first task is the thinnest end-to-end path that proves the core AC. Later tasks add rules, limits and edge cases. Every task leaves the product working.
