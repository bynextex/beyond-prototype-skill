#!/usr/bin/env python3
"""Validate SKILL.md structure, frontmatter, line budget, and reference links."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
SKILL_FILE = ROOT / "skills" / "beyond-prototype" / "SKILL.md"
REFS_DIR = ROOT / "skills" / "beyond-prototype" / "references"
MAX_SKILL_LINES = 180


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.DOTALL)
    if not match:
        raise ValueError("Missing or malformed YAML frontmatter block")
    meta: dict[str, str] = {}
    for line in match.group(1).splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" in line:
            key, val = line.split(":", 1)
            meta[key.strip()] = val.strip().strip('"').strip("'")
    return meta


def validate() -> int:
    errors: list[str] = []

    if not SKILL_FILE.is_file():
        errors.append(f"SKILL.md not found at {SKILL_FILE}")
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1

    content = SKILL_FILE.read_text(encoding="utf-8")
    line_count = len(content.splitlines())

    # Check line budget
    if line_count > MAX_SKILL_LINES:
        errors.append(
            f"SKILL.md has {line_count} lines (max {MAX_SKILL_LINES})"
        )

    # Check frontmatter
    try:
        meta = parse_frontmatter(content)
        if not meta.get("name"):
            errors.append("Missing 'name' in frontmatter")
        if not meta.get("description"):
            errors.append("Missing 'description' in frontmatter")
    except ValueError as exc:
        errors.append(str(exc))

    # Check reference links
    ref_links = re.findall(r"\]\((references/[^)]+)\)", content)
    for ref in ref_links:
        ref_path = SKILL_FILE.parent / ref
        if not ref_path.is_file():
            errors.append(f"Broken reference link: {ref}")

    # Check reference directory has files
    if REFS_DIR.is_dir():
        ref_files = list(REFS_DIR.glob("*.md"))
        if len(ref_files) < 3:
            errors.append(
                f"Expected at least 3 reference files, found {len(ref_files)}"
            )
    else:
        errors.append(f"References directory not found: {REFS_DIR}")

    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1

    print(
        f"OK: SKILL.md validated ({line_count} lines, "
        f"{len(ref_links)} reference links, all present)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(validate())
