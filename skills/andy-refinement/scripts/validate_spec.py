#!/usr/bin/env python3
"""Deterministic checks for an andy-refinement spec.md.

Usage:
    python3 validate_spec.py docs/refinement/<task> [--require-approved] [--json]

Exit codes:
    0  spec passes every check
    1  one or more problems were found
    2  spec.md is missing or unreadable
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "Problem",
    "Why",
    "Scope",
    "Business rules",
    "Allowed and not allowed",
    "Acceptance criteria",
    "Open questions",
    "Sources",
]

# Words that make an acceptance criterion impossible to settle in one run.
VAGUE_TERMS = [
    "properly",
    "correctly",
    "gracefully",
    "appropriately",
    "as expected",
    "user-friendly",
    "user friendly",
    "fast",
    "quickly",
    "robust",
    "seamless",
    "intuitive",
    "etc",
    "tbd",
    "todo",
    "corretamente",
    "adequadamente",
    "de forma adequada",
    "rapidamente",
    "intuitivo",
    "a definir",
]

AC_LINE = re.compile(r"^\s*[-*]\s*\**\s*AC-(\d+)\s*\**\s*:\s*\**\s*(.*)$")
APPROVED_LINE = re.compile(r"^\*\*Approved\*\*:\s*\d{4}-\d{2}-\d{2}\s*-\s*user:\s*\".+\"\s*$")
STATUS_DRAFT = re.compile(r"^\*\*Status\*\*:\s*draft\s*$", re.IGNORECASE)
PLACEHOLDERS = ["TASK TITLE", "CONDITION, then OBSERVABLE OUTCOME", "A rule that must always hold."]


def split_sections(text: str) -> dict[str, str]:
    """Return level-2 sections keyed by heading text."""
    sections: dict[str, list[str]] = {}
    current = None
    in_fence = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
        if not in_fence and line.startswith("## "):
            current = line[3:].strip()
            sections[current] = []
            continue
        if current is not None:
            sections[current].append(line)
    return {name: "\n".join(body) for name, body in sections.items()}


def parse_acs(body: str) -> list[tuple[int, str]]:
    acs = []
    for line in body.splitlines():
        match = AC_LINE.match(line)
        if match:
            acs.append((int(match.group(1)), match.group(2).strip()))
    return acs


def find_vague(text: str) -> list[str]:
    lowered = text.lower()
    found = []
    for term in VAGUE_TERMS:
        if re.search(r"(?<![a-z])" + re.escape(term) + r"(?![a-z])", lowered):
            found.append(term)
    return found


def check(task_dir: Path, require_approved: bool) -> tuple[int, list[str], list[str]]:
    spec_path = task_dir / "spec.md"
    if task_dir.name == "spec.md":
        spec_path = task_dir
    if not spec_path.is_file():
        return 2, [f"spec.md not found at {spec_path}. Pass the task folder, e.g. docs/refinement/my-task"], []

    try:
        text = spec_path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return 2, [f"cannot read {spec_path}: {exc}"], []

    errors: list[str] = []
    warnings: list[str] = []
    lines = text.splitlines()

    if not lines or not lines[0].startswith("# "):
        errors.append("spec.md must start with a level-1 title: '# Spec: <task title>'")

    for placeholder in PLACEHOLDERS:
        if placeholder in text:
            errors.append(f"template placeholder still present: '{placeholder}'")

    sections = split_sections(text)
    for name in REQUIRED_SECTIONS:
        if name not in sections:
            errors.append(f"missing section '## {name}'")
        elif not sections[name].strip():
            errors.append(f"section '## {name}' is empty")

    acs = parse_acs(sections.get("Acceptance criteria", ""))
    if "Acceptance criteria" in sections and not acs:
        errors.append("no acceptance criteria found; write them as '- **AC-1**: When ..., then ...'")
    numbers = [number for number, _ in acs]
    if acs and numbers != list(range(1, len(acs) + 1)):
        errors.append(f"AC numbering is not sequential from AC-1: found {', '.join('AC-%d' % n for n in numbers)}")
    for number, body in acs:
        if len(body) < 15:
            errors.append(f"AC-{number} is too short to be verifiable: '{body}'")
        vague = find_vague(body)
        if vague:
            errors.append(f"AC-{number} uses vague wording ({', '.join(vague)}); state one observable outcome with a concrete value")

    open_questions = sections.get("Open questions", "").strip()
    items = [line for line in open_questions.splitlines() if line.strip().startswith(("-", "*"))]
    real_items = [line for line in items if line.strip("-* ").lower() not in ("none", "nenhuma", "nenhum", "")]
    if real_items:
        warnings.append(f"{len(real_items)} open question(s) remain; make sure none blocks implementation before approval")

    if not any(re.match(r"^\*\*Docs read\*\*:\s*\S", line.strip()) for line in lines):
        errors.append("spec.md has no '**Docs read**:' line; list the architecture docs read, or 'none'")

    approved = [line for line in lines if APPROVED_LINE.match(line.strip())]
    draft = [line for line in lines if STATUS_DRAFT.match(line.strip())]
    if approved and draft:
        errors.append("spec has both an approval line and '**Status**: draft'; remove the draft line")
    if len(approved) > 1:
        errors.append("spec has more than one approval line; keep only the latest")
    if require_approved and not approved:
        errors.append("spec is not approved; expected a line like '**Approved**: 2026-12-26 - user: \"their words\"'")
    if not approved and not draft:
        warnings.append("no '**Status**: draft' or approval line found under the title")

    return (1 if errors else 0), errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check an andy-refinement spec.md")
    parser.add_argument("task_dir", help="Task folder, e.g. docs/refinement/my-task (or the spec.md path)")
    parser.add_argument("--require-approved", action="store_true", help="Fail unless the approval line is present")
    parser.add_argument("--json", action="store_true", help="Print the result as JSON")
    args = parser.parse_args(argv)

    code, errors, warnings = check(Path(args.task_dir), args.require_approved)

    if args.json:
        print(json.dumps({"exit_code": code, "errors": errors, "warnings": warnings}, indent=2))
        return code

    for message in errors:
        print(f"ERROR: {message}")
    for message in warnings:
        print(f"WARN:  {message}")
    if code == 0:
        print("OK: spec.md passes all checks")
    return code


if __name__ == "__main__":
    sys.exit(main())
