# Phase 3: verify

Read this when the user comes back after implementing, or `state.md` says `implementing` or `verifying`. The verifier is never the author: a fresh subagent with none of the implementation context checks the work against the approved spec before the pull request.

### Step 0: Resume

Read `state.md`, `spec.md`, `docs/refinement/decisions.md` and, if it exists, `verify.md`. If `verify.md` holds a round that is not closed, continue it; never start a third round.

### Step 1: Check that there is something to verify

1. Run `scripts/validate_spec.py <task-dir> --require-approved`. If the spec is not approved, stop and route back to the spec phase.
2. Take the base from the `Spec commit` line of `state.md` when `git merge-base --is-ancestor <commit> HEAD` succeeds. If the line is missing or the commit is not in this branch's history, ask the user for the base branch or commit.
3. Ask once whether the team's implementation skill saved its approved plan, and where (a file path, or `none`). Record the answer on the `Implementation plan` line of `state.md`. The plan only helps the verifier find the code; the spec is what it verifies.
4. Run `git log --oneline <base>..HEAD` and `git status --short`. If there are no commits after the base, the implementation is not there yet: say so and stop. If the tree has uncommitted changes, ask the user to commit or stash them first, because the verifier checks commits, not a moving tree.
5. Record `HEAD` as the head commit for this round.

### Step 2: Dispatch the verifier

Start one fresh subagent. Give it only: the path of `spec.md`, the implementation plan's path when `state.md` names one, the base and head commits, the test command the repository uses (ask the user once if you cannot find it in the README, Makefile or package scripts) and the prompt below, word for word. Do not give it this conversation, your notes or your opinion of the work.

```
You verify an implementation you did not write. Read spec.md, and the implementation plan when one is given (only to find where the code went; spec.md is what you verify), then the diff `git diff BASE..HEAD -- . ':!docs/refinement'`.
For every acceptance criterion AC-N in spec.md:
- Find the code and the test that make it true. Run the tests that cover it.
- When a test is missing or unclear, confirm the behavior with one throwaway probe (a script or a request) and delete the probe afterwards. Never edit tracked files.
- Give PASS only when a test or a probe showed the outcome the AC states, with its concrete value. Give FAIL when a run showed a different outcome or nothing shows it at all.
- Write one line of evidence: the test name and file, or the probe and what it printed.
Also report anything the diff does that a business rule in spec.md forbids, as a finding.
Reply with the table | AC | Verdict | Evidence | and a Findings list. Report only what a run showed; style and weak tests are notes, not findings.
```

Without subagents, ask the user to run the prompt in a new session and paste the answer back, and write `self-verified` on the `**Mode**` line.

### Step 3: Write verify.md

Copy `assets/verify-template.md` to `docs/refinement/<task>/verify.md` (or add a new round section to it) and fill it from the verifier's answer, without changing a verdict. Set `**Verdict**` to `FAIL` if any AC is FAIL, otherwise `PASS`. Run `scripts/validate_verify.py <task-dir>` and fix every error until it exits `0`. Set `state.md` to `verifying`.

### Step 4: Fix the FAILs

When every AC is PASS, go to Step 5.

Otherwise present each FAIL with its evidence and the fix you propose, and ask the user whether to fix them here. On yes:

1. Fix one FAIL at a time with a test that fails before the fix and passes after it. Never weaken, skip or delete a test to get a PASS.
2. One commit per fix, following the repository's convention, with the AC it closes in the message.
3. When all are fixed, run Steps 1 to 3 again as round 2 with a new fresh subagent.

Stop after round 2. A FAIL left after it goes to the user with its evidence; never mark it PASS yourself. A finding the user decides to accept is added as a `D-N` entry in `state.md` with their words, and stays FAIL in `verify.md` with a note.

### Step 5: Close the phase

1. Commit `verify.md` and `state.md` the same way as the earlier phases (`docs(refinement): <task> verified`). Never push.
2. Set `state.md` to `verified` when every AC is PASS, with next step `open the pull request`.
3. Report: the verdict, the number of ACs that passed, any FAIL the user accepted, and the head commit that was verified. The pull request itself is the user's or the team's skill's to open.
