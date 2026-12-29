# /// script
# requires-python = ">=3.10"
# dependencies = ["certifi", "pyyaml"]
# ///
"""Offline packaging and lookup contracts. No agents, downloads or guide execution."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import check


class Finder(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = check.ROOT / "skills" / "find-forecasting-tool"
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.folder = shutil.copytree(cls.source, Path(tmp.name) / "finder copy")

    def cli(self, *args, stdin=""):
        return subprocess.run(
            [sys.executable, "-I", str(self.folder / "scripts/find.py"), *args],
            input=stdin, cwd=self.folder.parent, text=True, capture_output=True, check=True,
        ).stdout

    def test_standalone_copy_matches_every_source(self):
        data = (self.folder / "references/catalog.jsonl").read_text()
        entries, skills, errors, _ = check.offline(check.ROOT)
        self.assertTrue(data == check.catalogue(check.ROOT, entries, skills),
                        "Run uv run evals/check.py --offline --bundle")
        rows = [r for r in map(json.loads, data.splitlines()) if "notice" not in r]
        self.assertEqual(errors, [])
        self.assertEqual(len(entries), len(rows))
        for e, r in zip(entries, rows):
            self.assertEqual(r["name"], e["name"])
            self.assertEqual(r["login"], e["login"])
            if e["skill"].startswith("none"):
                self.assertNotIn("guide", r)
                continue
            guide = check.ROOT / "skills" / e["skill"].strip("`") / "SKILL.md"
            self.assertEqual(r["guide"], guide.read_text().split("---\n", 2)[2].strip())
        self.assertIn("waterservices.usgs.gov", self.cli("--moved", "waterservices.usgs.gov"))

    def test_complete_guide_including_limits(self):
        guide = self.cli("--show", "bantham")
        self.assertIn("fc.prob_by(flood)", guide)
        self.assertIn("512 steps", guide)
        self.assertIn("https://digilab-ai.github.io/bantham/quickstart/", guide)

    def test_metadata_lookup_and_access(self):
        self.assertIn("hydro-verification", self.cli("reforecasts"))
        self.assertIn("free API key", self.cli("--show", "rebird"))
        self.assertIn("read", self.cli("--show", "cell2firer"))

    def test_card_shows_why_a_guide_matched(self):
        line = next(line for line in self.cli("polygons densities").splitlines()
                    if line.endswith("--show sf"))
        self.assertIn("densities", line)

    def test_hook_is_a_bounded_copy_of_context(self):
        terms = "river gauges water temperature"
        text = self.cli("--context", stdin=terms)
        self.assertIn("rivretrieve", text)
        self.assertIn("hydrodownloadr", text)
        self.assertLessEqual(text.count("| --show "), 3)
        event = {"hook_event_name": "UserPromptSubmit", "prompt": terms}
        self.assertEqual(json.loads(self.cli("--hook", stdin=json.dumps(event))), {
            "hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": text.strip()}
        })

    def test_unrelated_or_empty_input_adds_nothing(self):
        for text in ("", "forecast", "forecast sales next month", "water water water", "waters and water", "fix a Python import"):
            self.assertEqual("", self.cli("--context", stdin=text))
        self.assertEqual({}, json.loads(self.cli("--hook", stdin='{"prompt":"forecast"}')))

    def test_prompt_never_becomes_code_or_context(self):
        prompt = 'marine heatwave " OR NEAR(* - : $(echo PRIVATE_TEXT)'
        text = self.cli("--context", stdin=prompt)
        self.assertIn("xrmhw", text)
        self.assertNotIn("PRIVATE_TEXT", text)
        self.assertNotIn("pip install", text)
        self.assertNotIn("Use when", text)


if __name__ == "__main__":
    unittest.main()
