# /// script
# requires-python = ">=3.10"
# dependencies = ["certifi", "pyyaml"]
# ///
"""Prove that check.py catches each fault it claims to: uv run evals/test_check.py"""
import tempfile
import unittest
from pathlib import Path

import check

LINE = ("- [Tool](https://example.org/tool) - Does a thing. | New | 1.0, 2026-01-02 | MIT | "
        "`pip install tool` | login: no | skill: `tool`")
README = f"# List\n\n## Contents\n\n- [Things](#things)\n\n## Things\n\n{LINE}\n"
SKILL = ('---\nname: {name}\ndescription: A tool. Use when testing.\nmetadata:\n  package: pypi:tool\n'
         '  version: "1.0"\n  checked: "2026-01-02"\n  example: ran\n---\n\nBody.\n')


class Offline(unittest.TestCase):
    def errors(self, readme=README, skills=None):
        root = Path(tempfile.mkdtemp())
        (root / "README.md").write_text(readme)
        for name, text in {"find-forecasting-tool": SKILL.format(name="find-forecasting-tool"),
                           **({"tool": SKILL.format(name="tool")} if skills is None else skills)}.items():
            (root / "skills" / name).mkdir(parents=True)
            (root / "skills" / name / "SKILL.md").write_text(text)
        return " ".join(check.offline(root)[2])

    def test_clean(self):
        self.assertEqual(self.errors(), "")

    def test_entry_without_skill(self):
        self.assertIn("tool: entry has no skill", self.errors(skills={}))

    def test_skill_without_entry(self):
        both = {n: SKILL.format(name=n) for n in ("tool", "stray")}
        self.assertIn("stray: skill has no entry", self.errors(skills=both))

    def test_exemptions(self):
        exempt = README.replace("skill: `tool`", "skill: none (benchmark)")
        self.assertEqual(self.errors(exempt, {}), "")
        self.assertIn("not an exemption", self.errors(exempt.replace("benchmark", "too hard"), {}))

    def test_malformed_line(self):
        self.assertIn("not in the entry format", self.errors(README.replace("| MIT ", "")))

    def test_name_differs_from_folder(self):
        self.assertIn("name is other", self.errors(skills={"tool": SKILL.format(name="other")}))

    def test_version_differs(self):
        self.assertIn("README says 1.1", self.errors(README.replace("1.0,", "1.1,")))

    def test_too_many_links(self):
        extra = "\n".join(f"[x](https://example.org/{n})" for n in range(500))
        self.assertIn("splits into sub-indexes", self.errors(README + extra))

    def test_vendored_needs_source_and_licence(self):
        text = SKILL.format(name="tool").replace("  example", "  source: owner/repo/SKILL.md\n  example")
        self.assertIn("vendored skill needs", self.errors(skills={"tool": text}))


class Registries(unittest.TestCase):
    """These need the network."""

    def test_real_and_invented(self):
        for package, version in {"pypi:numpy": "2.0.0", "cran:mgcv": "1.9-1", "julia:Turing": "0.30.0",
                                 "npm:left-pad": "1.3.0"}.items():
            self.assertIsNone(check.in_registry(package, version)[0], package)
            self.assertIn("no version", check.in_registry(package, "99.99.99")[0])
        for package in ("pypi:no-such-package-xyzzy", "cran:nosuchpackagexyzzy", "github:maps/no-such-repo-xyzzy"):
            self.assertIn("not", check.in_registry(package, "1.0")[0])

    def test_dead_link(self):
        self.assertIsNotNone(check.bad_link("https://github.com/maps/no-such-repo-xyzzy")[1])


if __name__ == "__main__":
    unittest.main()
