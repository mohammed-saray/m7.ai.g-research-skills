"""Offline M7 hub: list, show, and verify pinned Git modules. Never executes a module."""
import argparse
import configparser
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "modules/sources/"
OWNER = "https://github.com/mohammed-saray/"
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
SHA = re.compile(r"[0-9a-f]{40}")

def load_registry(root):
    return json.loads((root / "modules/registry.json").read_text(encoding="utf-8"))

def read_config(text):
    cfg = configparser.ConfigParser(interpolation=None, strict=True)
    cfg.read_string(text)
    return {s: dict(cfg[s]) for s in cfg.sections()}

def parse_index(text):
    result = {}
    for record in filter(None, text.split("\0")):
        meta, path = record.split("\t", 1)
        mode, sha, stage = meta.split()
        if path in result or stage != "0":
            raise ValueError("duplicate or unmerged index entry")
        result[path] = (mode, sha)
    return result

def verify_registry(registry, config, index):
    errors = []
    expected, sections, ids, native = {}, {}, set(), set()
    if registry.get("schema_version") != 1 or registry.get("license") != "MIT":
        errors.append("invalid registry schema/license")
    for m in registry.get("modules", []):
        name = m.get("id", "")
        if not ID.fullmatch(name) or name in ids:
            errors.append("invalid or duplicate module id")
            continue
        ids.add(name)
        path = PREFIX + name
        url = OWNER + name + ".git"
        sha = m.get("commit", "")
        if m.get("path") != path or m.get("source") != url or not SHA.fullmatch(sha):
            errors.append(f"{name}: invalid source, pointer or path")
        if m.get("license") != "MIT" or not m.get("purpose") or not m.get("constraints"):
            errors.append(f"{name}: missing attribution or instructions")
        for skill in m.get("native_skills", []):
            parts = skill.split("/")
            if len(parts) != 3 or parts[0] != "skills" or not ID.fullmatch(parts[1]) or parts[2] != "SKILL.md":
                errors.append(f"{name}: invalid native skill path")
            elif parts[1] in native:
                errors.append(f"{name}: duplicate native skill")
            else:
                native.add(parts[1])
        sections[f'submodule "{name}"'] = {"path": path, "url": url}
        expected[path] = ("160000", sha)
    if not ids:
        errors.append("registry is empty")
    if config != sections:
        errors.append("gitmodules differs from registry or has extra options")
    if index != expected:
        errors.append("git index differs from pinned registry")
    return errors

def git(root, *args):
    proc = subprocess.run(["git", "-C", str(root), *args], capture_output=True,
                          encoding="utf-8", errors="replace", timeout=20, check=False)
    if proc.returncode:
        raise ValueError("git check failed; use a normal Git clone")
    return proc.stdout

def verify(root, registry):
    config = read_config((root / ".gitmodules").read_text(encoding="utf-8"))
    index = parse_index(git(root, "ls-files", "--stage", "-z", "--", "modules/sources"))
    errors = verify_registry(registry, config, index)
    if errors:
        return errors, []
    states = []
    hub_native = {p.parent.name for p in (root / "skills").glob("*/SKILL.md")}
    for m in registry["modules"]:
        path = root / m["path"]
        if not path.resolve().is_relative_to(root.resolve()) or path.is_symlink():
            errors.append(f"{m['id']}: linked or outside workspace")
            continue
        for skill in m["native_skills"]:
            if skill.split("/")[1] in hub_native:
                errors.append(f"{m['id']}: duplicates an existing hub skill")
        if not (path / ".git").is_file():
            states.append((m["id"], "not initialized; pin verified"))
            continue
        if git(path, "rev-parse", "HEAD").strip() != m["commit"]:
            errors.append(f"{m['id']}: checkout does not match pin")
            continue
        if not (path / "LICENSE").is_file() or not (path / "LICENSE").read_text(encoding="utf-8").startswith("MIT License"):
            errors.append(f"{m['id']}: checked-out MIT license missing")
        for skill in m["native_skills"]:
            skill_file = path / skill
            if not skill_file.resolve().is_relative_to(path.resolve()) or not skill_file.is_file():
                errors.append(f"{m['id']}: native skill file missing or unsafe")
        states.append((m["id"], "checkout verified"))
    return errors, states

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("list")
    show = sub.add_parser("show")
    show.add_argument("id")
    sub.add_parser("verify")
    args = parser.parse_args(argv)
    try:
        registry = load_registry(ROOT)
        if args.action == "list":
            for m in registry["modules"]:
                print(f"{m['id']} | {m['category']} | {m['purpose']}")
        elif args.action == "show":
            m = next((m for m in registry["modules"] if m["id"] == args.id), None)
            if not m:
                print("Unknown module", file=sys.stderr)
                return 1
            print(json.dumps(m, indent=2, ensure_ascii=False))
        else:
            errors, states = verify(ROOT, registry)
            for name, state in states:
                print(f"{name}: {state}")
            if errors:
                print("\n".join(errors), file=sys.stderr)
                return 1
            print(f"OK: {len(registry['modules'])} pins; no module commands executed")
        return 0
    except (OSError, ValueError, KeyError, TypeError, configparser.Error, subprocess.TimeoutExpired):
        print("Hub verification failed: check registry, configuration and Git checkout", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
