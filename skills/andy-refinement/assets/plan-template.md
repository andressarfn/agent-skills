# Plan: TASK TITLE

**Status**: draft

**Spec**: spec.md (approved YYYY-MM-DD)

**Docs read**: none

## Approach

Two or three sentences on how the slices build on each other.

## Use cases and components

- Layer: use case, class or handler to add or change.

## Layers affected

- Each layer the slices touch.

## Branch

- Proposed branch name, with the story key.

## Data changes

- None

## Slices

### Slice 1: OUTCOME SOMEONE CAN WATCH

- **Covers**: AC-1
- **Outcome**: What someone can observe once this slice lands.
- **Changes**: Areas and modules touched, enough to orient the builder.
- **Tests**: Every new behavior well tested. Behaviors to prove: ...
- **Done when**: Tests pass and the outcome is observable.
- **Depends on**: none

## AC coverage

| AC | Slices |
| --- | --- |
| AC-1 | Slice 1 |

## Tests outline

- Slice 1: behaviors to prove, and the kind of test.

## PR outline

- Title and sections of the pull request description.

## Not in this plan

- None

## Risks

- None

## Implementation handoff

- Build one slice at a time, in order, in a single window.
- After each slice: run the tests, make one atomic commit, and update state.md with the commit hash and the next slice.
- To resume after a compaction or in a new session: reread state.md, spec.md, plan.md, docs/refinement/decisions.md and `git log --oneline -10`, continue from the first slice without a commit, and never redo a committed slice.
- A product question that comes up during the build goes back to the spec, not into the code.
