from pathlib import Path
import re

from .installer import InstallError

NUMBER_PATTERN = re.compile(r"^(PLAN|LESSON)-(\d{4})(?:-.*)?\.md$")
LESSON_PATTERN = re.compile(r"^LESSON-\d{4}(?:-.*)?\.md$")


def next_identifier(directory: Path, kind: str) -> str:
    highest = 0
    if directory.exists():
        for path in directory.iterdir():
            match = NUMBER_PATTERN.match(path.name)
            if match and match.group(1) == kind:
                highest = max(highest, int(match.group(2)))
    return f"{kind}-{highest + 1:04d}"


def create_plan(target: Path, name: str) -> Path:
    identifier = next_identifier(target / ".agent_rules" / "additional" / "plans", "PLAN")
    return _create_document(
        target / ".agent_rules" / "additional" / "plans" / _filename(identifier, name),
        _plan_template(identifier),
    )


def create_lesson(target: Path, name: str, trigger: str, rule: str) -> Path:
    if not trigger.strip() or not rule.strip():
        raise InstallError("Lesson trigger and prevention rule must not be empty")
    identifier = next_identifier(target / ".agent_rules" / "additional" / "lesson_learned", "LESSON")
    directory = target / ".agent_rules" / "additional" / "lesson_learned"
    destination = directory / _filename(identifier, name)
    _create_document(
        destination,
        _lesson_template(identifier, name, trigger, rule),
    )
    sync_lessons(target)
    return destination


def sync_lessons(target: Path) -> Path:
    directory = target / ".agent_rules" / "additional" / "lesson_learned"
    directory.mkdir(parents=True, exist_ok=True)
    lessons = sorted(
        (path for path in directory.iterdir() if path.is_file() and LESSON_PATTERN.match(path.name)),
        key=lambda path: path.name,
    )
    rows = [_index_row(path) for path in lessons]
    content = """# Lesson Learned Index

Read this index at the start of every task. Read a linked lesson in full only when its trigger
matches the current task.

| Lesson | Trigger | Prevention rule |
| --- | --- | --- |
"""
    content += "".join(f"{row}\n" for row in rows) if rows else "No lessons recorded yet.\n"
    index = directory / "INDEX.md"
    index.write_text(content, encoding="utf-8")
    return index


def _index_row(path: Path) -> str:
    content = path.read_text(encoding="utf-8")
    title_match = re.search(r"^#\s+(.+?)\s*$", content, flags=re.MULTILINE)
    title = title_match.group(1) if title_match else path.stem
    trigger = _section_value(content, "Trigger")
    rule = _section_value(content, "Prevention Rule")
    if not trigger or not rule:
        trigger = f"Legacy lesson; review {path.name} when relevant."
        rule = "See the full lesson for its prevention rule."
    return "| [{}]({}) | {} | {} |".format(
        _table_text(title),
        path.name,
        _table_text(trigger),
        _table_text(rule),
    )


def _section_value(content: str, section: str) -> str:
    match = re.search(
        rf"^##\s+{re.escape(section)}\s*\n(.*?)(?=^##\s+|\Z)",
        content,
        flags=re.MULTILINE | re.DOTALL | re.IGNORECASE,
    )
    if not match:
        return ""
    value = " ".join(
        line.strip().lstrip("-* ").strip()
        for line in match.group(1).splitlines()
        if line.strip()
    )
    return value.strip()


def _table_text(value: str) -> str:
    return re.sub(r"\s+", " ", value).replace("|", "\\|").strip()


def _filename(identifier: str, name: str) -> str:
    suffix = re.sub(r"[^a-zA-Z0-9]+", "-", name.strip()).strip("-").lower()
    return f"{identifier}-{suffix}.md" if suffix else f"{identifier}.md"


def _create_document(destination: Path, content: str) -> Path:
    if destination.exists():
        raise InstallError(f"Document already exists: {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(content, encoding="utf-8")
    return destination


def _plan_template(identifier: str) -> str:
    return f"""# {identifier}

## Overview

## Scope

## Investigation

## Proposed Approach

## Implementation Steps

## Testing and Verification

## Risks and Open Questions

## Completion Criteria

## Execution Summary
"""


def _lesson_template(identifier: str, name: str, trigger: str, rule: str) -> str:
    return f"""# {identifier}: {name.strip()}

## Trigger

- {trigger.strip()}

## Prevention Rule

- {rule.strip()}

## Context

## Lesson

## Action

## Verification
"""
