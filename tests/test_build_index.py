import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts", "build_index.py")

TAXONOMY = {
    "stages": {"frame": "f", "verify": "v", "ship": "s"},
    "kinds": {"rule": "r", "heuristic": "h"},
    "domains": {"software": "sw", "marketing": "mk"},
    "tools": {"git": "g", "nextjs": "n"},
}

AGENTS = "# A\n\n## Principles\n<!-- principles:start -->\nold\n<!-- principles:end -->\n\n## Rest\nkeep\n"


def principle(title="T", stage="verify", scope="universal", trigger="when x", kind="rule",
              seen_in="1", since="2026-01", why=True, rule=True, how=True):
    fm = ["---"]
    for k, v in [("title", title), ("stage", stage), ("scope", scope), ("trigger", trigger),
                 ("kind", kind), ("seen_in", seen_in), ("since", since)]:
        if v is not None:
            fm.append("%s: %s   # comment" % (k, v))
    fm.append("---")
    body = []
    if rule:
        body.append("**Rule:** r")
    if why:
        body.append("**Why:** w")
    if how:
        body.append("**How to apply:** h")
    return "\n".join(fm) + "\n\n" + "\n\n".join(body) + "\n"


class Base(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.root, "principles"))
        with open(os.path.join(self.root, "taxonomy.json"), "w") as f:
            json.dump(TAXONOMY, f)
        self.write("AGENTS.md", AGENTS)

    def tearDown(self):
        shutil.rmtree(self.root)

    def write(self, rel, text):
        with open(os.path.join(self.root, rel), "w") as f:
            f.write(text)

    def read(self, rel):
        with open(os.path.join(self.root, rel)) as f:
            return f.read()

    def run_script(self, *args):
        return subprocess.run([sys.executable, SCRIPT, "--root", self.root] + list(args),
                              capture_output=True, text=True)


class TestBuild(Base):
    def test_valid_build(self):
        self.write("principles/zeta.md", principle("Zeta", "ship", "universal", "when z"))
        self.write("principles/alpha.md", principle("Alpha", "verify", "universal", "when a"))
        self.write("principles/sw.md", principle("Sw", "verify", "domain:software", "when sw"))
        self.write("principles/mk.md", principle("Mk", "frame", "domain:marketing", "when mk"))
        self.write("principles/nx.md", principle("Nx", "verify", "tool:nextjs", "when nx"))
        self.write("principles/gt.md", principle("Gt", "verify", "tool:git", "when gt"))
        r = self.run_script()
        self.assertEqual(r.returncode, 0, r.stderr)
        idx = self.read("principles/INDEX.md")
        pos = [idx.index(s) for s in ["## Universal", "## domain:marketing", "## domain:software",
                                      "## tool:git", "## tool:nextjs"]]
        self.assertEqual(pos, sorted(pos))
        self.assertIn("- [Alpha](alpha.md) — when a", idx)
        # stage order: verify before ship within Universal; title order
        self.assertLess(idx.index("[Alpha]"), idx.index("[Zeta]"))
        self.assertLess(idx.index("### verify"), idx.index("### ship"))
        agents = self.read("AGENTS.md")
        self.assertIn("- [Alpha](principles/alpha.md) — when a", agents)
        self.assertIn("**verify**", agents)
        self.assertNotIn("Sw", agents.replace("Domain", ""))
        self.assertNotIn("when sw", agents)
        self.assertNotIn("old", agents)
        self.assertIn("Domain and tool principles: principles/INDEX.md", agents)
        self.assertIn("## Rest\nkeep", agents)

    def test_empty(self):
        r = self.run_script()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("_No principles yet._", self.read("principles/INDEX.md"))
        a = self.read("AGENTS.md")
        self.assertIn("_No principles yet._", a)
        self.assertIn("Domain and tool principles: principles/INDEX.md", a)


class TestValidation(Base):
    def assertFails(self, name, text, fragment=None):
        self.write("principles/%s" % name, text)
        r = self.run_script()
        self.assertEqual(r.returncode, 1)
        self.assertIn(name, r.stderr)
        if fragment:
            self.assertIn(fragment, r.stderr)

    def test_invalid_stage(self):
        self.assertFails("a.md", principle(stage="bogus"), "stage")

    def test_unknown_domain(self):
        self.assertFails("a.md", principle(scope="domain:cooking"), "scope")

    def test_unknown_tool(self):
        self.assertFails("a.md", principle(scope="tool:hammer"), "scope")

    def test_seen_in_zero(self):
        self.assertFails("a.md", principle(seen_in="0"), "seen_in")

    def test_missing_why(self):
        self.assertFails("a.md", principle(why=False), "Why")

    def test_missing_trigger(self):
        self.assertFails("a.md", principle(trigger=None), "trigger")

    def test_empty_trigger(self):
        self.assertFails("a.md", principle(trigger=""), "trigger")

    def test_bad_since_and_kind(self):
        self.assertFails("a.md", principle(since="2026-13x", kind="nope"))

    def test_multiple_errors(self):
        self.write("principles/a.md", principle(stage="bogus"))
        self.write("principles/b.md", principle(seen_in="0"))
        self.write("principles/c.md", principle(why=False))
        r = self.run_script()
        self.assertEqual(r.returncode, 1)
        for n in ("a.md", "b.md", "c.md"):
            self.assertIn(n, r.stderr)

    def test_missing_markers(self):
        self.write("AGENTS.md", "# no markers\n")
        r = self.run_script()
        self.assertEqual(r.returncode, 1)
        self.assertIn("AGENTS.md", r.stderr)


class TestCheck(Base):
    def test_check_flow(self):
        self.write("principles/a.md", principle("A"))
        r = self.run_script("--check")
        self.assertEqual(r.returncode, 1)  # nothing generated yet
        self.assertFalse(os.path.exists(os.path.join(self.root, "principles/INDEX.md")))
        self.assertIn("old", self.read("AGENTS.md"))
        self.assertEqual(self.run_script().returncode, 0)
        self.assertEqual(self.run_script("--check").returncode, 0)
        before = (self.read("AGENTS.md"), self.read("principles/INDEX.md"))
        self.write("principles/b.md", principle("B"))
        r = self.run_script("--check")
        self.assertEqual(r.returncode, 1)
        self.assertEqual(before, (self.read("AGENTS.md"), self.read("principles/INDEX.md")))

    def test_check_invalid(self):
        self.write("principles/a.md", principle(stage="bogus"))
        self.assertEqual(self.run_script("--check").returncode, 1)


if __name__ == "__main__":
    unittest.main()
