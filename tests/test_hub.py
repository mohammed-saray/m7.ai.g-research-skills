"""Offline tests for the module registry; no module execution or network."""
import contextlib
import copy
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import hub

class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.registry = hub.load_registry(ROOT)
        self.cfg = hub.read_config((ROOT / ".gitmodules").read_text(encoding="utf-8"))
        self.index = {m["path"]: ("160000", m["commit"]) for m in self.registry["modules"]}

    def check(self):
        return hub.verify_registry(self.registry, self.cfg, self.index)

    def test_valid_registry(self):
        self.assertEqual(self.check(), [])

    def test_pin_mismatch(self):
        self.index[next(iter(self.index))] = ("160000", "0" * 40)
        self.assertIn("git index differs from pinned registry", self.check())

    def test_extra_gitmodules_option(self):
        self.cfg[next(iter(self.cfg))]["update"] = "!unsafe"
        self.assertIn("gitmodules differs from registry or has extra options", self.check())

    def test_external_source_and_path(self):
        self.registry["modules"][0]["source"] = "https://example.test/other.git"
        self.registry["modules"][0]["path"] = "../other"
        self.assertTrue(self.check())

    def test_duplicate_id(self):
        self.registry["modules"].append(copy.deepcopy(self.registry["modules"][0]))
        self.assertIn("invalid or duplicate module id", self.check())

    def test_vendor_file_rejected(self):
        self.index["modules/sources/untracked-copy.txt"] = ("100644", "0" * 40)
        self.assertIn("git index differs from pinned registry", self.check())

    def test_bad_native_path(self):
        self.registry["modules"][0]["native_skills"] = ["../SKILL.md"]
        self.assertTrue(self.check())

    def test_parse_gitlink(self):
        self.assertEqual(hub.parse_index("160000 " + "a" * 40 + " 0\tmodules/sources/example\0"), {"modules/sources/example": ("160000", "a" * 40)})

MODULE_IDS = {
    "ai-handoff", "reelvet", "codex-desktop-bridge", "context-diet", "burnrate",
    "ai-error-decoder", "ratelimit-retry", "chat-export-md", "mcp-token-audit",
    "logslim", "chunkwise", "ai-prompt-engineering-hub", "claude-first-ai-command-center",
}
NATIVE_SKILLS = {"ai-handoff", "reelvet", "codex-desktop-bridge", "plugin-skill-advisor"}
PIN_ONLY = "not initialized; pin only (source not verified)"
VERIFIED = "checkout verified"


def blob(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def link_or_skip(case, link, target):
    try:
        link.symlink_to(target, target_is_directory=Path(target).is_dir())
    except (OSError, NotImplementedError):
        case.skipTest("symlink creation is not permitted here")


class InventoryTests(unittest.TestCase):
    def test_thirteen_modules_and_four_native_skills(self):
        modules = hub.load_registry(ROOT)["modules"]
        self.assertEqual({m["id"] for m in modules}, MODULE_IDS)
        self.assertEqual(len(modules), 13)
        native = [s.split("/")[1] for m in modules for s in m["native_skills"]]
        self.assertEqual(sorted(native), sorted(NATIVE_SKILLS))


class GitmodulesTests(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT / ".gitmodules").read_text(encoding="utf-8")

    def rejected(self, old, new):
        with self.assertRaises(ValueError):
            hub.read_config(self.text.replace(old, new, 1))

    def test_real_file_and_crlf(self):
        self.assertEqual(len(hub.read_config(self.text)), 13)
        self.assertEqual(hub.read_config(self.text.replace("\n", "\r\n")), hub.read_config(self.text))

    def test_inline_option_on_header(self):
        head = '[submodule "ai-handoff"]'
        self.rejected(head, head + " ignore = all")
        self.rejected(head, head + " # note")

    def test_other_lines(self):
        head = '[submodule "ai-handoff"]\n'
        for extra in ("\tignore = all\n", "\tpath = modules/sources/ai-handoff\n", "# note\n",
                      "[core]\n", "[include]\n", "\tURL = x\n", "\turl = a b\n", "\turl = x\\\n",
                      "\r\tignore = all\n"):
            with self.subTest(extra=extra):
                self.rejected(head, head + extra)
        self.rejected(head, "\turl = x\n" + head)
        with self.assertRaises(ValueError):
            hub.read_config(self.text + head)


class MalformedRegistryTests(unittest.TestCase):
    def cases(self):
        good = hub.load_registry(ROOT)

        def module(**over):
            data = copy.deepcopy(good)
            data["modules"][0].update(over)
            return data

        missing = copy.deepcopy(good)
        del missing["modules"][0]["native_skills"]
        return [[], "x", None, {}, dict(good, modules=None), dict(good, modules={}),
                dict(good, modules=["x"]), dict(good, schema_version=True), module(id=1),
                module(commit=None), module(native_skills=[1]), module(native_skills="skills"),
                module(purpose=["x"]), module(category=None), module(constraints=1), missing]

    def test_every_action_fails_cleanly(self):
        for index, data in enumerate(self.cases()):
            for args in (["list"], ["show", "ai-handoff"], ["verify"]):
                with self.subTest(case=index, action=args[0]):
                    err = io.StringIO()
                    with mock.patch.object(hub, "load_registry", return_value=data), \
                            contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
                        self.assertEqual(hub.main(args), 1)
                    self.assertTrue(err.getvalue().strip())


class VerifyFixture(unittest.TestCase):
    """Runs the real verify() on a temporary tree. Git itself is simulated."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / "hub"
        self.outside = Path(tmp.name).resolve() / "outside"
        self.outside.mkdir()
        self.registry = hub.load_registry(ROOT)
        write(self.root / ".gitmodules", (ROOT / ".gitmodules").read_bytes())
        write(self.root / "modules/registry.json", json.dumps(self.registry).encode())
        write(self.root / "skills/existing/SKILL.md", b"x")
        for m in self.registry["modules"]:
            (self.root / m["path"]).mkdir(parents=True)
        self.hub_index = {m["path"]: ("160000", m["commit"]) for m in self.registry["modules"]}
        self.sim = {}
        patcher = mock.patch.object(hub, "git", self.fake_git)
        patcher.start()
        self.addCleanup(patcher.stop)

    def fake_git(self, where, *args):
        where = Path(where)
        if where == self.root:
            if args[0] == "ls-files":
                return "".join(f"{m} {s} 0\t{p}\0" for p, (m, s) in self.hub_index.items())
            return ".git\n"
        state = self.sim[where.name]
        if state.get("broken"):
            raise ValueError("git check failed")
        if "--show-toplevel" in args:
            return f"{state['toplevel']}\n"
        if "--absolute-git-dir" in args:
            return f"{state['gitdir']}\n"
        if "HEAD" in args:
            return state["head"] + "\n"
        if args[0] == "ls-files":
            return "".join(f"{m} {s} 0\t{p}\0" for p, (m, s) in state["index"].items())
        return "".join(f"{m} {'commit' if m == '160000' else 'blob'} {s}\t{p}\0"
                       for p, (m, s) in state["tree"].items())

    def checkout(self, name="ai-handoff", clone=False, files=None, **over):
        module = next(m for m in self.registry["modules"] if m["id"] == name)
        path = self.root / module["path"]
        if files is None:
            files = {"LICENSE": b"MIT License\nauthor\n", "data.bin": b"\0\n"}
            files.update({skill: b"# skill\n" for skill in module["native_skills"]})
        for rel, data in files.items():
            write(path / rel, data)
        if clone:
            gitdir = path / ".git"
            gitdir.mkdir()
        else:
            gitdir = self.root / ".git/modules" / name
            write(path / ".git", f"gitdir: ../../../.git/modules/{name}\n".encode())
        gitdir.mkdir(parents=True, exist_ok=True)
        tree = {rel: ("100644", blob(data)) for rel, data in files.items()}
        self.sim[name] = {"toplevel": path, "gitdir": gitdir, "head": module["commit"],
                          "tree": tree, "index": dict(tree)}
        self.sim[name].update(over)
        return path

    def run_verify(self):
        errors, states = hub.verify(self.root, self.registry)
        return errors, dict(states)

    def assert_rejected(self, fragment, name="ai-handoff"):
        errors, states = self.run_verify()
        self.assertTrue(any(name in e and fragment in e for e in errors), errors)
        self.assertNotEqual(states.get(name), VERIFIED)
        self.assertNotEqual(states.get(name), PIN_ONLY)


class VerifyStateTests(VerifyFixture):
    def test_empty_and_missing_dirs_are_pin_only(self):
        (self.root / "modules/sources/reelvet").rmdir()
        errors, states = self.run_verify()
        self.assertEqual(errors, [])
        self.assertEqual(set(states), MODULE_IDS)
        self.assertEqual(set(states.values()), {PIN_ONLY})

    def test_submodule_and_normal_clone_checkouts(self):
        self.checkout("ai-handoff")
        self.checkout("codex-desktop-bridge", clone=True)
        errors, states = self.run_verify()
        self.assertEqual(errors, [])
        self.assertEqual(states["ai-handoff"], VERIFIED)
        self.assertEqual(states["codex-desktop-bridge"], VERIFIED)

    def test_content_without_git(self):
        write(self.root / "modules/sources/ai-handoff/skills/ai-handoff/SKILL.md", b"planted")
        self.assert_rejected("without a Git checkout")

    def test_module_path_is_a_file(self):
        path = self.root / "modules/sources/ai-handoff"
        path.rmdir()
        path.write_bytes(b"x")
        self.assert_rejected("without a Git checkout")

    def test_invalid_marker(self):
        self.checkout(broken=True)
        self.assert_rejected("invalid Git checkout")

    def test_malformed_gitdir_file(self):
        path = self.checkout()
        (path / ".git").write_bytes(b"not a marker\n")
        self.assert_rejected("invalid Git checkout")

    def test_wrong_root(self):
        self.checkout(toplevel=self.root)
        self.assert_rejected("not the checkout root")

    def test_git_directory_outside_workspace(self):
        self.checkout(gitdir=self.outside)
        self.assert_rejected("Git directory is outside")

    def test_wrong_head_in_normal_clone(self):
        self.checkout(clone=True, head="0" * 40)
        self.assert_rejected("does not match pin")

    def test_modified_tracked_file(self):
        path = self.checkout()
        (path / "skills/ai-handoff/SKILL.md").write_bytes(b"tampered")
        self.assert_rejected("modified")

    def test_missing_tracked_file(self):
        path = self.checkout()
        (path / "data.bin").unlink()
        self.assert_rejected("missing")

    def test_staged_change(self):
        self.checkout()
        self.sim["ai-handoff"]["index"]["new.md"] = ("100644", blob(b"new"))
        self.assert_rejected("staged")

    def test_untracked_or_ignored_content(self):
        for rel in ("notes.md", "__pycache__/x.pyc", "nested/.git/config"):
            with self.subTest(rel=rel):
                self.setUp()
                write(self.checkout() / rel, b"x")
                self.assert_rejected("unexpected content")

    def test_line_endings_only(self):
        path = self.checkout()
        (path / "LICENSE").write_bytes(b"MIT License\r\nauthor\r\n")
        errors, states = self.run_verify()
        self.assertEqual((errors, states["ai-handoff"]), ([], VERIFIED))
        (path / "data.bin").write_bytes(b"\0\r\n")
        self.assert_rejected("modified")

    def test_tracked_symlink_is_rejected(self):
        self.checkout()
        for key in ("tree", "index"):
            self.sim["ai-handoff"][key]["data.bin"] = ("120000", blob(b"\0\n"))
        self.assert_rejected("tracked link")

    def test_nested_submodule_must_stay_empty(self):
        path = self.checkout()
        for key in ("tree", "index"):
            self.sim["ai-handoff"][key]["dep"] = ("160000", "1" * 40)
        (path / "dep").mkdir()
        self.assertEqual(self.run_verify()[0], [])
        write(path / "dep/x", b"x")
        self.assert_rejected("unexpected content")

    def test_license_and_skill_must_be_tracked(self):
        self.checkout(files={"LICENSE": b"other", "skills/ai-handoff/SKILL.md": b"x"})
        self.assert_rejected("MIT license")
        self.setUp()
        self.checkout(files={"LICENSE": b"MIT License\n"})
        self.assert_rejected("native skill")

    def test_duplicate_of_hub_skill(self):
        write(self.root / "skills/reelvet/SKILL.md", b"x")
        self.assertIn("reelvet: duplicates an existing hub skill", self.run_verify()[0])


class VerifyLayoutTests(VerifyFixture):
    def test_unexpected_source_entries(self):
        (self.root / "modules/sources/empty-extra").mkdir()
        self.assertEqual(self.run_verify()[0], [])
        write(self.root / "modules/sources/planted/SKILL.md", b"x")
        write(self.root / "modules/sources/stray.md", b"x")
        errors = self.run_verify()[0]
        self.assertTrue(any("planted" in e for e in errors), errors)
        self.assertTrue(any("stray.md" in e for e in errors), errors)

    def test_index_must_hold_exactly_the_expected_gitlinks(self):
        self.hub_index["elsewhere/dep"] = ("160000", "1" * 40)
        self.assertIn("git index differs from pinned registry", self.run_verify()[0])
        del self.hub_index["elsewhere/dep"]
        del self.hub_index["modules/sources/reelvet"]
        self.assertIn("git index differs from pinned registry", self.run_verify()[0])

    def test_linked_module_dir_inside_and_outside(self):
        inside = self.root / "other"
        inside.mkdir()
        for target in (inside, self.outside):
            with self.subTest(target=target.name):
                path = self.root / "modules/sources/ai-handoff"
                if path.is_symlink():
                    path.unlink()
                elif path.exists():
                    path.rmdir()
                link_or_skip(self, path, target)
                self.assert_rejected("linked or outside")

    def test_linked_ancestor(self):
        (self.root / "modules/sources").rename(self.root / "moved")
        link_or_skip(self, self.root / "modules/sources", self.root / "moved")
        self.assertTrue(any("linked or outside" in e for e in self.run_verify()[0]))

    def test_linked_config_file(self):
        (self.outside / "gm").write_bytes((self.root / ".gitmodules").read_bytes())
        (self.root / ".gitmodules").unlink()
        link_or_skip(self, self.root / ".gitmodules", self.outside / "gm")
        self.assertTrue(any("linked or outside" in e for e in self.run_verify()[0]))

    def test_linked_file_inside_checkout(self):
        path = self.checkout()
        (path / "data.bin").unlink()
        link_or_skip(self, path / "data.bin", path / "LICENSE")
        self.assert_rejected("linked")

    def test_simulated_junction(self):
        # Simulated only: no real Windows junction is created by this test.
        target = self.root / "modules/sources"
        with mock.patch.object(Path, "is_junction", lambda p: p == target, create=True):
            self.assertTrue(any("linked or outside" in e for e in self.run_verify()[0]))


class GitInvocationTests(unittest.TestCase):
    def test_hardened_command_and_environment(self):
        done = subprocess.CompletedProcess([], 0, stdout="ok")
        dirty = {"GIT_DIR": "x", "GIT_WORK_TREE": "x", "GIT_INDEX_FILE": "x"}
        with mock.patch.dict(os.environ, dirty), \
                mock.patch.object(hub.subprocess, "run", return_value=done) as run:
            hub.git(ROOT, "ls-files")
        command, env = run.call_args.args[0], run.call_args.kwargs["env"]
        self.assertIn("core.fsmonitor=false", command)
        self.assertIn("--no-replace-objects", command)
        self.assertFalse(set(dirty) & set(env))
        self.assertEqual(env["GIT_NO_LAZY_FETCH"], "1")


@unittest.skipUnless(shutil.which("git"), "git is not available")
class RealGitTests(unittest.TestCase):
    """Real git on a throwaway local repository; no network, no upstream source."""

    def git(self, where, *args):
        return subprocess.run(["git", "-C", str(where), "-c", "user.name=t", "-c", "user.email=t@invalid",
                               "-c", "commit.gpgsign=false", "-c", "core.autocrlf=false", *args],
                              capture_output=True, text=True, check=True).stdout.strip()

    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.path = self.root / "modules/sources/demo"
        write(self.path / "LICENSE", b"MIT License\n")
        write(self.path / "skills/demo/SKILL.md", b"# demo\n")
        write(self.path / ".gitignore", b"*.pyc\n")
        self.git(self.root, "init", "-q")
        self.git(self.path, "init", "-q")
        self.git(self.path, "add", "-A")
        self.git(self.path, "commit", "-q", "-m", "fixture")
        sha = self.git(self.path, "rev-parse", "HEAD")
        url = hub.OWNER + "demo.git"
        self.registry = {"schema_version": 1, "license": "MIT", "modules": [{
            "id": "demo", "category": "c", "purpose": "p", "constraints": "c", "license": "MIT",
            "commit": sha, "source": url, "path": "modules/sources/demo",
            "native_skills": ["skills/demo/SKILL.md"]}]}
        write(self.root / ".gitmodules",
              f'[submodule "demo"]\n\tpath = modules/sources/demo\n\turl = {url}\n'.encode())
        self.git(self.root, "update-index", "--add", "--cacheinfo", f"160000,{sha},modules/sources/demo")

    def errors(self):
        return hub.verify(self.root, self.registry)[0]

    def test_clean_then_hidden_modification(self):
        self.assertEqual(hub.verify(self.root, self.registry), ([], [("demo", VERIFIED)]))
        self.git(self.path, "update-index", "--assume-unchanged", "skills/demo/SKILL.md")
        (self.path / "skills/demo/SKILL.md").write_bytes(b"tampered\n")
        self.assertEqual(self.git(self.path, "status", "--porcelain"), "")
        self.assertTrue(self.errors())

    def test_ignored_file(self):
        write(self.path / "x.pyc", b"x")
        self.assertTrue(any("unexpected content" in e for e in self.errors()))

    def test_empty_git_directory_is_not_a_checkout(self):
        other = self.root / "modules/sources/demo"
        os.rename(other / ".git", self.root / "saved-git")
        (other / ".git").mkdir()
        self.assertTrue(self.errors())


if __name__ == "__main__":
    unittest.main()
