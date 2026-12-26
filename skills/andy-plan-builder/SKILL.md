---
name: andy-plan-builder
description: Reads an approved spec.md and writes plan.md as vertical slices, each one an end-to-end outcome someone can watch and test, each listing the acceptance criteria (AC-1, AC-2...) it covers, with every AC covered and no horizontal layers, then stops so another skill or window implements it. Use when the user says "plan this spec", "write the plan", "create plan.md", "break the spec into slices", "gera o plan", "planeja a spec", "quebra em fatias", or right after andy-spec-builder records an approval. Do NOT use to research or write the spec (use andy-spec-builder), on a spec that is not approved, or to implement, commit or verify code.
license: CC-BY-4.0
metadata:
  author: Andressa Ribeiro - github.com/andressarfn
  version: 1.0.0
---

# Andy Plan Builder

Turn an approved spec into the one plan a builder follows slice by slice.

## Purpose

`plan.md` says only what to implement: the whole spec or the part the user picks, cut into vertical slices. Each slice delivers one outcome end to end, proves it with tests, and becomes one commit. The builder is often a different agent in a different window with none of this conversation, so the plan plus the spec must be enough. This skill writes the plan, checks it, and stops before any code.

## Overview

```
RESUME? → GATE CHECK → READ → SLICE → WRITE PLAN → CHECK → STOP
                                                            ↓
                                              implementation skill
```

```
.refinement/<task>/
├── spec.md        # approved, read-only here
├── decisions.md   # append-only; planning decisions are added here
├── progress.md    # set to plan-ready at the end
└── plan.md        # written by this skill
```

## When to Use

- "Gera o plan.md a partir da spec"
- "Break this spec into vertical slices"
- Right after `andy-spec-builder` records the approval line
- Replanning after the spec changed and was approved again

## Do NOT Use For

- Researching or writing the spec → use `andy-spec-builder`
- A spec without the approval line → go back to `andy-spec-builder` for the gate
- Implementing, committing or verifying → use the implementation or verify skill

## Quick Start

```bash
# Before planning: the spec must be approved
python3 "<skill-dir>/scripts/check_plan.py" .refinement/<task> --spec-only

# After writing or editing plan.md
python3 "<skill-dir>/scripts/check_plan.py" .refinement/<task>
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

Copy `assets/plan-template.md` to `.refinement/<task>/plan.md` and fill it. Section headings and field labels stay in English; prose follows the user's language. For each slice:

- **Covers**: the AC ids, comma separated (`AC-1, AC-3`)
- **Outcome**: what someone can watch once the slice lands
- **Changes**: the areas and modules touched, enough to orient the builder, not a file-by-file script
- **Tests**: "Every new behavior well tested", followed by the behaviors this slice must prove
- **Done when**: tests pass and the outcome is observable
- **Depends on**: earlier slices, or `none`

Fill `## AC coverage` so each AC row names its slices. Keep the `## Implementation handoff` section from the template; the implementation skill reads it.

### Step 5: Check the plan

Run `scripts/check_plan.py <task-dir>`. Fix every error and rerun until it exits `0`. Read each warning: a warning about a possible horizontal slice means the title names a layer instead of an outcome; rename it or merge the slice.

### Step 6: Stop and hand off

Set `progress.md` to `plan-ready` with next step `implement Slice 1`. Present, in this order:

1. The slices, one line each with the ACs they cover
2. Risks or planning decisions the user may want to change
3. The path to `plan.md`

Do not implement, commit or create branches. The implementation happens in another skill, usually in a fresh window that starts from `plan.md`.

## Common Use Cases

| Situation | What to do |
| --- | --- |
| Spec has 3 ACs about one endpoint | Often one or two slices; do not invent slices to look thorough |
| User wants only part of the spec now | Plan the named ACs; list the others under `## Not in this plan` |
| Spec approved again after a change | Replan only the slices not committed yet; keep committed slices as they are |
| An AC cannot land without a migration | Put the migration inside the first slice that needs it, log the strategy in decisions.md, and list it under Risks |
| Spec is still a draft | Stop at Step 1 and point to andy-spec-builder |

## Best Practices

- **Slice by outcome, never by layer.** If a slice's title is a layer name, it is horizontal.
- **Every AC has a home.** The coverage table is how the verify phase later checks the work.
- **The plan is additive to the spec.** If planning reveals a product decision the spec missed, stop and send it back to andy-spec-builder instead of deciding it here.
- **Keep the builder free inside the conventions.** The plan fixes what is hard to reverse; names and file placement are settled in the diff.
- **One slice, one commit.** Size slices so each fits one reviewable commit.

## Examples

### Example 1: Approved export spec

User says: "gera o plan da export-orders-csv"

Actions:
1. `check_plan.py .refinement/export-orders-csv --spec-only` exits 0.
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

## Troubleshooting

**check_plan.py: AC-N is not covered by any slice** — add it to the slice that delivers it, or add a slice. If it truly belongs to a later plan, list it under `## Not in this plan` with the reason.

**check_plan.py: slice covers unknown AC** — the slice names an AC that is not in spec.md. Fix the id; never add ACs in the plan.

**check_plan.py: spec is not approved** — stop and send the user back to andy-spec-builder. Do not write the approval line.

**plan.md not found (exit 2)** — the plan has not been written yet, or the path is wrong. Pass the task folder, `.refinement/<task>`.

**The spec misses a decision the plan needs** — stop planning, add the question to the spec's Open questions, and point to andy-spec-builder so the spec is approved again.

## Resources

- `assets/plan-template.md` — the plan layout, including the implementation handoff. Copy it in Step 4.
- `references/vertical-slices.md` — how to tell vertical from horizontal slices, with before and after cuts. Read it when a slice feels like a layer or when the check warns.
- `scripts/check_plan.py` — checks the approval, slice fields, AC coverage and horizontal titles. Run it; its messages say what to fix.
