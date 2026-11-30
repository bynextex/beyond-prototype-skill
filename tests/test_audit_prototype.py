#!/usr/bin/env python3
"""Unit tests for audit_prototype.py scanner."""

import tempfile
import textwrap
import unittest
from pathlib import Path

# Allow importing from scripts/
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from audit_prototype import scan_directory  # noqa: E402


class TestAuditPrototype(unittest.TestCase):

    def _write(self, root: Path, name: str, content: str) -> None:
        p = root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(textwrap.dedent(content), encoding="utf-8")

    def test_detects_hardcoded_secret(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root, "app.ts", '''\
                const API_KEY = "sk-1234567890abcdef";
            ''')
            report = scan_directory(root)
            rules = [f.rule for f in report.findings]
            self.assertIn("hardcoded-secret", rules)

    def test_detects_empty_catch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root, "handler.ts", '''\
                try { doWork(); } catch (e) {}
            ''')
            report = scan_directory(root)
            rules = [f.rule for f in report.findings]
            self.assertIn("empty-catch", rules)

    def test_detects_magic_color(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root, "styles.tsx", '''\
                const style = { color: "#3B82F6" };
            ''')
            report = scan_directory(root)
            rules = [f.rule for f in report.findings]
            self.assertIn("magic-color", rules)

    def test_detects_missing_a11y(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root, "button.tsx", '''\
                <div onClick={handleClick}>Submit</div>
            ''')
            report = scan_directory(root)
            rules = [f.rule for f in report.findings]
            self.assertIn("missing-a11y", rules)

    def test_clean_code_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root, "app.ts", '''\
                import { colors } from "./theme";
                function greet(name: string): string {
                    return "Hello " + name;
                }
            ''')
            report = scan_directory(root)
            self.assertTrue(report.clean, f"Unexpected findings: {report.findings}")

    def test_ignores_node_modules(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root, "node_modules/pkg/index.js", '''\
                const secret = "sk-should-be-ignored-12345";
            ''')
            report = scan_directory(root)
            self.assertTrue(report.clean)


if __name__ == "__main__":
    unittest.main()
