---
name: andy-refinement
description: Runs the work team's refinement flow for a backend task in three phases, routed by the progress.md in docs/refinement. Research and spec writes spec.md with business rules and numbered verifiable acceptance criteria, stops for approval, commits it, writes it to the backend Jira subtask and moves the story to ready for development. Plan writes plan.md in vertical slices, stops for approval, commits it and offers to move the story to the sprint backlog. Verify runs after the team's implementation skill, with a fresh subagent that checks the diff against the spec and writes verify.md with PASS or FAIL per AC. Every Jira change waits for the user's yes. Use when the user says "faz o research", "refina essa tarefa", "gera a spec", "gera o plan", "roda o verify", "verifica a implementação", "research this task" or "refinamento técnico". Do NOT use for personal projects (use tlc-spec-lean), to implement the slices, to create Jira stories, or when refinement must come from a PRD or JSDR pipeline.
license: CC-BY-4.0
metadata:
  author: Andressa Ribeiro - github.com/andressarfn
  version: 2.0.0
---

# Andy Refinement

One skill for a work task from research to verification, with a human gate between every phase.

## Purpose

Most rework starts before the code: a product decision nobody asked, an acceptance criterion no run can settle, a plan cut by layer. This skill turns a backend task into an approved spec (the refinement the team reads in Jira), an approved plan (the implementation path, kept in the repository) and, after the team's implementation skill builds it, an independent verification. Each phase ends at a gate the user approves in their own words.

## Overview

```
Phase 1: RESEARCH → SPEC → gate → commit → Jira: subtask + Pronto para desenvolvimento → "plan now?"
Phase 2: PLAN (vertical slices) → gate → commit → Jira: "move to sprint backlog?" + assign
         ── team's implementation skill builds the slices ──
Phase 3: VERIFY (fresh subagent, PASS or FAIL per AC) → fix FAILs → round 2 → commit
```

Every artifact is committed in the work repository, so any worktree and any later session can read it:

```
docs/refinement/
├── jira.md            # team Jira conventions, asked once
└── <task>/
    ├── spec.md        # the refinement: problem, why, rules, allowed and not allowed, AC-1..N
    ├── decisions.md   # append-only log D-001, D-002...
    ├── progress.md    # phase, next step, Jira keys, plan commit (overwritten)
    ├── plan.md        # vertical slices, each listing the ACs it covers
    └── verify.md      # PASS or FAIL per AC with evidence, per round
```

## Rules

These hold in every phase, even before a reference file is read.

1. **Route by `progress.md`.** Read `progress.md`, `decisions.md` and the task's files before doing anything, and continue from the phase they show. Never start a second folder for the same task, and never redo a phase that is approved.
2. **Ask, then stop.** Every gray area that belongs to the user is asked with your recommendation. An approval is the user's own words, written as `**Approved**: YYYY-MM-DD - user: "their words"`, never one they did not give. Silence and "looks good so far" are not approval.
3. **Every Jira change waits for the user's yes in this session.** Show the full list of changes first. An approval of the spec or the plan is not a yes to Jira.
4. **Commit only `docs/refinement/`, locally, at each gate.** Name the paths; never push without the user's go-ahead for that action.
5. **The verifier is never the author.** Verification runs in a fresh subagent that never saw the implementation.
6. **Files hold the run.** Write each answer and decision into the files in the turn it arrives; a compaction keeps the files, not the chat.

## Phase routing

| `progress.md` says | Do | Read |
| --- | --- | --- |
| missing, `research`, `spec-awaiting-approval` | Research, write and gate the spec, commit, Jira Stage 1 | `references/research-and-spec.md` |
| `spec-approved` | Commit if not done, then Jira Stage 1 | `references/research-and-spec.md` (Steps 8 to 10) |
| `ready-for-development` | Ask whether to make the plan; on yes, plan | `references/planning.md` |
| `plan-ready` | Present the plan for approval | `references/planning.md` (Step 6 on) |
| `plan-approved`, `in-sprint-backlog` | Offer the sprint move if not done; otherwise the task waits for implementation | `references/planning.md` (Step 8) |
| `implementing`, or the user says the slices are done | Verify | `references/verification.md` |
| `verifying` | Continue the open round | `references/verification.md` |
| `verified` | Report the verdict; nothing is left in this skill | none |

## When to Use

- "Faz o research e gera a spec dessa história" / "refina essa tarefa"
- "Gera o plan" for a task whose spec is approved
- "Já implementei, roda o verify" after the team's implementation skill
- Resuming any of these after a compaction or in a new worktree

## Do NOT Use For

- Personal projects → use `tlc-spec-lean`; this skill follows the work team's flow
- Implementing the slices → use the team's implementation skill, starting from `plan.md`
- Creating Jira stories → the story is the product team's; this skill adds only the backend subtask
- Refinement that must come from a PRD or JSDR pipeline → use that pipeline's skill

## Quick Start

```bash
python3 "<skill-dir>/scripts/check_spec.py"   docs/refinement/<task> [--require-approved]
python3 "<skill-dir>/scripts/check_plan.py"   docs/refinement/<task> [--spec-only | --require-approved]
python3 "<skill-dir>/scripts/check_verify.py" docs/refinement/<task>
```

Resolve `<skill-dir>` as the folder that contains this `SKILL.md`. Python 3.8+, standard library only. Exit codes: `0` pass, `1` problems found, `2` a file is missing. On Windows use `python` or `py -3`. Run a script rather than read it: its messages say what to fix.

## Instructions

### Step 1: Find the task and its phase

Identify the task slug (kebab-case, from the Jira key or title) and look for `docs/refinement/<task>/progress.md` at the repository root. Pick the row in Phase routing and read that reference completely before acting.

### Step 2: Run the phase

Follow the reference for the phase. Each one ends at a stop for the user: an approval, a yes to the Jira changes, or the question about the next phase.

### Step 3: Report at each stop

Lead with the verdict, then what is needed from the user. At a spec or plan gate: the ACs or slices one line each, blocking questions with your recommendation, defaults to correct, and the file path. At a Jira stop: the exact list of changes. After verify: the verdict per AC and the head commit verified.

## Common Use Cases

| Situation | What to do |
| --- | --- |
| Story exists in Refinamento técnico, no subtasks | Phase 1; after the spec gate, propose the backend subtask with the refinement and the move to Pronto para desenvolvimento |
| User asks for the plan on a draft spec | Stop; present the spec for approval first |
| User wants the plan written to Jira | Explain that the plan stays in `docs/refinement/<task>/plan.md`; Jira gets the spec |
| Verify finds a FAIL | Show it with evidence, fix on the user's yes with a test, run round 2 with a new subagent |
| No Jira connector in the session | Commit as usual; hand over the Jira text ready to paste and the moves as manual steps |
| Personal side project | Point to `tlc-spec-lean` |

## Best Practices

- **The spec is the refinement; the plan is the path.** Jira gets the spec; the plan stays next to the code.
- **One term per concept.** Pick one name for each thing in the spec and use it in the plan and in Jira.
- **Slice by outcome, never by layer.** If a slice title is a layer name, it is horizontal.
- **Evidence or it did not pass.** A PASS in `verify.md` names the test or probe that showed it.
- **Keep the reference files separate.** Load only the phase you are in, so the context stays small.

## Examples

### Example 1: New task

User says: "refina a PAY-1234, retry de reembolso"

Actions: no `progress.md` exists, so Phase 1. Create `docs/refinement/pay-1234-refund-retry/`, record Jira story PAY-1234, research the refunds module, ask the gray areas, write spec.md, run `check_spec.py` until it exits 0, and stop for approval.

Result: the user sees AC-1..AC-4 and two questions with recommendations. Nothing is committed or written to Jira yet.

### Example 2: Spec approved

User says: "aprovado, pode seguir"

Actions: write the approval line, commit the task folder, read PAY-1234 (Refinamento técnico, no backend subtask) and ask: "Can I create [BE] Retry failed refunds under PAY-1234 with this refinement and move PAY-1234 to Pronto para desenvolvimento?" On "pode", make both changes, read them back, then ask whether to make the plan now.

Result: the story is ready for development with the refinement on its backend subtask, and the plan is offered.

### Example 3: Back after implementing

User says: "implementei as fatias, roda o verify"

Actions: `progress.md` says `in-sprint-backlog` with a plan commit. Check there are commits after it and a clean tree, dispatch a fresh subagent with spec.md, plan.md, the base and head commits and the fixed prompt, write `verify.md` round 1, run `check_verify.py`.

Result: AC-1, AC-2 and AC-4 PASS with test names; AC-3 FAIL because the retry limit is 5, not 3. The agent proposes the fix and waits for the user's yes.

## Troubleshooting

**check_spec.py or check_plan.py fails** — read the message: AC numbering, vague wording, a missing approval line, an AC no slice covers. Fix it and rerun; never edit the script to pass.

**check_verify.py: AC-N has no row** — the verifier skipped a criterion. Ask the same subagent for that AC only, or run a new one; never fill the row yourself.

**No commits after the plan commit** — the implementation is not there yet, or `Plan commit` is wrong. Ask for the base branch or commit.

**A Jira write fails or the transition is not offered** — report the item and Jira's message, keep what succeeded, list the transitions Jira offers, ask which one, and save it in `docs/refinement/jira.md`.

**No subagents available** — run the verifier prompt in a new session, paste the answer back, and mark the round `self-verified`.

## Resources

- `references/research-and-spec.md` — Phase 1 step by step. Read it for any row of Phase routing that points to it.
- `references/planning.md` — Phase 2 step by step.
- `references/verification.md` — Phase 3, including the verifier prompt and the fix rounds.
- `references/jira.md` — the two Jira stages, the refinement template and the format of `docs/refinement/jira.md`. Read it before any Jira call.
- `references/vertical-slices.md` — how to tell vertical from horizontal slices. Read it when a slice feels like a layer.
- `references/decisions-and-progress.md` — entry format for decisions.md and every phase value of progress.md.
- `assets/spec-template.md`, `assets/plan-template.md`, `assets/verify-template.md`, `assets/decisions-template.md`, `assets/progress-template.md` — starting files for each artifact.
- `scripts/check_spec.py`, `scripts/check_plan.py`, `scripts/check_verify.py` — deterministic checks for each phase.
