#!/usr/bin/env python3
"""Deterministic checks for an andy-refinement verify.md.

Usage:
    python3 validate_verify.py docs/refinement/<task> [--json]

Checks the latest round in verify.md against the acceptance criteria in spec.md.

Exit codes:
    0  the latest round is complete and consistent (its verdict may still be FAIL)
    1  one or more problems were found
    2  spec.md or verify.md is missing or unreadable
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

AC_LINE = re.compile(r"^\s*[-*]\s*\**\s*AC-(\d+)\s*\**\s*:")
ROUND_HEADING = re.compile(r"^##\s+Round\s+(\d+)\s*$", re.IGNORECASE)
TABLE_ROW = re.compile(r"^\|\s*AC-(\d+)\s*\|\s*([A-Za-z]+)\s*\|\s*(.*?)\s*\|\s*$")
FIELD = re.compile(r"^\*\*(Mode|Base|Head|Verdict)\*\*:\s*(.*)$")
SHA = re.compile(r"^[0-9a-f]{7,40}$")
VERDICTS = {"PASS", "FAIL"}
MODES = {"subagent", "self-verified"}
PLACEHOLDERS = ["TASK TITLE", "BASE_SHA", "HEAD_SHA", "Test name and file, or the probe and what it printed"]
MAX_ROUNDS = 2


def read(path: Path) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def spec_acs(spec_text: str) -> list[int]:
    acs: list[int] = []
    in_section = False
    for line in spec_text.splitlines():
        if line.startswith("## "):
            in_section = line[3:].strip() == "Acceptance criteria"
            continue
        if in_section:
            match = AC_LINE.match(line)
            if match:
                acs.append(int(match.group(1)))
    return acs


def split_rounds(text: str) -> list[tuple[int, list[str]]]:
    rounds: list[tuple[int, list[str]]] = []
    for line in text.splitlines():
        heading = ROUND_HEADING.match(line)
        if heading:
            rounds.append((int(heading.group(1)), []))
        elif rounds:
            rounds[-1][1].append(line)
    return rounds


def run(task_dir: Path) -> tuple[int, list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    spec_text = read(task_dir / "spec.md")
    verify_text = read(task_dir / "verify.md")
    if spec_text is None:
        return 2, [f"spec.md not found or unreadable in {task_dir}"], warnings
    if verify_text is None:
        return 2, [f"verify.md not found or unreadable in {task_dir}"], warnings

    for placeholder in PLACEHOLDERS:
        if placeholder in verify_text:
            errors.append(f"template placeholder still present: '{placeholder}'")

    acs = spec_acs(spec_text)
    if not acs:
        errors.append("spec.md has no acceptance criteria under '## Acceptance criteria'")

    rounds = split_rounds(verify_text)
    if not rounds:
        errors.append("verify.md has no '## Round N' section")
        return 1, errors, warnings
    numbers = [n for n, _ in rounds]
    if numbers != list(range(1, len(rounds) + 1)):
        errors.append(f"rounds are not numbered 1, 2...: found {numbers}")
    if len(rounds) > MAX_ROUNDS:
        errors.append(f"verify.md has {len(rounds)} rounds; the limit is {MAX_ROUNDS}, hand what is left to the user")

    number, body = rounds[-1]
    label = f"Round {number}"
    fields: dict[str, str] = {}
    rows: dict[int, tuple[str, str]] = {}
    for line in body:
        field = FIELD.match(line.strip())
        if field:
            fields[field.group(1)] = field.group(2).strip()
        row = TABLE_ROW.match(line.strip())
        if row:
            ac = int(row.group(1))
            if ac in rows:
                errors.append(f"{label}: AC-{ac} has more than one row")
            rows[ac] = (row.group(2).upper(), row.group(3))

    for name in ("Mode", "Base", "Head", "Verdict"):
        if not fields.get(name):
            errors.append(f"{label}: missing '**{name}**:' line")
    if fields.get("Mode") and fields["Mode"] not in MODES:
        errors.append(f"{label}: Mode must be one of {sorted(MODES)}")
    for name in ("Base", "Head"):
        if fields.get(name) and not SHA.match(fields[name]):
            errors.append(f"{label}: {name} must be a commit hash, found '{fields[name]}'")
    if fields.get("Mode") == "self-verified":
        warnings.append(f"{label}: self-verified; the verifier was not a fresh subagent")

    for ac in acs:
        if ac not in rows:
            errors.append(f"{label}: AC-{ac} has no row in the table")
    for ac in sorted(set(rows) - set(acs)):
        errors.append(f"{label}: AC-{ac} is not in spec.md")

    failed = []
    for ac, (verdict, evidence) in sorted(rows.items()):
        if verdict not in VERDICTS:
            errors.append(f"{label}: AC-{ac} verdict '{verdict}' must be PASS or FAIL")
        if len(evidence) < 10:
            errors.append(f"{label}: AC-{ac} needs one line of evidence (test and file, or probe and output)")
        if verdict == "FAIL":
            failed.append(ac)

    overall = fields.get("Verdict", "").upper()
    if overall and overall not in VERDICTS:
        errors.append(f"{label}: Verdict must be PASS or FAIL")
    expected = "FAIL" if failed else "PASS"
    if overall in VERDICTS and rows and overall != expected:
        errors.append(f"{label}: Verdict is {overall} but the table gives {expected}")
    if failed:
        warnings.append(f"{label}: FAIL on {', '.join('AC-%d' % a for a in failed)}")

    return (1 if errors else 0), errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check an andy-refinement verify.md against its spec.md")
    parser.add_argument("task_dir", help="Task folder, e.g. docs/refinement/my-task")
    parser.add_argument("--json", action="store_true", help="Print the result as JSON")
    args = parser.parse_args(argv)

    code, errors, warnings = run(Path(args.task_dir))

    if args.json:
        print(json.dumps({"exit_code": code, "errors": errors, "warnings": warnings}, indent=2))
        return code

    for message in errors:
        print(f"ERROR: {message}")
    for message in warnings:
        print(f"WARN:  {message}")
    if code == 0:
        print("OK: verify.md is complete")
    return code


if __name__ == "__main__":
    sys.exit(main())
