#!/usr/bin/env python3
"""Check a repository's AGENTS.md, docs/agents/ files and repo skills.

Read-only: it never runs the project's commands.

Usage:
    python3 validate_agents_md.py [repo-root]

Exit codes: 0 pass (warnings may remain), 1 errors found, 2 no AGENTS.md.
"""

import argparse
import json
import re
import sys
from pathlib import Path

MAX_LINES = 150
TARGET_LINES = 100
SECTION_LINES = 20
TIER_RE = re.compile(r"^\*\*(ALWAYS|ASK FIRST|NEVER)\*\*\s*$", re.IGNORECASE)
ALTERNATIVE_RE = re.compile(r"\binstead\b|\bem vez\b|\bao inv[eé]s\b|[.;:]\s+\S", re.IGNORECASE)

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
TREE_RE = re.compile(r"[├└│]──|^\s*[│├└]")
PLACEHOLDER_RE = re.compile(r"<(?!https?://|/?(?:br|b|i|em|strong|code|kbd|sub|sup|details|summary)\b)[^<>\n]{1,80}>")
MARKER_RE = re.compile(r"\b(TODO|TBD|FIXME|XXX)\b|<!--")
CODE_SPAN_RE = re.compile(r"`([^`\n]+)`")
POINTER_RE = re.compile(r'`([^`\s]+\.md)`\s*,\s*section\s+"([^"]+)"', re.IGNORECASE)
FILE_EXT_RE = re.compile(r"\.[A-Za-z0-9]{1,6}$")
STEP_RE = re.compile(r"^\s*\d+\.\s+\S")
SKILL_DIRS = [".agents/skills", ".claude/skills", ".cursor/skills"]
STRICT_PREFIXES = ("docs/",) + tuple(d + "/" for d in SKILL_DIRS)
PROCEDURE_STEPS = 5

CONFIG_FILES = [
    "package.json", "pyproject.toml", "Makefile", "makefile", "GNUmakefile",
    "Taskfile.yml", "Taskfile.yaml", "justfile", "Justfile", "tox.ini",
    "noxfile.py", "setup.cfg", "Cargo.toml", "go.mod", "composer.json",
    "Gemfile", "Rakefile", "pom.xml", "build.gradle", "build.gradle.kts",
    ".gitlab-ci.yml", "azure-pipelines.yml", "bitbucket-pipelines.yml",
    "Jenkinsfile",
]
CI_GLOBS = [".github/workflows/*.yml", ".github/workflows/*.yaml", ".circleci/*.yml"]


class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.info = []

    def error(self, where, msg):
        self.errors.append(f"{where}: {msg}")

    def warn(self, where, msg):
        self.warnings.append(f"{where}: {msg}")


def read_lines(path):
    return path.read_text(encoding="utf-8", errors="replace").splitlines()


def outside_fences(lines):
    """Yield (line_number, line, in_fence) for every line."""
    in_fence = False
    for number, line in enumerate(lines, 1):
        if FENCE_RE.match(line):
            yield number, line, True
            in_fence = not in_fence
            continue
        yield number, line, in_fence


def headings(lines):
    result = []
    for number, line, in_fence in outside_fences(lines):
        if in_fence:
            continue
        match = HEADING_RE.match(line)
        if match:
            result.append((number, len(match.group(1)), match.group(2).strip()))
    return result


def section_lines(lines, title):
    """Return (start_line, body_lines) of the first section whose heading is title."""
    heads = headings(lines)
    for index, (number, level, text) in enumerate(heads):
        if text.lower() == title.lower():
            end = len(lines) + 1
            for next_number, next_level, _ in heads[index + 1:]:
                if next_level <= level:
                    end = next_number
                    break
            return number, lines[number:end - 1]
    return None, []


def check_common(rel, lines, report):
    """Placeholders, markers, trees and empty sections, for any agent doc."""
    for number, line, in_fence in outside_fences(lines):
        where = f"{rel}:{number}"
        if TREE_RE.search(line):
            report.error(where, "folder tree found. Delete it; agents read the folders themselves.")
            continue
        if in_fence or FENCE_RE.match(line):
            continue
        if MARKER_RE.search(line):
            report.error(where, "TODO, TBD, FIXME or an HTML comment. Resolve it or delete the line.")
        for match in PLACEHOLDER_RE.finditer(line):
            report.error(where, f"placeholder {match.group(0)}. Replace it with a confirmed value or delete the line.")

    heads = headings(lines)
    for index, (number, level, text) in enumerate(heads):
        end = len(lines) + 1
        for next_number, next_level, _ in heads[index + 1:]:
            if next_level <= level:
                end = next_number
                break
        body = [line for line in lines[number:end - 1] if line.strip()]
        if not body:
            report.error(f"{rel}:{number}", f'section "{text}" is empty. Fill it or delete the heading.')


def heading_set(path):
    return {text for _, _, text in headings(read_lines(path))}


def check_pointers(rel, lines, root, report):
    for number, line, in_fence in outside_fences(lines):
        if in_fence:
            continue
        for match in POINTER_RE.finditer(line):
            target, section = match.group(1), match.group(2)
            path = root / target
            if not path.is_file():
                report.error(f"{rel}:{number}", f"pointer to `{target}`, which does not exist.")
                continue
            if section not in heading_set(path):
                report.error(
                    f"{rel}:{number}",
                    f'section "{section}" not found in `{target}`. Match the heading text exactly.',
                )


def check_paths(rel, lines, root, report, skip_lines, base=None):
    for number, line, in_fence in outside_fences(lines):
        if in_fence or number in skip_lines:
            continue
        pointed = {m.group(1) for m in POINTER_RE.finditer(line)}
        for span in CODE_SPAN_RE.findall(line):
            if span in pointed or span.rstrip("/") in (".prd", ".design", ".env", ".env.example"):
                continue
            if " " in span or "<" in span or "*" in span or "://" in span:
                continue
            if not (FILE_EXT_RE.search(span) or span.endswith("/")):
                continue
            if (root / span).exists() or (base is not None and (base / span).exists()):
                continue
            where = f"{rel}:{number}"
            if span.startswith(STRICT_PREFIXES) or (base is not None and span.startswith("references/")):
                report.error(where, f"`{span}` does not exist. Fix the path or create the file.")
            else:
                report.warn(where, f"`{span}` not found in the repo. Check the path is right.")


def load_sources(root):
    sources = {}
    for name in CONFIG_FILES:
        path = root / name
        if path.is_file():
            sources[name] = path.read_text(encoding="utf-8", errors="replace")
    for pattern in CI_GLOBS:
        for path in sorted(root.glob(pattern)):
            sources[path.relative_to(root).as_posix()] = path.read_text(encoding="utf-8", errors="replace")
    return sources


def package_scripts(text):
    try:
        return set((json.loads(text).get("scripts") or {}).keys())
    except (ValueError, AttributeError):
        return set()


def runner_defines(command, source_name, text):
    """True when the runner named in the command defines the task in this source."""
    words = command.split()
    if not words:
        return False
    tool = words[0]
    rest = words[1:]
    base = Path(source_name).name

    if tool == "make" and base.lower() in ("makefile", "gnumakefile"):
        targets = [w for w in rest if not w.startswith("-") and "=" not in w]
        return bool(targets) and all(
            re.search(rf"^{re.escape(t)}\s*:(?!=)", text, re.MULTILINE) for t in targets
        )
    if tool in ("npm", "pnpm", "yarn", "bun") and base == "package.json":
        if rest[:1] in (["install"], ["ci"], ["i"]) or not rest:
            return True
        name = rest[1] if rest[0] == "run" and len(rest) > 1 else rest[0]
        return name in package_scripts(text)
    if tool == "task" and base.startswith("Taskfile"):
        return bool(rest) and re.search(rf"^\s+{re.escape(rest[0])}\s*:", text, re.MULTILINE) is not None
    if tool == "just" and base.lower() == "justfile":
        return bool(rest) and re.search(rf"^{re.escape(rest[0])}\b[^\n:]*:", text, re.MULTILINE) is not None
    if tool in ("poetry", "pdm", "hatch", "uv") and base == "pyproject.toml":
        if rest[:1] == ["install"] or rest[:1] == ["sync"]:
            return True
        if rest[:1] == ["run"] and len(rest) > 1:
            return re.search(rf"\b{re.escape(rest[1])}\b", text) is not None
    if tool == "cargo" and base == "Cargo.toml":
        return True
    if tool == "go" and base == "go.mod":
        return True
    return False


def check_commands(rel, lines, root, report):
    start, body = section_lines(lines, "Commands")
    if start is None:
        report.error(rel, 'no "## Commands" section. Add the test and lint commands at least.')
        return set()
    sources = load_sources(root)
    rows = []
    for offset, line in enumerate(body, start + 1):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", stripped.strip("|"))]
        if all(set(c) <= set("-: ") for c in cells):
            continue
        rows.append((offset, cells))
    if not rows:
        report.error(f"{rel}:{start}", "Commands has no table rows.")
        return set()

    header = [c.lower() for c in rows[0][1]]
    data = rows[1:] if "command" in header else rows
    source_col = header.index("source") if "source" in header else None
    command_col = header.index("command") if "command" in header else 1
    if source_col is None:
        report.warn(f"{rel}:{rows[0][0]}", "Commands has no Source column. Add one naming the file each command comes from.")

    tasks = set()
    command_lines = set()
    for number, cells in data:
        command_lines.add(number)
        where = f"{rel}:{number}"
        task = cells[0] if cells else "?"
        tasks.add(task.lower())
        cell = cells[command_col] if command_col < len(cells) else ""
        spans = CODE_SPAN_RE.findall(cell)
        if not spans:
            report.error(where, f'row "{task}" has no command in backticks.')
            continue
        command = " ".join(spans[0].split())
        source = cells[source_col].strip("` ") if source_col is not None and source_col < len(cells) else ""

        if "unverified" in source.lower():
            report.warn(where, f'`{command}` is unverified. Confirm it once its config file exists, then name the file in Source.')
            continue
        if source:
            if source not in sources:
                if (root / source).is_file():
                    sources[source] = (root / source).read_text(encoding="utf-8", errors="replace")
                else:
                    report.error(where, f"Source `{source}` does not exist. Name the file that defines the command, or write unverified.")
                    continue
            candidates = {source: sources[source]}
        else:
            candidates = sources
        found = any(
            command in " ".join(text.split()) or runner_defines(command, name, text)
            for name, text in candidates.items()
        )
        if not found:
            where_text = f"`{source}`" if source else "the project's config or CI"
            report.error(
                where,
                f"`{command}` not found in {where_text}. Confirm the real command and its source, or mark Source unverified. Never invent one.",
            )

    for required in ("test", "lint"):
        if not any(required in t for t in tasks):
            report.warn(f"{rel}:{start}", f'Commands has no "{required}" row. Add it if the project has one.')
    return command_lines


def check_pointer_section(rel, lines, report, title, triggers):
    start, body = section_lines(lines, title)
    if start is None:
        return
    for offset, line in enumerate(body, start + 1):
        stripped = line.strip()
        if not stripped.startswith(("-", "*")):
            continue
        where = f"{rel}:{offset}"
        if not CODE_SPAN_RE.search(stripped):
            report.error(where, f"{title} pointer has no path in backticks.")
        if not any(t in stripped.lower() for t in triggers):
            report.error(where, f'{title} pointer has no trigger. End it with "{triggers[0].capitalize()} <kind of task>."')


def parse_frontmatter(lines):
    if not lines or lines[0].strip() != "---":
        return None
    fields = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return fields
        match = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if match:
            fields[match.group(1)] = match.group(2).strip().strip("'\"")
    return None


def check_repo_skills(root, agents_text, report):
    for skills_dir in SKILL_DIRS:
        folder = root / skills_dir
        if not folder.is_dir():
            continue
        for skill in sorted(p for p in folder.iterdir() if p.is_dir()):
            skill_rel = skill.relative_to(root).as_posix()
            skill_md = skill / "SKILL.md"
            if not skill_md.is_file():
                report.error(skill_rel, "skill folder has no SKILL.md (exact casing). Add it or delete the folder.")
                continue
            md_rel = f"{skill_rel}/SKILL.md"
            md_lines = read_lines(skill_md)
            front = parse_frontmatter(md_lines)
            if front is None:
                report.error(md_rel, "no frontmatter between --- lines. Add name and description.")
            else:
                if front.get("name") != skill.name:
                    report.error(md_rel, f'frontmatter name "{front.get("name", "")}" does not match the folder "{skill.name}".')
                description = front.get("description", "")
                if not description:
                    report.error(md_rel, "frontmatter has no description. Say what it does and when to use it.")
                elif "use when" not in description.lower():
                    report.warn(md_rel, 'description has no "Use when". Agents pick a skill from this line alone.')
            check_common(md_rel, md_lines, report)
            check_paths(md_rel, md_lines, root, report, set(), base=skill)
            refs = skill / "references"
            if refs.is_dir():
                for ref in sorted(refs.rglob("*.md")):
                    ref_rel = ref.relative_to(root).as_posix()
                    check_common(ref_rel, read_lines(ref), report)
            if skill_rel not in agents_text:
                report.warn(skill_rel, 'no pointer from AGENTS.md. Add one under "## Skills" with "Use when".')


def check_never_alternatives(rel, lines, report):
    start, body = section_lines(lines, "Limits")
    if start is None:
        report.warn(rel, 'no "## Limits" section. Add ALWAYS, ASK FIRST and NEVER lists.')
        return
    tier = None
    for offset, line in enumerate(body, start + 1):
        stripped = line.strip()
        match = TIER_RE.match(stripped)
        if match:
            tier = match.group(1).upper()
            continue
        if tier == "NEVER" and stripped.startswith(("-", "*")):
            if not ALTERNATIVE_RE.search(stripped.rstrip(".").lstrip("-* ")):
                report.warn(f"{rel}:{offset}", "NEVER line names no alternative. Add what to do instead.")


DRAFT_DIRS = (".prd", ".design")
LINK_RE = re.compile(r"https?://\S+")


def gitignore_covers(root, name):
    path = root / ".gitignore"
    if not path.is_file():
        return False
    entries = {line.strip().lstrip("/").rstrip("/") for line in read_lines(path)}
    return name in entries


def check_sources_of_truth(rel, lines, root, report):
    start, body = section_lines(lines, "Sources of truth")
    drafts = [d for d in DRAFT_DIRS if (root / d).exists()]
    if start is None:
        if drafts:
            report.warn(rel, f'{", ".join(drafts)} found but no "## Sources of truth" section. Name the space that holds PRDs and design docs.')
    else:
        for offset, line in enumerate(body, start + 1):
            stripped = line.strip()
            if not stripped.startswith(("-", "*")):
                continue
            where = f"{rel}:{offset}"
            if LINK_RE.search(stripped) or "link pending" in stripped.lower():
                for name in DRAFT_DIRS:
                    if name not in stripped:
                        report.warn(where, f"source of truth does not say that local copies in {name}/ are git-ignored.")
            if LINK_RE.search(stripped):
                continue
            if "link pending" in stripped.lower():
                report.warn(where, "source of truth has no link yet. Add the space's link when it exists.")
            else:
                report.error(where, 'source of truth has no link. Add the link, or write "link pending".')
    if start is not None or drafts:
        for name in DRAFT_DIRS:
            if not gitignore_covers(root, name):
                report.warn(".gitignore", f"{name}/ is not ignored. Add it so local drafts stay out of git.")


def check_section_length(rel, lines, report):
    heads = headings(lines)
    for index, (number, level, text) in enumerate(heads):
        if level != 2:
            continue
        end = len(lines) + 1
        for next_number, next_level, _ in heads[index + 1:]:
            if next_level <= level:
                end = next_number
                break
        size = sum(1 for line in lines[number:end - 1] if line.strip())
        if size > SECTION_LINES:
            report.warn(
                f"{rel}:{number}",
                f'section "{text}" has {size} lines, over {SECTION_LINES}. Move it to docs/agents/ and leave one pointer line.',
            )


def check_readme_duplicates(rel, lines, root, report):
    readme = next((root / n for n in ("README.md", "README.rst", "README") if (root / n).is_file()), None)
    if readme is None:
        return
    readme_lines = {" ".join(l.split()).lower() for l in read_lines(readme)}
    for number, line, in_fence in outside_fences(lines):
        normalized = " ".join(line.split()).lower()
        if not in_fence and len(normalized) >= 40 and normalized in readme_lines:
            report.warn(f"{rel}:{number}", "line repeats the README. Delete it here or point to the README section.")


def main():
    parser = argparse.ArgumentParser(description="Check AGENTS.md and docs/agents/ in a repository.")
    parser.add_argument("root", nargs="?", default=".", help="repository root (default: current folder)")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    agents = root / "AGENTS.md"
    if not agents.is_file():
        print(f"MISSING: {agents} not found. Create AGENTS.md at the repository root.")
        return 2

    report = Report()
    lines = read_lines(agents)
    rel = "AGENTS.md"

    count = len(lines)
    if count > MAX_LINES:
        report.error(rel, f"{count} lines, over the {MAX_LINES} limit. Apply the four tests, then move topics to docs/agents/.")
    elif count > TARGET_LINES:
        report.warn(rel, f"{count} lines, over the {TARGET_LINES}-line target. Look for topics to move to docs/agents/.")

    check_common(rel, lines, report)
    command_lines = check_commands(rel, lines, root, report)
    check_pointer_section(rel, lines, report, "Docs", ("read when",))
    check_pointer_section(rel, lines, report, "Skills", ("use when", "read when"))
    check_never_alternatives(rel, lines, report)
    check_section_length(rel, lines, report)
    check_sources_of_truth(rel, lines, root, report)
    check_pointers(rel, lines, root, report)
    check_paths(rel, lines, root, report, command_lines)
    check_readme_duplicates(rel, lines, root, report)

    agents_text = "\n".join(lines)
    docs_dir = root / "docs" / "agents"
    if docs_dir.is_dir():
        for path in sorted(docs_dir.rglob("*.md")):
            doc_rel = path.relative_to(root).as_posix()
            doc_lines = read_lines(path)
            check_common(doc_rel, doc_lines, report)
            check_pointers(doc_rel, doc_lines, root, report)
            if doc_rel not in agents_text:
                report.warn(doc_rel, 'no pointer from AGENTS.md. Add one under "## Docs" with a trigger, or delete the file.')
            steps = sum(1 for line in doc_lines if STEP_RE.match(line))
            if steps >= PROCEDURE_STEPS:
                report.warn(doc_rel, f"{steps} numbered steps: this looks like a procedure. Move it to a repo skill in .agents/skills/.")
    check_repo_skills(root, agents_text, report)

    for line in report.errors:
        print(f"ERROR   {line}")
    for line in report.warnings:
        print(f"WARNING {line}")
    status = "FAIL" if report.errors else "PASS"
    print(f"{status}: {len(report.errors)} error(s), {len(report.warnings)} warning(s), AGENTS.md has {count} lines.")
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
