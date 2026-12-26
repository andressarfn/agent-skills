---
name: andy-refinement
description: Runs the work team's refinement flow for a backend task, routed by each task's state.md in docs/refinement. Spec researches the task, sizes it, writes spec.md with rules and observable numbered acceptance criteria, stops for approval and writes the refinement to the backend Jira subtask as what, criteria, out of scope and decisions. Plan writes plan.md in vertical slices, stops for approval, links it on the subtask and offers the sprint backlog. Verify runs after implementation, with a fresh subagent checking the diff against the spec. Cleanup moves what lasts to tests, the PR, ADRs and docs and deletes the draft. Drafts are committed only on the task branch, and every Jira change waits for the user's yes. Use when the user says "faz o research", "refina essa tarefa", "gera a spec", "gera o plan", "roda o verify", "passa a limpo" or "refinamento técnico". Do NOT use for personal projects (use tlc-spec-lean), to implement, to create Jira stories, or when refinement must come from a PRD or JSDR pipeline.
license: CC-BY-4.0
metadata:
  author: Andressa Ribeiro - github.com/andressarfn
  version: 3.2.0
---

# Andy Refinement

Refine before anyone builds. Plan the path. Have someone who did not build it check. Keep only what lasts. Structure based on tlc-spec-lean (Tech Leads Club), adapted to the work team's Jira flow.

## Purpose

Turn a backend work task into an approved spec (the refinement the team reads in Jira), an approved plan (the implementation path, kept next to the code) and, after the team's implementation skill builds it, an independent verification, then a cleanup that keeps only what lasts on the default branch, with a human gate between every phase and a `state.md` per task that tells the model where it stands.

## Overview

```
┌──────┐   ┌──────┐   ┌──────────────────────────┐   ┌────────┐   ┌──────────┐
│ SPEC │ → │ PLAN │ → │ IMPLEMENT (team's skill) │ → │ VERIFY │ → │ CLEAN UP │
└──────┘   └──────┘   └──────────────────────────┘   └────────┘   └──────────┘
 gate,       gate,                                    fresh        tests, PR,
 commit,     commit,                                  sub-agent,   ADR, docs;
 Jira:       Jira:                                    PASS or      draft deleted
 subtask +   plan link +                              FAIL per AC  before merge
 ready for   sprint
 development backlog
```

Most rework starts before the code: a product decision nobody asked, an acceptance criterion no run can settle, a plan cut by layer, a completion claim nobody checked, an old spec left behind as wrong context. So the budget goes into one spec the user approves (the refinement the team reads in Jira), one plan the user approves (the implementation path, kept next to the code), and one reader who did not write the code.

## Rules

These hold even if no reference file is read.

1. **Route by the task's `state.md`.** It is the first file read in every session: phase, next step, Jira keys, plan commit and the task's decisions. Then read the task's other files and `docs/refinement/decisions.md` before acting, and continue from the phase they show ([memory.md](references/memory.md)). Never start a second folder for a task, and never redo an approved phase.
2. **Every gray area is asked before the spec is presented**, with your recommendation. An assumption saves no question. Answers are not the approval: the spec that holds them is presented again. Each approval is written as `**Approved**: YYYY-MM-DD - user: "their words"` in `spec.md` and `plan.md` - never one the user did not give.
3. **Criteria are observable, and say what, never how.** Each `AC-N` is one outcome with a concrete value that one run settles. "Works properly" is not a criterion, and neither is one that names a file, a layer or a class: the how belongs to the plan.
4. **Tasks and slices are vertical.** Size the work first: a small fix with no new rule skips the spec; work that does not fit one reviewable pull request or one session, or mixes two behaviors, becomes more than one task, each a backend subtask that works alone with its own ACs. You propose the cut; the user approves the cut, not the steps. Each slice is an outcome someone can watch, end to end; never one layer first ([vertical-slices.md](references/vertical-slices.md)).
5. **Every Jira change waits for the user's yes in this session**, after the full list is shown. An approval of the spec or the plan is not a yes to Jira. The spec is the refinement that goes to Jira, in four blocks (what and why, acceptance criteria, out of scope, decisions) inside the team's story template when one is configured, and never steps or files; the plan stays in the repository and the backend subtask gets a pointer to it. The story never moves past the sprint backlog: later statuses belong to the team's implementation and pull request skills ([jira.md](references/jira.md)).
6. **The task folder is a draft, committed only on the task branch.** An approval authorizes local commits of `docs/refinement/` on the branch named with the story key, never on the default branch; creating that branch, `git push` and anything outside `docs/refinement/` need an explicit go-ahead. Before the merge, the cleanup moves what lasts to its durable home and deletes the folder ([cleanup.md](references/cleanup.md)).
7. **The verifier is a fresh sub-agent, never the author.** It gets the spec, the plan, the commit range and a fixed prompt, and a PASS names the test or probe that showed it ([verify.md](references/verify.md)).
8. **Read the team's architecture docs completely** before writing the spec and the plan, when `decisions.md` names them, and list them on the `**Docs read**:` line of both. The plan is a draft for the implementation skill's own plan: use cases, layers, branch, data changes, tests and PR outline.
9. **The files hold the run; the chat does not survive a compaction.** Each answer and decision of the task goes into its `state.md` `## Decisions` in the turn it arrives; a decision later tasks must follow goes into `decisions.md` as `AD-NNN` when it is made; the status lines of `state.md` change at every phase.

## Artifacts

```
docs/refinement/
├── decisions.md                # for the whole repository: decisions later tasks must follow (AD-NNN), Jira conventions, team sources
└── <story-key>/                # the Jira story key, e.g. PAY-1234
    ├── spec.md                 # problem, why, rules, allowed and not allowed, AC-1..N, answers; approval line
    ├── state.md                # read first: phase, next step, Jira keys, plan commit, the task's decisions (D-N)
    ├── plan.md                 # draft for the implementation skill's plan: vertical slices, layers, branch, tests, PR; approval line
    └── verify.md               # the verifier's PASS or FAIL per AC with evidence, per round
```

What is committed, and where:

| When | Where | What |
| --- | --- | --- |
| During the work | the task branch | `state.md`, `spec.md`, `plan.md`, `verify.md`, one commit per gate; any worktree on that branch and any later session read them |
| Before the merge | the task branch | the cleanup: criteria are tests, delivery decisions go to the PR description, lasting decisions to an ADR or `decisions.md`, know-how to `docs/agents/`, and the task folder is deleted; `AGENTS.md` only for a rare repository-wide rule |
| On the default branch | after the merge | code, tests, `docs/refinement/decisions.md`, ADRs when the repository already keeps them, and any `docs/agents/` change; never the draft |
| Never committed | Jira | the refinement lives on the backend subtask; it is persisted there |

## Phases

| Phase | What it produces | Reference |
| --- | --- | --- |
| Spec | research, gray areas asked, spec.md checked; then the gate, a commit, the backend subtask and the move to ready for development | [spec.md](references/spec.md) |
| Plan | vertical slices in plan.md, checked; then the gate, a commit, the plan pointer on the subtask and the offer to move to the sprint backlog | [plan.md](references/plan.md) |
| Verify | after implementation: a fresh sub-agent's verdict per AC in verify.md, one fix round, then the report | [verify.md](references/verify.md) |
| Clean up | before the merge: what lasts moves to tests, the PR, ADRs, `decisions.md` and `docs/agents/`; the task folder is deleted | [cleanup.md](references/cleanup.md) |

Where `state.md` puts you - the first row that holds:

| `state.md` says | Next |
| --- | --- |
| missing, `research`, `spec-awaiting-approval` | the spec phase |
| `spec-approved` | the spec phase from its commit step: commit, Jira Stage 1, ask whether to plan |
| `ready-for-development` | ask whether to make the plan; on yes, the plan phase |
| `plan-ready` | the plan phase from its gate |
| `plan-approved`, `in-sprint-backlog` | offer the sprint move if not done; otherwise wait for the implementation |
| `implementing`, or the user says the slices are done | the verify phase |
| `verifying` | the open verify round |
| `skipped` | nothing here; the fix goes straight to the team's implementation skill |
| `verified`, `cleaning-up` | the cleanup phase |
| `ready-to-merge` | nothing is left here; the merge is the user's or the team's |

Decisions, answers and resuming: [memory.md](references/memory.md).

## Instructions

1. **Orient.** Find the task folder (the Jira story key, or a kebab-case slug when there is no story) and read `docs/refinement/<task>/state.md`. No file means a new task.
2. **Route.** Pick the first row of the routing table above that holds, and read that phase's reference to the end before acting.
3. **Run the phase** until its stop: an approval, a yes to the Jira changes, or the question about the next phase. Update `state.md` at every change.
4. **Report** as the Output section says, and stop.

## Quick Start

```bash
python3 "<skill-dir>/scripts/validate_spec.py"   docs/refinement/<task> [--require-approved]
python3 "<skill-dir>/scripts/validate_plan.py"   docs/refinement/<task> [--spec-only | --require-approved]
python3 "<skill-dir>/scripts/validate_verify.py" docs/refinement/<task>
```

Exit codes: `0` pass, `1` problems found, `2` a file is missing. The table below says when to run each.

## Scripts

Resolve `<skill-dir>` as the directory containing this `SKILL.md` and run `python3 <skill-dir>/scripts/<name>.py`. A non-zero exit means stop and fix. Run a script rather than read it: its messages say what to change. On Windows, where `python3` may be the Microsoft Store alias, run `python` or `py -3`.

| When | Command |
| --- | --- |
| Before presenting the spec, and after each change to it | `validate_spec.py docs/refinement/<task>` |
| After recording the spec approval | `validate_spec.py docs/refinement/<task> --require-approved` |
| Before planning | `validate_plan.py docs/refinement/<task> --spec-only` |
| Before presenting the plan, and after recording its approval | `validate_plan.py docs/refinement/<task> [--require-approved]` |
| After writing each verify round | `validate_verify.py docs/refinement/<task>` |

## Requires

| Needs | For | Without it |
| --- | --- | --- |
| Python 3.8+ (standard library only) | the scripts | read the templates in `assets/` against your files by hand, and say the checks did not run |
| git | the task branch, commits, the verify diff, the cleanup | keep the files, and say nothing was committed |
| a Jira or Atlassian connector | the subtask, the moves and the assignments | hand over the text ready to paste and the moves as manual steps |
| sub-agents | the verifier | ask the user to run the verifier prompt in a new session, and mark the round `self-verified` |

## Output

Produce the artifact; do not narrate the phase. When you stop, lead with the verdict: at a gate, the ACs or slices one line each, the questions that block with your recommendation, then the defaults the user may correct; at a Jira stop, the exact list of changes; after verify, the verdict per AC and the head commit checked; at the cleanup, what moves where and what is deleted. Section headings stay in English; prose follows the user; identifiers are never translated.

## When to Use

- "Refina essa tarefa" / "faz o research e gera a spec dessa história"
- "Gera o plan" for a task whose spec is approved
- "Já implementei, roda o verify" after the team's implementation skill
- "Passa a limpo" before the pull request is merged
- Resuming any of these after a compaction or in another worktree

Not for personal projects (use `tlc-spec-lean`), implementing the slices (the team's implementation skill does it from `plan.md`), creating Jira stories, or refinement that must come from a PRD or JSDR pipeline.

## Common Use Cases

| Situation | What to do |
| --- | --- |
| Story in Refinamento técnico, no subtasks | Spec phase; after the gate, propose the backend subtask with the refinement and the move to Pronto para desenvolvimento |
| Bug with an obvious fix and no new rule | Say the spec can be skipped; on yes, a failing test and the fix go to the team's implementation skill |
| Work too big for one reviewable pull request | Propose the task cut in `## Tasks`; after the gate, one backend subtask per task |
| Refinement on the default branch | Ask to create the task branch with the story key before the first commit |
| Plan asked on a draft spec | Stop; present the spec for approval first |
| User wants the plan in Jira | The subtask already gets a pointer to `docs/refinement/<task>/plan.md` after the plan gate; the plan itself stays next to the code |
| Verify finds a FAIL | Show it with evidence, fix on the user's yes with a test, run round 2 with a new sub-agent |
| No Jira connector | Commit as usual; hand over the Jira text ready to paste and the moves as manual steps |
| New session or another worktree | Read the task's `state.md` first and continue from its phase |
| Pull request about to be merged | Cleanup phase: tests, PR description, ADR or `decisions.md`, `docs/agents/`, then delete the task folder; `AGENTS.md` stays as it is unless a rare repository-wide rule came up |

## Best Practices

- **The spec is the refinement; the plan is the path.** Jira gets the spec and a pointer to the plan; the plan stays next to the code.
- **What and why are the user's; the how is the model's.** The Jira text holds what, the criteria, out of scope and decisions; steps and files live in the plan.
- **Commit what lasts, not the draft.** The task folder stays on the task branch and is deleted before the merge.
- **One term per concept.** Pick one name for each thing in the spec and use it in the plan and in Jira.
- **Keep `state.md` true.** A stale phase sends the next session to the wrong step; update it before you stop.
- **Evidence or it did not pass.** A PASS in `verify.md` names the test or probe that showed it.
- **Load one phase at a time.** Read only the reference the routing table points to, so the context stays small.

## Examples

### Example 1: New task

User says: "refina a PAY-1234, retry de reembolso"

Actions: no `state.md` exists, so the spec phase. Create `docs/refinement/PAY-1234/`, record Jira story PAY-1234, read the `AD-NNN` rows in `decisions.md`, research the refunds module, ask the gray areas, record the answers as `D-N` in the task's `state.md`, run `validate_spec.py` until it exits 0, and stop for approval.

Result: the user sees AC-1..AC-4 and two questions with recommendations. Nothing is committed or written to Jira yet.

### Example 2: Spec approved

User says: "aprovado, pode seguir"

Actions: write the approval line, create `feature/PAY-1234-retry-refunds` on the user's yes, commit the task folder there, read PAY-1234 (Refinamento técnico, no backend subtask) and ask: "Can I create [BE] Retry failed refunds under PAY-1234 with this refinement (what and why, AC-1..AC-4, out of scope, decisions) and move PAY-1234 to Pronto para desenvolvimento?" On "pode", make both changes, read them back, then ask whether to make the plan now.

Result: the story is ready for development with the refinement on its backend subtask, and the plan is offered.

### Example 3: Back after implementing

User says: "implementei as fatias, roda o verify"

Actions: `state.md` says `in-sprint-backlog` with a plan commit. Check there are commits after it and a clean tree, dispatch a fresh sub-agent with spec.md, plan.md, the base and head commits and the fixed prompt, write `verify.md` round 1, run `validate_verify.py`.

Result: AC-1, AC-2 and AC-4 PASS with test names; AC-3 FAIL because the retry limit is 5, not 3. The agent proposes the fix and waits for the user's yes. After round 2 passes, it offers the cleanup: AC tests confirmed, the PR description, one `AD-NNN` row, a note for the payments doc in `docs/agents/`, no `AGENTS.md` change, and the commit that deletes the task folder.

## Troubleshooting

**A validate script fails** — read the message: AC numbering, vague wording, an AC that names a file or layer, an AC in no task, a missing section, a missing approval line, an AC no slice covers. Fix it and rerun; never edit the script to pass.

**validate_verify.py: AC-N has no row** — the verifier skipped a criterion. Ask a fresh sub-agent for that AC; never fill the row yourself.

**No commits after the plan commit** — the implementation is not there yet, or `Plan commit` is wrong. Ask for the base branch or commit.

**A Jira write fails or the transition is not offered** — report the item and Jira's message, keep what succeeded, list the transitions Jira offers, ask which one, and save it in `decisions.md` `## Jira conventions`.

## Resources

- `references/spec.md`, `references/plan.md`, `references/verify.md`, `references/cleanup.md` — each phase step by step. Read the one the routing table points to, to the end, before acting.
- `references/memory.md` — the task's `state.md` (status lines, phases, decisions), `decisions.md`, and resuming.
- `references/jira.md` — the two Jira stages and the refinement template. Read it before any Jira call.
- `references/vertical-slices.md` — vertical versus horizontal slices. Read it when a slice feels like a layer.
- `assets/spec-template.md`, `assets/plan-template.md`, `assets/verify-template.md`, `assets/state-template.md`, `assets/decisions-template.md` — starting files for each artifact.
- `scripts/validate_spec.py`, `scripts/validate_plan.py`, `scripts/validate_verify.py` — the deterministic gates in the Scripts table.
