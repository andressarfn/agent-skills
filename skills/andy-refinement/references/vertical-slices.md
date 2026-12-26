# Vertical slices

Read this when a slice feels like a layer, or when `validate_plan.py` warns about a horizontal title.

## The test

A slice is vertical when, after it lands, someone can watch something new happen: a request returns a new field, a screen shows a new state, a job now retries. If the only proof is "the code exists", the slice is horizontal.

Ask of each slice:

1. What can someone observe after this commit that they could not before?
2. Which AC does that observation settle?
3. Would the product still work if the next slice never landed?

Three yes answers make a vertical slice.

## Before and after

| Horizontal (forbidden) | Vertical |
| --- | --- |
| Slice 1: Database migrations | Slice 1: Admin sees the retry count on the order page (migration, query, endpoint field and UI together) |
| Slice 2: Service layer | Slice 2: A failed refund retries up to 3 times and the count goes up |
| Slice 3: API endpoints | Slice 3: After 3 failures the refund shows status "manual_review" |
| Slice 4: Frontend | (absorbed into the slices above) |

## Preparation work

A nullable column, a feature flag, a client with no caller: these prove nothing alone. Put them inside the first slice that uses them. They are a commit step, not a slice.

## Size

One slice should fit one reviewable commit. If a slice needs more than one commit to be safe, it is usually two outcomes: split it by outcome, not by layer.

## Order

The first slice is the thinnest end-to-end path that proves the core AC. Later slices add rules, limits and edge cases. Every slice leaves the product working.
