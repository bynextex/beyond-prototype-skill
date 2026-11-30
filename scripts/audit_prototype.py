#!/usr/bin/env python3
"""Static scanner for common vibe-coding red flags in mobile/app projects.

Scans a project directory for hardcoded secrets, empty catch blocks,
uncleaned listeners, magic color values, and missing accessibility labels.
Returns exit code 0 if clean, 1 if issues found.
"""

from __future__ import annotations

import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

SCAN_EXTENSIONS = {
    ".ts", ".tsx", ".js", ".jsx",
    ".swift", ".kt", ".kts",
    ".dart",
    ".py",
}

IGNORE_DIRS = {
    "node_modules", ".git", "build", "dist", ".expo",
    "Pods", ".gradle", "__pycache__", ".dart_tool",
    "target", "venv", ".venv",
}


@dataclass
class Finding:
    file: str
    line: int
    rule: str
    message: str


@dataclass
class AuditReport:
    findings: list[Finding] = field(default_factory=list)

    @property
    def clean(self) -> bool:
        return len(self.findings) == 0

    def add(self, file: str, line: int, rule: str, message: str) -> None:
        self.findings.append(Finding(file=file, line=line, rule=rule, message=message))

    def summary(self) -> str:
        if self.clean:
            return "PASS: no issues found."
        grouped: dict[str, int] = {}
        for f in self.findings:
            grouped[f.rule] = grouped.get(f.rule, 0) + 1
        lines = [f"FAIL: {len(self.findings)} issue(s) found."]
        for rule, count in sorted(grouped.items()):
            lines.append(f"  {rule}: {count}")
        return "\n".join(lines)


# Regex patterns for each rule
SECRET_PATTERN = re.compile(
    r"""(?:api[_-]?key|secret|password|token|auth)\s*[:=]\s*["'][^"']{8,}["']""",
    re.IGNORECASE,
)

EMPTY_CATCH_PATTERNS = [
    re.compile(r"catch\s*\([^)]*\)\s*\{\s*\}"),           # JS/TS/Kotlin
    re.compile(r"catch\s*\{\s*\}"),                         # Swift
    re.compile(r"except\s*.*:\s*\n\s*pass\b"),              # Python
    re.compile(r"on\s+\w+\s+catch\s*\([^)]*\)\s*\{\s*\}"), # Dart
]

MAGIC_COLOR_PATTERN = re.compile(
    r"""(?:color|background|fill|stroke|tint)\s*[:=]\s*["']?#[0-9a-fA-F]{3,8}\b""",
    re.IGNORECASE,
)

UNCLEANED_LISTENER_PATTERNS = [
    re.compile(r"addEventListener\s*\("),
    re.compile(r"setInterval\s*\("),
    re.compile(r"setTimeout\s*\("),
]

MISSING_A11Y_PATTERNS = [
    re.compile(r"""<(?:img|Image)\b(?![^>]*(?:alt|accessibilityLabel|contentDescription))"""),
    re.compile(r"""<div\s[^>]*onClick"""),
]


def scan_file(filepath: Path, root: Path, report: AuditReport) -> None:
    try:
        content = filepath.read_text(encoding="utf-8", errors="replace")
    except (OSError, UnicodeDecodeError):
        return

    rel = str(filepath.relative_to(root)).replace("\\", "/")
    lines = content.splitlines()

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()

        # Skip comment lines
        if stripped.startswith("//") or stripped.startswith("#") or stripped.startswith("*"):
            continue

        # Rule: hardcoded secrets
        if SECRET_PATTERN.search(line):
            # Ignore common false positives (placeholder values)
            lower = line.lower()
            if not any(fp in lower for fp in ["example", "placeholder", "your_", "xxx", "todo", "fixme", "env."]):
                report.add(rel, idx, "hardcoded-secret", stripped[:120])

        # Rule: magic color values outside design tokens
        if MAGIC_COLOR_PATTERN.search(line):
            report.add(rel, idx, "magic-color", stripped[:120])

        # Rule: potential listener leak
        for pat in UNCLEANED_LISTENER_PATTERNS:
            if pat.search(line):
                report.add(rel, idx, "potential-listener-leak", stripped[:120])
                break

        # Rule: missing accessibility
        for pat in MISSING_A11Y_PATTERNS:
            if pat.search(line):
                report.add(rel, idx, "missing-a11y", stripped[:120])
                break

    # Multi-line check: empty catch blocks
    for pat in EMPTY_CATCH_PATTERNS:
        for match in pat.finditer(content):
            line_num = content[:match.start()].count("\n") + 1
            report.add(rel, line_num, "empty-catch", match.group().strip()[:120])


def scan_directory(root: Path) -> AuditReport:
    report = AuditReport()

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for fname in filenames:
            fpath = Path(dirpath) / fname
            if fpath.suffix in SCAN_EXTENSIONS:
                scan_file(fpath, root, report)

    return report


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: audit_prototype.py <project_root>", file=sys.stderr)
        return 2

    root = Path(sys.argv[1]).resolve()
    if not root.is_dir():
        print(f"ERROR: {root} is not a directory", file=sys.stderr)
        return 2

    report = scan_directory(root)

    for f in report.findings:
        print(f"{f.file}:{f.line} [{f.rule}] {f.message}")

    print()
    print(report.summary())
    return 0 if report.clean else 1


if __name__ == "__main__":
    raise SystemExit(main())
