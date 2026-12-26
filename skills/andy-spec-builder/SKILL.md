---
name: andy-spec-builder
description: Researches a task from a plain request, ticket, thread or codebase and writes spec.md with the problem, the why, business rules, what is allowed and not allowed, and numbered verifiable acceptance criteria (AC-1, AC-2...), logs decisions in an append-only decisions.md and stops for human approval; after approval it commits the refinement, writes it to the backend Jira subtask and moves the story to ready for development, each Jira change only on the user's yes. Built for work tasks, without a PRD or JSDR. Use when the user says "research this task", "refine this task", "write the spec", "create spec.md", "spec this feature", "faz o research", "refina essa tarefa", "gera a spec", "refinamento técnico", or starts the research phase of a research, plan, implement, verify flow. Do NOT use to write plan.md (use andy-plan-builder), for personal projects (use tlc-spec-lean), to implement or verify code, or when the refinement must come from an existing PRD or JSDR pipeline.
license: CC-BY-4.0
metadata:
  author: Andressa Ribeiro - github.com/andressarfn
  version: 1.2.0
---

# Andy Spec Builder

Turn a task into one spec a human approves before anyone plans or writes code.

## Purpose

The research phase decides what to build and why. Its only output is `docs/refinement/<task>/spec.md`: what was researched and what was decided, written as requirements, not as a file-by-file recipe. A spec that leaves a product decision open, or an acceptance criterion that one run cannot settle, turns into a guess during implementation. This skill closes those gaps, records the approval in the repository and in Jira, and then stops.

## Overview

```
RESUME? → SET UP → RESEARCH → ASK → WRITE SPEC → CHECK → HUMAN GATE → COMMIT → JIRA → ASK TO PLAN
                                                                                            ↓ yes
                                                                                   andy-plan-builder
```

All state lives in files committed to the work repository, so the work survives a compaction or a new session and any worktree can read it:

```
docs/refinement/<task>/
├── spec.md        # problem, why, rules, allowed and not allowed, AC-1..N
├── decisions.md   # append-only log D-001, D-002...
└── progress.md    # current phase and next step (overwritten)
docs/refinement/jira.md  # team Jira conventions, shared by every task (asked once)
```

`plan.md`, `verify.md` and the implementation belong to other skills. This skill never writes them.

## When to Use

- "Research this task and write the spec"
- "Refina essa tarefa" / "Faz o research e gera a spec.md"
- A ticket, Slack thread, meeting transcript or a one-line request that needs to become requirements
- Resuming a spec that is still a draft or waiting for approval

## Do NOT Use For

- Writing `plan.md` from an approved spec → use `andy-plan-builder`
- Personal projects → use `tlc-spec-lean`; these skills follow the work team's flow
- Implementing or verifying code → use the implementation or verify skill
- Refinement that must follow an existing PRD or JSDR pipeline → use that pipeline's skill
- Questions that need an answer, not a spec ("how does X work?")

## Quick Start

```bash
# After writing or editing spec.md
python3 "<skill-dir>/scripts/check_spec.py" docs/refinement/<task>

# Confirm the spec carries the approval line (used before planning)
python3 "<skill-dir>/scripts/check_spec.py" docs/refinement/<task> --require-approved
```

Resolve `<skill-dir>` as the folder that contains this `SKILL.md`. Python 3.8+, standard library only. Exit codes: `0` pass, `1` problems found, `2` spec.md missing. On Windows use `python` or `py -3`.

## Instructions

### Step 0: Resume if the task already exists

If `docs/refinement/<task>/` exists, read `progress.md`, `decisions.md` and `spec.md` before anything else, and continue from the phase `progress.md` names. Never start a second spec for the same task. If `progress.md` says `spec-approved` or later, the research is done: tell the user and point to `andy-plan-builder`.

### Step 1: Set up the task folder

1. Pick a task slug in kebab-case from the ticket id or title (`pay-1234-refund-retry`, `export-orders-csv`). Ask only if two slugs are equally plausible.
2. Create `docs/refinement/<task>/` at the repository root (or the current folder when there is no repository).
3. Create `decisions.md` and `progress.md` from `assets/decisions-template.md` and `assets/progress-template.md`. Set the phase to `research`.
4. Ask whether the task already has a Jira story, and its key (`PAY-1234`). Usually the story exists and its subtasks do not. Record the answer on the `Jira story` line of `progress.md` (`PAY-1234` or `none`). Do not write to Jira here: `andy-plan-builder` publishes the refinement after the plan is approved.
5. `docs/refinement/` is committed to the repository, so every worktree and every later session can read it. Commits happen at the approval steps below, never during research.

### Step 2: Research

Read every source the user gave completely before forming a view: the request, linked tickets, threads, transcripts, docs, and the code that the task touches. Use the tools and MCP servers that are available; if a source the task needs cannot be reached, say which one and continue with the rest.

- Read the code read-only. Find the current behavior, the entry points, the rules already enforced, and the tests that cover the area.
- Use subagents only for read-only side searches. The spec is written in this window.
- Record every source you relied on, with where it is, for the `## Sources` section.
- Separate what the code already settles from what someone has to decide. Only the second becomes a question.

Expected output: a short list of findings, a list of gray areas, and the sources.

### Step 3: Ask the gray areas

A gray area is a decision that belongs to the user, has more than one defensible answer, and is not settled by the code or the sources. Never fill one with an assumption to save a question.

1. Ask all blocking gray areas in one message, numbered, each with your recommended answer and its tradeoff in one line.
2. Write each answer into `decisions.md` in the turn it arrives (format in `references/decisions-and-progress.md`). A compaction keeps the file, not the chat.
3. Gray areas that do not block the spec go to `## Open questions` with a recommended default.

### Step 4: Write spec.md

Copy `assets/spec-template.md` to `docs/refinement/<task>/spec.md` and fill it. Section headings stay in English; prose follows the user's language. Rules for the content:

- **Problem and Why**: the pain today and the reason it matters now, in plain words. Quote the source when the reason came from someone.
- **Business rules**: one rule per line, `BR-1`, `BR-2`. A rule says what must hold, not where the code goes.
- **Allowed and not allowed**: explicit boundaries, including what is out of scope.
- **Acceptance criteria**: one observable outcome each, numbered `AC-1`, `AC-2` in order, each with a concrete value that one run settles (a status code, a field, a count, a message, a limit). "Works properly", "handles errors gracefully" or "is fast" is not a criterion. Write them in a When/Then shape when it helps.
- **Design notes**: only new design the agent could not discover by reading the code (a new contract, a new state, a migration). Delete the section when there is none.
- **Tests**: do not list individual tests. The rule for implementation is that every new behavior is well tested; the ACs say what behavior.
- Focus on requirements. Do not dictate file-by-file changes; the plan and the builder settle those.

### Step 5: Check the spec

Run `scripts/check_spec.py` against the task folder. Fix every error it reports and run it again until it exits `0`. Then reread the spec cold and ask: could a builder with none of this conversation implement it without asking a product question? If not, go back to Step 3.

### Step 6: Human gate

Set `progress.md` to `spec-awaiting-approval` and stop. Present, in this order:

1. The ACs, one line each
2. Questions that still block, with your recommendation
3. Defaults you picked that the user may want to correct
4. The path to `spec.md`

Do not write `plan.md`, do not start implementation, and do not treat silence or "looks good so far" as approval.

### Step 7: Record the approval

Only when the user approves in their own words:

1. Replace the `**Status**: draft` line in `spec.md` with `**Approved**: YYYY-MM-DD - user: "their exact words"`. Never write an approval the user did not give.
2. Append a decision entry for the approval to `decisions.md`.
3. Set `progress.md` to `spec-approved`.
4. Run `scripts/check_spec.py --require-approved` and confirm it exits `0`.

If the user asks for changes instead, apply them, log each one in `decisions.md`, and return to Step 5.

### Step 8: Commit the refinement

Commit only the files under `docs/refinement/<task>/` (and `docs/refinement/jira.md` if it changed), naming each path, so unrelated staged changes stay out. Follow the repository's commit convention; without one, use `docs(refinement): <task> spec approved`. Commit on the current branch, locally. Never push: pushing needs the user's go-ahead for that action. Tell the user the commit hash and branch, because other worktrees see the files once they are on that branch or it is merged.

### Step 9: Publish the spec to Jira

Read `references/jira-refinement.md`, section "Stage 1: after the spec", and follow it. In short: read the story from the `Jira story` line, find or propose the backend subtask with the refinement text, and propose moving the story from the technical refinement status to ready for development. Show every change at once and make them only on the user's yes in this session. Without a Jira connector, hand over the text ready to paste and the steps. Set `progress.md` to `ready-for-development` once the story moved, and commit the updated `progress.md` the same way as Step 8.

### Step 10: Ask whether to plan

Ask the user whether to make the plan now. On yes, hand over to `andy-plan-builder`. On no, set the next step in `progress.md` to `run andy-plan-builder` and stop. Do not write `plan.md` here.

## Common Use Cases

| Situation | What to do |
| --- | --- |
| One-line request with no ticket | Research the code first, then ask the gray areas before writing anything |
| Ticket plus Slack thread that disagree | The newest message from the person who owns the decision wins; log it as a decision and quote it |
| User says "just write the spec, no questions" | Write it with your recommended defaults, list every default under Open questions, and still stop at the gate |
| Task too big for one spec | Say what makes it big and propose a split by outcome; each part gets its own task folder |
| Session compacted mid-research | Step 0: reread progress.md, decisions.md and spec.md, then continue |
| Story is not in the technical refinement status | Write the subtask refinement on the user's yes, but do not move the story; say which status it is in |
| No Jira connector in this session | Commit as usual, then give the refinement ready to paste and the move as a manual step |

## Best Practices

- **The spec is the contract.** A builder in another window, with another agent, reads only these files.
- **One term per concept.** If the request says "order" and the code says "purchase", pick one, say which in the spec, and use it everywhere.
- **decisions.md is append-only.** To change a decision, add a new entry that supersedes the old one; never edit or delete an entry.
- **Ask, do not assume.** An assumption that turns out wrong costs a rewrite; a question costs one message.
- **Stop at the gate.** Planning before approval is the most common way this flow fails.
- **Jira is read by the whole team.** Show every change before making it, and never write to Jira on an approval the user did not give in this session.

## Examples

### Example 1: Plain request

User says: "faz o research pra gente permitir exportar pedidos em CSV no painel"

Actions:
1. Create `docs/refinement/export-orders-csv/` with `decisions.md` and `progress.md`.
2. Read the orders list endpoint, its filters and the permission checks.
3. Ask: "1. Export respects the current filters? Recommended: yes, users expect what they see. 2. Row limit? Recommended: 50,000, the current page query times out above that."
4. Log both answers as D-001 and D-002, write spec.md, run `check_spec.py` until it exits 0.

Result: spec.md with `AC-1: When a user with orders:read exports with filter status=paid, then the CSV contains only paid orders`, `AC-2: When the result has more than 50,000 rows, then the export is refused with the message "Narrow the filters to 50,000 orders or fewer"`, and so on. Progress is `spec-awaiting-approval` and the agent stops.

### Example 2: Approval

User says: "aprovado, pode seguir"

Actions: write `**Approved**: 2026-12-26 - user: "aprovado, pode seguir"` in spec.md, append the decision, run `check_spec.py --require-approved`, commit `docs/refinement/pay-1234-refund-retry/`, then read story PAY-1234 (status "Refinamento técnico", no backend subtask) and ask: "Can I create the subtask [BE] Retry failed refunds under PAY-1234 with this refinement, and move PAY-1234 to Pronto para desenvolvimento?"

Result: on "pode", both changes are made and read back, progress is `ready-for-development`, and the agent asks whether to make the plan now. It does not write plan.md.

### Example 3: Resume after compaction

User says: "continua a spec do retry de reembolso"

Actions: read `docs/refinement/pay-1234-refund-retry/progress.md` (phase `research`, next step "ask about max retries"), read decisions.md, ask the pending question.

Result: work continues from the recorded step; nothing is researched twice.

## Troubleshooting

**check_spec.py: AC numbering is not sequential** — ACs must run AC-1, AC-2, AC-3 with no gaps or duplicates. Renumber, and update any reference to the old numbers in decisions.md with a new entry.

**check_spec.py: vague acceptance criterion** — the AC uses a word like "properly" or "gracefully" or has no concrete value. Rewrite it as one observable outcome with the value that settles it.

**check_spec.py: spec.md not found (exit 2)** — the path points to the wrong folder. Pass the task folder, `docs/refinement/<task>`, not the spec file's parent repository.

**A Jira write fails** (permission, required field, transition not offered) — report the item and Jira's message, keep what already succeeded, and give the text ready to paste for the rest. If the transition name differs, list the transitions Jira offers, ask which one, and save it in `docs/refinement/jira.md`.

**The user wants to skip the gate** — explain in one line that the plan depends on the approved spec, offer a compressed review of the ACs only, and still wait for their words.

**A source cannot be reached** (MCP down, link without access) — say which source and what it would have answered, put the question under Open questions, and continue.

## Resources

- `assets/spec-template.md` — the spec layout. Copy it in Step 4.
- `assets/decisions-template.md` and `assets/progress-template.md` — starting files for Step 1.
- `references/decisions-and-progress.md` — entry format for decisions.md and the phase values for progress.md. Read it before the first decision entry.
- `references/jira-refinement.md` — the two Jira stages, the refinement template and the format of `docs/refinement/jira.md`. Read the Stage 1 section before Step 9.
- `scripts/check_spec.py` — deterministic checks for sections, AC numbering, vague wording and the approval line. Run it; its messages say what to fix.
