#!/usr/bin/env python3
"""Deterministic checks for an andy-refinement plan.md.

Usage:
    python3 validate_plan.py docs/refinement/<task> [--spec-only | --require-approved] [--json]

Exit codes:
    0  every check passes
    1  one or more problems were found
    2  spec.md or plan.md is missing or unreadable
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_PLAN_SECTIONS = [
    "Approach",
    "Use cases and components",
    "Layers affected",
    "Branch",
    "Data changes",
    "Slices",
    "AC coverage",
    "Tests outline",
    "PR outline",
    "Implementation handoff",
]
REQUIRED_SLICE_FIELDS = ["Covers", "Outcome", "Changes", "Tests", "Done when", "Depends on"]

# Titles that name a layer instead of an outcome suggest a horizontal slice.
HORIZONTAL_HINTS = [
    "migration",
    "migrations",
    "database",
    "schema",
    "models",
    "entities",
    "repository layer",
    "service layer",
    "api layer",
    "endpoints",
    "backend",
    "frontend",
    "ui layer",
    "infrastructure",
    "setup",
    "scaffold",
    "boilerplate",
    "refactor",
    "banco de dados",
    "camada",
    "modelos",
    "infraestrutura",
]

AC_LINE = re.compile(r"^\s*[-*]\s*\**\s*AC-(\d+)\s*\**\s*:")
AC_ID = re.compile(r"AC-(\d+)")
APPROVED_LINE = re.compile(r"^\*\*Approved\*\*:\s*\d{4}-\d{2}-\d{2}\s*-\s*user:\s*\".+\"\s*$")
SLICE_HEADING = re.compile(r"^###\s+Slice\s+(\d+)\s*:\s*(.*)$", re.IGNORECASE)
FIELD_LINE = re.compile(r"^\s*[-*]\s*\*\*(.+?)\*\*\s*:\s*(.*)$")
PLACEHOLDERS = [
    "TASK TITLE",
    "OUTCOME SOMEONE CAN WATCH",
    "Proposed branch name, with the story key.",
    "Layer: use case, class or handler to add or change.",
    "Title and sections of the pull request description.",
]
DOCS_READ = re.compile(r"^\*\*Docs read\*\*:\s*(.+)$")


STORY_KEY = re.compile(r"^[A-Z][A-Z0-9]+-\d+$")


def read(path: Path) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def split_sections(text: str, prefix: str = "## ") -> dict[str, str]:
    sections: dict[str, list[str]] = {}
    current = None
    in_fence = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
        if not in_fence and line.startswith(prefix) and not line.startswith(prefix + "#"):
            current = line[len(prefix):].strip()
            sections[current] = []
            continue
        if current is not None:
            sections[current].append(line)
    return {name: "\n".join(body) for name, body in sections.items()}


def spec_acs(spec_text: str) -> list[int]:
    body = split_sections(spec_text).get("Acceptance criteria", "")
    return [int(m.group(1)) for line in body.splitlines() if (m := AC_LINE.match(line))]


def parse_slices(slices_body: str) -> list[dict]:
    slices: list[dict] = []
    current: dict | None = None
    for line in slices_body.splitlines():
        heading = SLICE_HEADING.match(line)
        if heading:
            current = {"number": int(heading.group(1)), "title": heading.group(2).strip(), "fields": {}}
            slices.append(current)
            continue
        if current is None:
            continue
        field = FIELD_LINE.match(line)
        if field:
            current["fields"][field.group(1).strip()] = field.group(2).strip()
    return slices


def check_spec(task_dir: Path, errors: list[str]) -> tuple[int, list[int]]:
    spec_path = task_dir / "spec.md"
    spec_text = read(spec_path)
    if spec_text is None:
        errors.append(f"spec.md not found or unreadable at {spec_path}")
        return 2, []
    if not any(APPROVED_LINE.match(line.strip()) for line in spec_text.splitlines()):
        errors.append("spec is not approved: no '**Approved**: YYYY-MM-DD - user: \"...\"' line. Approve the spec first")
    acs = spec_acs(spec_text)
    if not acs:
        errors.append("spec.md has no acceptance criteria under '## Acceptance criteria'")
    elif acs != list(range(1, len(acs) + 1)):
        errors.append("spec.md AC numbering is not sequential from AC-1")
    return 0, acs


def check_plan(task_dir: Path, acs: list[int], errors: list[str], warnings: list[str], require_approved: bool = False) -> int:
    plan_path = task_dir / "plan.md"
    plan_text = read(plan_path)
    if plan_text is None:
        errors.append(f"plan.md not found or unreadable at {plan_path}")
        return 2

    for placeholder in PLACEHOLDERS:
        if placeholder in plan_text:
            errors.append(f"template placeholder still present: '{placeholder}'")

    plan_lines = [line.strip() for line in plan_text.splitlines()]
    plan_approved = [line for line in plan_lines if APPROVED_LINE.match(line)]
    plan_draft = [line for line in plan_lines if re.match(r"^\*\*Status\*\*:\s*draft\s*$", line, re.IGNORECASE)]
    if plan_approved and plan_draft:
        errors.append("plan.md has both an approval line and '**Status**: draft'; remove the draft line")
    if require_approved and not plan_approved:
        errors.append("plan is not approved: no '**Approved**: YYYY-MM-DD - user: \"...\"' line in plan.md. Present the plan and wait for the user's words")

    if not any(DOCS_READ.match(line) for line in plan_lines):
        errors.append("plan.md has no '**Docs read**:' line; list the architecture docs read, or 'none'")

    sections = split_sections(plan_text)
    for name in REQUIRED_PLAN_SECTIONS:
        if name not in sections:
            errors.append(f"plan.md is missing section '## {name}'")

    key = task_dir.resolve().name
    if STORY_KEY.match(key) and "Branch" in sections and key not in sections["Branch"]:
        errors.append(f"the '## Branch' section does not contain the story key {key}; the implementation skill finds the Jira card by it")

    slices = parse_slices(sections.get("Slices", ""))
    if not slices:
        errors.append("no slices found; write them as '### Slice 1: <outcome>'")
        return 0

    numbers = [s["number"] for s in slices]
    if numbers != list(range(1, len(slices) + 1)):
        errors.append(f"slice numbering is not sequential from 1: found {numbers}")

    known = set(acs)
    covered: set[int] = set()
    for s in slices:
        label = f"Slice {s['number']}"
        if not s["title"]:
            errors.append(f"{label} has no title; name the outcome someone can watch")
        for field in REQUIRED_SLICE_FIELDS:
            if not s["fields"].get(field):
                errors.append(f"{label} is missing '- **{field}**:'")
        ids = {int(n) for n in AC_ID.findall(s["fields"].get("Covers", ""))}
        if s["fields"].get("Covers") and not ids:
            errors.append(f"{label} 'Covers' lists no AC ids")
        for unknown in sorted(ids - known):
            errors.append(f"{label} covers unknown AC-{unknown}; it is not in spec.md")
        covered |= ids & known
        title = s["title"].lower()
        hits = [hint for hint in HORIZONTAL_HINTS if re.search(r"(?<![a-z])" + re.escape(hint) + r"(?![a-z])", title)]
        if hits:
            warnings.append(f"{label} title names a layer ({', '.join(hits)}); check it is an outcome, not a horizontal slice")

    excluded = {int(n) for n in AC_ID.findall(sections.get("Not in this plan", ""))}
    for missing in sorted(known - covered - excluded):
        errors.append(f"AC-{missing} is not covered by any slice and is not listed under '## Not in this plan'")
    for both in sorted(covered & excluded):
        warnings.append(f"AC-{both} is covered by a slice and also listed under '## Not in this plan'")

    coverage = sections.get("AC coverage", "")
    for ac in sorted(covered):
        if not re.search(rf"\|\s*AC-{ac}\s*\|", coverage):
            warnings.append(f"AC-{ac} has no row in the '## AC coverage' table")
    return 0


def run(task_dir: Path, spec_only: bool, require_approved: bool = False) -> tuple[int, list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    code, acs = check_spec(task_dir, errors)
    if code == 2:
        return 2, errors, warnings
    if not spec_only:
        if check_plan(task_dir, acs, errors, warnings, require_approved) == 2:
            return 2, errors, warnings
    return (1 if errors else 0), errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check an andy-refinement plan.md against its spec.md")
    parser.add_argument("task_dir", help="Task folder, e.g. docs/refinement/my-task")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--spec-only", action="store_true", help="Only check that spec.md is approved and has ACs")
    group.add_argument("--require-approved", action="store_true", help="Also fail unless plan.md carries the approval line")
    parser.add_argument("--json", action="store_true", help="Print the result as JSON")
    args = parser.parse_args(argv)

    code, errors, warnings = run(Path(args.task_dir), args.spec_only, args.require_approved)

    if args.json:
        print(json.dumps({"exit_code": code, "errors": errors, "warnings": warnings}, indent=2))
        return code

    for message in errors:
        print(f"ERROR: {message}")
    for message in warnings:
        print(f"WARN:  {message}")
    if code == 0:
        print("OK: spec is approved" if args.spec_only else "OK: plan.md passes all checks")
    return code


if __name__ == "__main__":
    sys.exit(main())
