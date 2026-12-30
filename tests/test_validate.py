"""Opt-in tests for tools/validate.py. Standard library only, no network.

Every negative fixture starts from a valid temporary repository, breaks one
thing, and expects one specific error code. Secret-like strings are assembled
at runtime so this file does not trip the scanner it tests.
"""
import hashlib
import json
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools"))
import validate  # noqa: E402

MIT = "MIT License\n\nCopyright (c) 2026 Example Author\n\nPermission is hereby granted, free of charge\n"


def skill_md(name, description="Use when testing. Not for anything else.", extra=""):
    return f"---\nname: {name}\ndescription: {description}\n{extra}---\n\n# {name}\n"


def entry(name, **over):
    data = {"name": name, "path": f"skills/{name}/SKILL.md", "version": "0.1.0-untested",
            "type": "original-adapted", "verification": "not tested", "license": "MIT",
            "author": "Example Author"}
    data.update(over)
    return data


class Fixture(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.write("LICENSE", MIT)
        self.write("skills/alpha/SKILL.md", skill_md("alpha"))
        self.write("skills/beta/SKILL.md", skill_md("beta"))
        self.catalog([entry("alpha"), entry("beta")])
        self.write("README.md", "- [alpha](skills/alpha/SKILL.md) — 0.1.0-untested\n"
                                "- [beta](skills/beta/SKILL.md) — 0.1.0-untested\n")
        self.write("docs/USAGE.md", self.usage("alpha", "beta"))
        self.routing([{"id": "r1", "prompt": "p", "expected_skill": "alpha",
                       "checks": ["c"], "status": "not-run"}])
        digest = hashlib.sha256(skill_md("alpha").encode()).hexdigest()
        self.write("tests/protected-v0.1.0.sha256", f"{digest}  skills/alpha/SKILL.md\n")

    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))

    def catalog(self, skills, **over):
        data = {"schema_version": 1, "license": "MIT", "skills": skills}
        data.update(over)
        self.write("catalog.json", json.dumps(data))

    def routing(self, cases):
        self.write("tests/routing-examples.json", json.dumps({"cases": cases}))

    @staticmethod
    def usage(*names):
        return "".join(f"## {n}\n\n```text\nDo it.\n```\n\n**Expected:** x\n\n**Not when:** y\n\n"
                       for n in names)

    def codes(self):
        return {e.split(":", 1)[0] for e in validate.validate(self.root)}

    def assertCode(self, code):
        self.assertIn(code, self.codes(), validate.validate(self.root))


class Positive(Fixture):
    def test_valid_fixture_has_no_errors(self):
        self.assertEqual(validate.validate(self.root), [])

    def test_crlf_checkout_is_still_valid(self):
        for rel in ("skills/alpha/SKILL.md", "skills/beta/SKILL.md"):
            path = self.root / rel
            path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
        self.assertEqual(validate.validate(self.root), [])

    def test_quoted_description_with_colon_is_valid(self):
        self.write("skills/beta/SKILL.md", skill_md("beta", '"Use when: testing. Not for other work."'))
        self.assertEqual(validate.validate(self.root), [])

    def test_web_links_and_anchors_are_not_resolved(self):
        self.write("docs/x.md", "[a](https://example.com/a) [b](#here) [c](../README.md#x)\n")
        self.assertEqual(validate.validate(self.root), [])

    def test_this_repository_is_valid(self):
        self.assertEqual(validate.validate(REPO), [])


class Negative(Fixture):
    def test_missing_catalog_path(self):
        self.catalog([entry("alpha"), entry("beta", path="skills/beta/NOPE.md")])
        self.assertCode("catalog-path")

    def test_catalog_path_escaping_root(self):
        self.catalog([entry("alpha"), entry("beta", path="../outside/SKILL.md")])
        self.assertCode("catalog-path")

    def test_outside_paths_are_never_read(self):
        with tempfile.TemporaryDirectory() as outside_dir:
            outside = Path(outside_dir) / "outside.md"
            outside.write_text("outside sentinel", encoding="utf-8")
            self.catalog([entry("alpha"), entry("beta", path=outside.as_posix())])
            self.write("tests/protected-v0.1.0.sha256",
                       f"{'0' * 64}  {outside.as_posix()}\n")
            real_read = validate.read
            def guarded_read(path):
                self.assertTrue(path.resolve().is_relative_to(self.root.resolve()))
                return real_read(path)
            with mock.patch.object(validate, "read", side_effect=guarded_read):
                codes = self.codes()
            self.assertIn("catalog-path", codes)
            self.assertIn("protected", codes)

    def test_private_session_link(self):
        self.write("docs/leak.md", "https://claude" + ".ai/code/session_" + "example")
        self.assertCode("privacy")

    def test_linked_file_is_rejected_before_reading(self):
        with tempfile.TemporaryDirectory() as outside_dir:
            outside = Path(outside_dir) / "outside.md"
            outside.write_text("outside sentinel", encoding="utf-8")
            try:
                (self.root / "linked.md").symlink_to(outside)
            except OSError:
                self.skipTest("symlink creation not available")
            with mock.patch.object(validate, "read", side_effect=AssertionError("unexpected read")):
                self.assertCode("link")

    def test_skill_missing_from_catalog(self):
        self.write("skills/gamma/SKILL.md", skill_md("gamma"))
        self.assertCode("catalog-unlisted")

    def test_duplicate_identifier(self):
        self.catalog([entry("alpha"), entry("alpha")])
        self.assertCode("duplicate")

    def test_duplicate_frontmatter_name(self):
        self.write("skills/beta/SKILL.md", skill_md("alpha"))
        self.assertCode("duplicate")

    def test_invalid_json(self):
        self.write("catalog.json", "{")
        self.assertCode("catalog-json")

    def test_frontmatter_cases(self):
        cases = {
            "no frontmatter": "# beta\n",
            "unterminated": "---\nname: beta\ndescription: x\n",
            "no description": "---\nname: beta\n---\n",
            "name mismatch": skill_md("other"),
            "bad name": skill_md("Beta_1"),
            "unquoted colon": skill_md("beta", "Use when: testing"),
            "too long": skill_md("beta", "x" * 1025),
            "grants tools": skill_md("beta", extra="allowed-tools: Bash\n"),
            "repeated key": skill_md("beta", extra="name: beta\n"),
        }
        for label, text in cases.items():
            with self.subTest(label):
                self.write("skills/beta/SKILL.md", text)
                self.assertCode("frontmatter")

    def test_boundary_problems(self):
        for label, description in {"no boundary": "Use when testing.",
                                   "unknown route": "Use when testing. Not for x (use ghost).",
                                   "self route": "Use when testing. Not for x (use beta)."}.items():
            with self.subTest(label):
                self.write("skills/beta/SKILL.md", skill_md("beta", description))
                self.assertCode("boundary")

    def test_executable_content_in_skill(self):
        self.write("skills/beta/install.sh", "echo hi\n")
        self.assertCode("skill-code")

    def test_privacy_markers(self):
        markers = {
            "token": "gh" + "p_" + "a" * 36,
            "api key": "AI" + "za" + "b" * 35,
            "private key": "-----BEGIN " + "PRIVATE KEY-----",
            "windows path": "C:" + "\\Users\\someone\\file",
            "home path": "/ho" + "me/someone/file",
            "drive link": "https://drive.google" + ".com/file/d/abc",
            "chat link": "https://chatgpt" + ".com/c/abc",
            "email": "someone" + "@" + "mail.test",
        }
        for label, text in markers.items():
            with self.subTest(label):
                self.write("docs/leak.md", text + "\n")
                self.assertCode("privacy")

    def test_broken_relative_link(self):
        self.write("docs/x.md", "[a](missing.md)\n")
        self.assertCode("link")

    def test_link_escaping_root(self):
        self.write("docs/x.md", "[a](../../etc)\n")
        self.assertCode("link")

    def test_license_problems(self):
        cases = {
            "file": lambda: self.write("LICENSE", "All rights reserved\n"),
            "top": lambda: self.catalog([entry("alpha"), entry("beta")], license=""),
            "entry": lambda: self.catalog([entry("alpha"), entry("beta", license="TBD")]),
            "author": lambda: self.catalog([entry("alpha"), entry("beta", author="")]),
        }
        for label, breaker in cases.items():
            with self.subTest(label):
                self.setUp()
                breaker()
                self.assertCode("license")

    def test_untested_adaptation_cannot_claim_1_0(self):
        self.catalog([entry("alpha"), entry("beta", version="1.0.0-public")])
        self.assertCode("version")

    def test_readme_version_drift(self):
        self.catalog([entry("alpha"), entry("beta", version="0.2.0")])
        self.assertCode("readme")

    def test_usage_guide_gaps(self):
        for label, text in {"missing skill": self.usage("alpha"),
                            "missing not-when": self.usage("alpha", "beta").replace("**Not when:** y", ""),
                            "unknown skill": self.usage("alpha", "beta", "ghost")}.items():
            with self.subTest(label):
                self.write("docs/USAGE.md", text)
                self.assertCode("usage")

    def test_routing_problems(self):
        good = {"id": "r1", "prompt": "p", "expected_skill": None, "checks": ["c"], "status": "not-run"}
        for label, cases in {"unknown route": [dict(good, expected_skill="ghost")],
                             "no checks": [dict(good, checks=[])],
                             "claims a run": [dict(good, status="passed")],
                             "duplicate id": [good, good]}.items():
            with self.subTest(label):
                self.routing(cases)
                self.assertCode("routing")

    def test_protected_file_changed(self):
        self.write("skills/alpha/SKILL.md", skill_md("alpha") + "edit\n")
        self.assertCode("protected")


if __name__ == "__main__":
    unittest.main()
