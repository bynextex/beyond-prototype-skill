#!/usr/bin/env python3
"""Validate SKILL.md structure, plugin manifests, directory lints, and links."""

import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
PLUGIN_DIR = ROOT / "plugin"
SKILL_FILE = PLUGIN_DIR / "skills" / "beyond-prototype" / "SKILL.md"
REFS_DIR = PLUGIN_DIR / "skills" / "beyond-prototype" / "references"
PLUGIN_JSON = PLUGIN_DIR / ".claude-plugin" / "plugin.json"
ICON_PNG = PLUGIN_DIR / ".claude-plugin" / "icon.png"
MARKETPLACE_JSON = ROOT / ".claude-plugin" / "marketplace.json"
MAX_SKILL_LINES = 180

ALLOWED_PLUGIN_EXTS = {".md", ".txt", ".json", ".yml", ".yaml", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
FORBIDDEN_PLUGIN_NAMES = {"claude.md", "claude.local.md", "agents.md"}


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
        print(f"FAIL: SKILL.md not found at {SKILL_FILE}", file=sys.stderr)
        return 1

    content = SKILL_FILE.read_text(encoding="utf-8")
    line_count = len(content.splitlines())

    if line_count > MAX_SKILL_LINES:
        errors.append(f"SKILL.md has {line_count} lines (max {MAX_SKILL_LINES})")

    try:
        meta = parse_frontmatter(content)
        if not meta.get("name"):
            errors.append("Missing 'name' in frontmatter")
        if not meta.get("description"):
            errors.append("Missing 'description' in frontmatter")
    except ValueError as exc:
        errors.append(str(exc))

    ref_links = re.findall(r"\]\((references/[^)]+)\)", content)
    for ref in ref_links:
        if not (SKILL_FILE.parent / ref).is_file():
            errors.append(f"Broken reference link: {ref}")

    if REFS_DIR.is_dir():
        ref_files = list(REFS_DIR.glob("*.md"))
        if len(ref_files) < 3:
            errors.append(f"Expected at least 3 reference files, found {len(ref_files)}")
    else:
        errors.append(f"References directory not found: {REFS_DIR}")

    for manifest_path, required_keys in [
        (PLUGIN_JSON, ("name", "version", "skills", "icon")),
        (MARKETPLACE_JSON, ("name", "owner", "plugins")),
    ]:
        if not manifest_path.is_file():
            errors.append(f"Missing plugin manifest: {manifest_path}")
            continue
        try:
            data = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {manifest_path}: {exc}")
            continue
        for key in required_keys:
            if not data.get(key):
                errors.append(f"{manifest_path.name}: missing required key '{key}'")

    if not ICON_PNG.is_file():
        errors.append(f"Missing plugin icon: {ICON_PNG}")

    # Enforce strict Claude Plugin Directory checks on plugin/
    for p in PLUGIN_DIR.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(PLUGIN_DIR)
        if p.name.lower() in FORBIDDEN_PLUGIN_NAMES:
            errors.append(f"Forbidden file inside plugin/: {rel}")
        ext = p.suffix.lower()
        if p.name != "LICENSE" and ext not in ALLOWED_PLUGIN_EXTS:
            errors.append(f"Disallowed file type inside plugin/: {rel}")
        if ext in {".md", ".txt", ".json", ".yml", ".yaml"} or p.name == "LICENSE":
            text = p.read_text(encoding="utf-8")
            if text.startswith("#!"):
                errors.append(f"Shebang not allowed inside plugin/: {rel}")
            if "| bash" in text or "| sh" in text or "| iex" in text:
                errors.append(f"Download-and-execute shell pattern inside plugin/: {rel}")

    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1

    print(
        f"OK: SKILL.md validated ({line_count} lines, "
        f"{len(ref_links)} reference links, clean plugin/ directory & icon)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(validate())
