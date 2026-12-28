# /// script
# requires-python = ">=3.10"
# dependencies = ["certifi", "pyyaml"]
# ///
"""Prove that check.py catches each fault it claims to: uv run evals/test_check.py"""
import collections
import contextlib
import http.server
import io
import subprocess
import tempfile
import threading
import time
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

    def test_section_named_by_the_finder(self):
        finder = SKILL.format(name="find-forecasting-tool")
        tool = SKILL.format(name="tool")
        body = "\n- **{0}**: things\n\n| You need | Look in |\n| --- | --- |\n| A thing | {1} |\n\nsh section.sh '{2}'\nsed -n '/^## {2}/,/^## /p'\n"
        def errors(*names):
            return self.errors(skills={"tool": tool, "find-forecasting-tool": finder + body.format(*names)})
        self.assertEqual(errors("Things", "Things; Thi", "Thi"), "")
        self.assertIn("no section 'Thing'", errors("Thing", "Things", "Things"))
        self.assertIn("starts with 'Gone'", errors("Things", "Things; Gone", "Things"))
        self.assertIn("starts with 'Gone'", errors("Things", "Things", "Gone"))

    def test_real_finder_names_sections(self):
        full, starts = check.named_sections(check.read_skill(check.ROOT / "skills" / "find-forecasting-tool")[1])
        self.assertGreater(len(full), 15)
        self.assertIn("Time-series", starts)

    def test_section_script_lists_every_entry(self):
        script = check.ROOT / "skills" / "find-forecasting-tool" / "section.sh"
        def lines(*args):
            out = subprocess.run(["sh", script, *args], capture_output=True, text=True)
            return out.returncode, [x for x in out.stdout.splitlines() if x.startswith("- ")]
        entries = check.read_readme((check.ROOT / "README.md").read_text())[0]
        for section in {e["section"] for e in entries}:
            mine = [e for e in entries if e["section"] == section]
            code, every = lines(section, "all")
            self.assertEqual((code, len(every)), (0, len(mine)), section)
            self.assertTrue(all(x.endswith("skill: " + e["skill"]) for x, e in zip(every, mine)), section)
            self.assertEqual(len(lines(section.upper())[1]), sum(e["status"] == "New" for e in mine), section)
        self.assertEqual(lines("no such section"), (1, []))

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


class Server(http.server.BaseHTTPRequestHandler):
    """A local site with one page per kind of answer."""
    hits = collections.Counter()

    def do_GET(self):
        Server.hits[self.path] += 1
        if self.path == "/slow":
            time.sleep(1)
        code = {"/ok": 200, "/gone": 404, "/down": 503, "/slow": 200}.get(self.path)
        if self.path == "/flaky":
            code = 503 if Server.hits[self.path] < 3 else 200
        self.send_response(code)
        self.send_header("Content-Length", "2")
        self.end_headers()
        if self.command == "GET":
            self.wfile.write(b"ok")

    do_HEAD = do_GET

    def log_message(self, *args):
        pass


class Quiet(http.server.ThreadingHTTPServer):
    def handle_error(self, request, client_address):
        pass  # the slow page writes to a client that has already hung up


class Links(unittest.TestCase):
    """A server that is down or slow gets a warning. A link that is wrong fails."""

    @classmethod
    def setUpClass(cls):
        cls.server = Quiet(("127.0.0.1", 0), Server)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.base = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        Server.hits.clear()
        waits, timeout = check.WAITS, check.TIMEOUT
        check.WAITS, check.TIMEOUT = (0.01, 0.01, 0.01), 0.2
        self.addCleanup(setattr, check, "WAITS", waits)
        self.addCleanup(setattr, check, "TIMEOUT", timeout)

    def test_good_page_passes(self):
        self.assertEqual(check.bad_link(self.base + "/ok")[1:], (None, False, None))

    def test_missing_page_fails_without_retries(self):
        _, error, _, warning = check.bad_link(self.base + "/gone")
        self.assertIn("answers 404", error)
        self.assertIsNone(warning)
        self.assertEqual(Server.hits["/gone"], 2)  # one HEAD, one GET

    def test_server_down_warns_after_retries(self):
        _, error, _, warning = check.bad_link(self.base + "/down")
        self.assertIsNone(error)
        self.assertIn("503", warning)
        self.assertEqual(Server.hits["/down"], 2 * (len(check.WAITS) + 1))

    def test_server_that_recovers_passes(self):
        self.assertEqual(check.bad_link(self.base + "/flaky")[1:], (None, False, None))
        self.assertEqual(Server.hits["/flaky"], 3)

    def test_slow_server_warns(self):
        _, error, _, warning = check.bad_link(self.base + "/slow")
        self.assertIsNone(error)
        self.assertIn("no answer", warning)

    def test_unknown_host_fails(self):
        _, error, _, warning = check.bad_link("http://no-such-host.invalid/")
        self.assertIn("no such host", error)
        self.assertIsNone(warning)

    def test_registry_page_down_warns(self):
        self.assertEqual(check.registry_check(f"url:{self.base}/ok", "none"), (None, None, None))
        error, _, warning = check.registry_check(f"url:{self.base}/down", "none")
        self.assertIsNone(error)
        self.assertIn("could not be checked", warning)
        self.assertIn("answers 404", check.registry_check(f"url:{self.base}/gone", "none")[0])

    def test_warnings_alone_pass(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(check.finish([], ["x could not be checked"]), 0)
            self.assertEqual(check.finish(["x answers 404"], []), 1)
        self.assertIn("WARN x could not be checked", out.getvalue())
        self.assertIn("FAIL x answers 404", out.getvalue())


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
