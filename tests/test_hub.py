"""Offline tests for the module registry; no module execution or network."""
import copy
import sys
import unittest
from pathlib import Path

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

if __name__ == "__main__":
    unittest.main()
