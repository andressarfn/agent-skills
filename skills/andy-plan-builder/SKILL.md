---
name: andy-plan-builder
description: Reads an approved spec.md and writes plan.md as vertical slices, each one an end-to-end outcome someone can watch and test, each listing the acceptance criteria (AC-1, AC-2...) it covers, with every AC covered and no horizontal layers, then, after the user approves the plan, commits it, adds it to the backend Jira subtask and moves the story to the sprint backlog, each Jira change only on the user's yes. Built for work tasks. It stops before implementation. Use when the user says "plan this spec", "write the plan", "create plan.md", "break the spec into slices", "gera o plan", "planeja a spec", "quebra em fatias", "escreve o refinamento no Jira", "cria a subtask de back", or right after andy-spec-builder records an approval. Do NOT use to research or write the spec (use andy-spec-builder), on a spec that is not approved, for personal projects (use tlc-spec-lean), to create Jira stories, or to implement or verify code.
license: CC-BY-4.0
metadata:
  author: Andressa Ribeiro - github.com/andressarfn
  version: 1.2.0
---

# Andy Plan Builder

Turn an approved spec into the one plan a builder follows slice by slice.

## Purpose

`plan.md` says only what to implement: the whole spec or the part the user picks, cut into vertical slices. Each slice delivers one outcome end to end, proves it with tests, and becomes one commit. The builder is often a different agent in a different window with none of this conversation, so the plan plus the spec must be enough. This skill writes the plan, checks it, and stops before any code.

## Overview

```
RESUME? → GATE CHECK → READ → SLICE → WRITE PLAN → CHECK → HUMAN GATE → COMMIT → JIRA → STOP
                                                                                         ↓
                                                                           implementation skill
```

```
docs/refinement/<task>/
├── spec.md        # approved, read-only here
├── decisions.md   # append-only; planning decisions are added here
├── progress.md    # set to plan-ready at the end
└── plan.md        # written by this skill
docs/refinement/jira.md  # team Jira conventions, shared by every task (asked once)
```

## When to Use

- "Gera o plan.md a partir da spec"
- "Break this spec into vertical slices"
- Right after `andy-spec-builder` records the approval line
- Replanning after the spec changed and was approved again
- "Escreve o refinamento no Jira" for a task whose plan is approved

## Do NOT Use For

- Researching or writing the spec → use `andy-spec-builder`
- A spec without the approval line → go back to `andy-spec-builder` for the gate
- Creating a Jira story → the story is the product team's; this skill only adds the backend subtask under an existing one
- Personal projects → use `tlc-spec-lean`; these skills follow the work team's flow
- Implementing or verifying → use the implementation or verify skill

## Quick Start

```bash
# Before planning: the spec must be approved
python3 "<skill-dir>/scripts/check_plan.py" docs/refinement/<task> --spec-only

# After writing or editing plan.md
python3 "<skill-dir>/scripts/check_plan.py" docs/refinement/<task>

# Before any Jira change: the plan must be approved too
python3 "<skill-dir>/scripts/check_plan.py" docs/refinement/<task> --require-approved
```

Resolve `<skill-dir>` as the folder that contains this `SKILL.md`. Python 3.8+, standard library only. Exit codes: `0` pass, `1` problems found, `2` spec.md or plan.md missing. On Windows use `python` or `py -3`.

## Instructions

### Step 0: Resume if a plan exists

If `plan.md` already exists, read `progress.md`, `decisions.md`, `spec.md` and `plan.md` first. If `progress.md` says `implementing` or later, do not rewrite the plan: slices may already be committed. Tell the user and ask whether they want a replan of the slices that are not committed yet.

### Step 1: Gate check

Run `scripts/check_plan.py <task-dir> --spec-only`. It confirms that `spec.md` has the line `**Approved**: YYYY-MM-DD - user: "..."` and that its ACs are numbered.

If the spec is not approved, stop. Say so in one line and point to `andy-spec-builder`. Never plan from a draft, and never add an approval line yourself.

### Step 2: Read everything the plan rests on

1. Read `spec.md` and `decisions.md` completely. Every `active` decision constrains the plan.
2. Read the code the spec touches, read-only, to find where each AC lands: entry points, data, existing tests and conventions. Subagents may do read-only side searches.
3. Ask which ACs to plan only if the user said "part of the spec" without naming them. Otherwise plan all of them.

### Step 3: Cut vertical slices

A slice is one outcome someone can watch: a request that now returns the new field, a screen that now shows the export button and downloads the file. It crosses every layer it needs (data, logic, interface, tests) to deliver that outcome.

- **Forbidden**: horizontal slices such as "create all the models", "write the migrations", "build the API layer", "add the frontend". They prove nothing on their own.
- Preparation that proves nothing alone (a nullable column, a client with no caller) belongs inside the first slice that uses it, not in a slice of its own.
- Order slices so each one leaves the product working. The first slice is the thinnest path that proves the core AC.
- Each slice lists the ACs it covers. Every AC in the spec is covered by at least one slice.
- Default to one plan. Split into separate task folders only when a piece cannot land before another without breaking production, or waits on someone else.

When a planning choice has more than one defensible answer and is hard to reverse (a migration strategy, a public contract), append it to `decisions.md` and mention it in the plan's `## Risks`. Choices that are easy to change in the diff (names, placement inside the conventions) stay with the builder.

### Step 4: Write plan.md

Copy `assets/plan-template.md` to `docs/refinement/<task>/plan.md` and fill it. Section headings and field labels stay in English; prose follows the user's language. For each slice:

- **Covers**: the AC ids, comma separated (`AC-1, AC-3`)
- **Outcome**: what someone can watch once the slice lands
- **Changes**: the areas and modules touched, enough to orient the builder, not a file-by-file script
- **Tests**: "Every new behavior well tested", followed by the behaviors this slice must prove
- **Done when**: tests pass and the outcome is observable
- **Depends on**: earlier slices, or `none`

Fill `## AC coverage` so each AC row names its slices. Keep the `## Implementation handoff` section from the template; the implementation skill reads it.

### Step 5: Check the plan

Run `scripts/check_plan.py <task-dir>`. Fix every error and rerun until it exits `0`. Read each warning: a warning about a possible horizontal slice means the title names a layer instead of an outcome; rename it or merge the slice.

### Step 6: Human gate for the plan

Set `progress.md` to `plan-ready` and stop. Present, in this order:

1. The slices, one line each with the ACs they cover
2. Risks or planning decisions the user may want to change
3. The path to `plan.md`

Only when the user approves in their own words, replace the `**Status**: draft` line in `plan.md` with `**Approved**: YYYY-MM-DD - user: "their exact words"`, append the approval to `decisions.md`, set `progress.md` to `plan-approved`, and run `scripts/check_plan.py <task-dir> --require-approved`. Never write an approval the user did not give. If they ask for changes, apply them and return to Step 5.

### Step 7: Commit the plan

Commit only the files under `docs/refinement/<task>/` (and `docs/refinement/jira.md` if it changed), naming each path, so unrelated staged changes stay out. Follow the repository's commit convention; without one, use `docs(refinement): <task> plan approved`. Commit on the current branch, locally. Never push: pushing needs the user's go-ahead for that action. Tell the user the commit hash and branch, because other worktrees see the plan once they are on that branch or it is merged.

### Step 8: Publish the plan to Jira

Read `references/jira-refinement.md`, section "Stage 2: after the plan", and follow it. In short:

1. Read the story from the `Jira story` line in `progress.md` and the backend subtask from the `Jira subtask` line. If either is missing, ask; if there is no story, give the text ready to paste and stop.
2. Propose adding the `Technical plan` section (slices with their ACs, risks) to the backend subtask's description, keeping what Stage 1 wrote.
3. Ask whether to move the story to the sprint backlog, and propose assigning the story and every subtask that has no assignee. Ask who to assign when `docs/refinement/jira.md` does not say.
4. Show every change at once and make them only after the user's yes in this session. A yes to the plan is not a yes to Jira. Read each item back after writing it.
5. Without a Jira connector, give the text ready to paste and the same list as manual steps.

Set `progress.md` to `in-sprint-backlog` once the story moved, or keep `plan-approved` when the user said not yet or did it by hand, and commit the updated `progress.md` the same way as Step 7.

### Step 9: Stop and hand off

Set the next step in `progress.md` to `implement Slice 1`. Do not implement, create branches or commit anything outside `docs/refinement/`. The implementation happens in another skill, usually in a fresh window that starts from `plan.md`.

## Common Use Cases

| Situation | What to do |
| --- | --- |
| Spec has 3 ACs about one endpoint | Often one or two slices; do not invent slices to look thorough |
| User wants only part of the spec now | Plan the named ACs; list the others under `## Not in this plan` |
| Spec approved again after a change | Replan only the slices not committed yet; keep committed slices as they are |
| An AC cannot land without a migration | Put the migration inside the first slice that needs it, log the strategy in decisions.md, and list it under Risks |
| Spec is still a draft | Stop at Step 1 and point to andy-spec-builder |
| Story is in ready for development and the backend subtask holds the spec | Propose adding the plan to the subtask, the move to the sprint backlog and the missing assignments in one list; act on the user's yes |
| No backend subtask yet (Stage 1 was skipped) | Propose creating it with the full refinement, spec and plan together |
| No Jira connector in this session | Give the refinement ready to paste and the moves as manual steps |

## Best Practices

- **Slice by outcome, never by layer.** If a slice's title is a layer name, it is horizontal.
- **Every AC has a home.** The coverage table is how the verify phase later checks the work.
- **The plan is additive to the spec.** If planning reveals a product decision the spec missed, stop and send it back to andy-spec-builder instead of deciding it here.
- **Keep the builder free inside the conventions.** The plan fixes what is hard to reverse; names and file placement are settled in the diff.
- **One slice, one commit.** Size slices so each fits one reviewable commit.
- **Jira is read by the whole team.** Show every change before making it, and never write to Jira on an approval the user did not give in this session.

## Examples

### Example 1: Approved export spec

User says: "gera o plan da export-orders-csv"

Actions:
1. `check_plan.py docs/refinement/export-orders-csv --spec-only` exits 0.
2. Read spec.md (AC-1 filters, AC-2 row limit, AC-3 permission, AC-4 file name), decisions.md and the orders module.
3. Cut: Slice 1 "User downloads a CSV of the filtered orders" covers AC-1, AC-4; Slice 2 "Export refuses more than 50,000 rows with the message" covers AC-2; Slice 3 "Users without orders:read cannot export" covers AC-3.
4. Write plan.md, run `check_plan.py` until it exits 0, set progress to plan-ready.

Result: three vertical slices, every AC covered, and the agent stops.

### Example 2: Draft spec

User says: "planeja a spec do retry de reembolso"

Actions: `check_plan.py --spec-only` exits 1 because the approval line is missing.

Result: the agent says the spec is not approved yet and points to andy-spec-builder. No plan.md is written.

### Example 3: Horizontal draft corrected

Draft slices: "Slice 1: Database migrations", "Slice 2: API endpoints", "Slice 3: Frontend".

Actions: `check_plan.py` warns that the titles name layers. The agent recuts into "Slice 1: Admin sees the refund retry count on the order page" (migration, endpoint field and UI together) and "Slice 2: A failed refund retries up to 3 times".

Result: two vertical slices, each one testable on its own.

### Example 4: Publish the plan to Jira

User says: "aprovado o plano"

Actions:
1. Record the plan approval, run `check_plan.py --require-approved`, and commit `docs/refinement/pay-1234-refund-retry/`.
2. Read story PAY-1234 (status "Pronto para desenvolvimento", no assignee) and its backend subtask PAY-1240, which holds the Stage 1 refinement.
3. Propose: add the Technical plan section to PAY-1240; move PAY-1234 to the sprint backlog; assign PAY-1234 and PAY-1240 to the user. Ask "Can I make these 3 changes?"
4. On "pode", make each change, read each back, set progress to `in-sprint-backlog` and commit it.

Result: the backend subtask holds the spec and the plan, the story is in the sprint backlog and assigned, and the front-end subtask is untouched.

## Troubleshooting

**check_plan.py: AC-N is not covered by any slice** — add it to the slice that delivers it, or add a slice. If it truly belongs to a later plan, list it under `## Not in this plan` with the reason.

**check_plan.py: slice covers unknown AC** — the slice names an AC that is not in spec.md. Fix the id; never add ACs in the plan.

**check_plan.py: spec is not approved** — stop and send the user back to andy-spec-builder. Do not write the approval line.

**plan.md not found (exit 2)** — the plan has not been written yet, or the path is wrong. Pass the task folder, `docs/refinement/<task>`.

**The Jira transition to the sprint backlog is not offered** — the workflow names it differently or the story is in another status. List the transitions Jira offers, ask the user which one, and save the answer in `docs/refinement/jira.md`.

**The Jira write fails** (permission, required field) — report the item that failed and Jira's message, keep the others as they are, and give the text ready to paste for that item.

**The spec misses a decision the plan needs** — stop planning, add the question to the spec's Open questions, and point to andy-spec-builder so the spec is approved again.

## Resources

- `assets/plan-template.md` — the plan layout, including the implementation handoff. Copy it in Step 4.
- `references/vertical-slices.md` — how to tell vertical from horizontal slices, with before and after cuts. Read it when a slice feels like a layer or when the check warns.
- `references/jira-refinement.md` — the two Jira stages, the refinement template and the format of `docs/refinement/jira.md`. Read the Stage 2 section before Step 8.
- `scripts/check_plan.py` — checks the spec and plan approvals, slice fields, AC coverage and horizontal titles. Run it; its messages say what to fix.
