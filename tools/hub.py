"""Offline M7 hub: list, show, and verify pinned Git modules. Never executes a module."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "modules/sources/"
OWNER = "https://github.com/mohammed-saray/"
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
SHA = re.compile(r"[0-9a-f]{40}")
HEADER = re.compile(r'\[(submodule "[a-z0-9]+(?:-[a-z0-9]+)*")\]')
OPTION = re.compile(r'[ \t]+(path|url) = ([^\s#;"\\]+)')
FILE_MODES = ("100644", "100755")
# These would redirect git away from the directory named with -C.
GIT_REDIRECTS = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR",
                 "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_NAMESPACE")

def load_registry(root):
    return json.loads((root / "modules/registry.json").read_text(encoding="utf-8"))

def read_config(text):
    """Accept only section headers and path/url lines, so git and this tool cannot disagree."""
    config, section = {}, None
    for line in text.replace("\r\n", "\n").split("\n"):
        if not line:
            continue
        header, option = HEADER.fullmatch(line), OPTION.fullmatch(line)
        if header and header[1] not in config:
            section = config[header[1]] = {}
        elif option and section is not None and option[1] not in section:
            section[option[1]] = option[2]
        else:
            raise ValueError("unexpected .gitmodules line")
    return config

def parse_index(text):
    result = {}
    for record in filter(None, text.split("\0")):
        meta, path = record.split("\t", 1)
        mode, sha, stage = meta.split()
        if path in result or stage != "0":
            raise ValueError("duplicate or unmerged index entry")
        result[path] = (mode, sha)
    return result

def schema_errors(registry):
    """Check types before any field is used, so bad data gives a message, not a traceback."""
    if not isinstance(registry, dict) or not isinstance(registry.get("modules"), list):
        return ["malformed registry: expected an object with a modules list"]
    text = ("id", "category", "source", "commit", "path", "license", "purpose", "constraints")
    for number, m in enumerate(registry["modules"]):
        if (not isinstance(m, dict) or not all(isinstance(m.get(k), str) and m[k] for k in text)
                or not isinstance(m.get("native_skills"), list)
                or not all(isinstance(s, str) for s in m["native_skills"])):
            return [f"malformed registry: module entry {number}"]
    version = registry.get("schema_version")
    if type(version) is not int or version != 1 or registry.get("license") != "MIT":
        return ["invalid registry schema/license"]
    return []

def verify_registry(registry, config, index):
    errors = schema_errors(registry)
    if errors:
        return errors
    expected, sections, ids, native = {}, {}, set(), set()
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
    env = {k: v for k, v in os.environ.items() if k not in GIT_REDIRECTS}
    env.update(GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0")
    proc = subprocess.run(["git", "--no-replace-objects", "-c", "core.fsmonitor=false", "-C", str(root), *args],
                          capture_output=True, encoding="utf-8", errors="replace", timeout=20, check=False,
                          env=env)
    if proc.returncode:
        raise ValueError("git check failed; use a normal Git clone")
    return proc.stdout

def parse_tree(text):
    result = {}
    for record in filter(None, text.split("\0")):
        meta, path = record.split("\t", 1)
        mode, _, sha = meta.split()
        result[path] = (mode, sha)
    return result

def is_link(path):
    if path.is_symlink() or getattr(path, "is_junction", lambda: False)():
        return True
    try:  # Windows junction before Python 3.12
        return getattr(os.lstat(path), "st_reparse_tag", 0) == 0xA0000003
    except OSError:
        return False

def linked(root, path):
    """True if any component below root is a link or junction, or path resolves elsewhere."""
    current = root
    for part in path.relative_to(root).parts:
        current = current / part
        if is_link(current):
            return True
    return path.resolve() != root / path.relative_to(root)

def blob_matches(data, sha):
    def digest(content):
        return hashlib.sha1(b"blob %d\0" % len(content) + content).hexdigest()
    # Text checked out with CRLF (core.autocrlf on Windows) differs only in line endings.
    return digest(data) == sha or (b"\0" not in data and digest(data.replace(b"\r\n", b"\n")) == sha)

def fail(error):
    raise error

def compare_worktree(path, tree):
    """Compare files on disk with the pinned tree without git filters or index flags."""
    if any(mode not in (*FILE_MODES, "160000") for mode, _ in tree.values()):
        return "tracked link or unsupported entry"
    files = {rel for rel, (mode, _) in tree.items() if mode in FILE_MODES}
    nested = {rel for rel, (mode, _) in tree.items() if mode == "160000"}
    seen = set()
    for directory, dirs, names in os.walk(path, onerror=fail):
        here = Path(directory)
        for name in [*dirs, *names]:
            child = here / name
            rel = child.relative_to(path).as_posix()
            if rel == ".git":
                if name in dirs:
                    dirs.remove(name)
                continue
            if is_link(child):
                return f"linked content {rel!r}"
            if name in dirs:
                if rel in nested:
                    if any(child.iterdir()):
                        return f"unexpected content in nested submodule {rel!r}"
                    dirs.remove(name)
                continue
            if rel not in files or not child.is_file():
                return f"unexpected content {rel!r}"
            if not blob_matches(child.read_bytes(), tree[rel][1]):
                return f"modified file {rel!r}"
            seen.add(rel)
    if files - seen:
        return f"missing tracked file {min(files - seen)!r}"
    return None

def inspect_checkout(root, path, commit):
    """Return (pinned tree, problem) for a module directory that has a .git entry."""
    marker = path / ".git"
    if is_link(marker):
        return {}, "linked or outside workspace"
    if marker.is_file() and not re.fullmatch(rb"gitdir: [^\r\n]+\r?\n?", marker.read_bytes()):
        return {}, "invalid Git checkout"

    def ask(where, *args):
        return git(where, "rev-parse", *args).rstrip("\n")

    if not os.path.samefile(ask(path, "--show-toplevel"), path):
        return {}, "directory is not the checkout root"
    gitdir = Path(ask(path, "--absolute-git-dir")).resolve()
    common = (root / ask(root, "--git-common-dir")).resolve()
    if not (gitdir.is_relative_to(path) or gitdir.is_relative_to(common)):
        return {}, "Git directory is outside the workspace"
    if ask(path, "--verify", "HEAD") != commit:
        return {}, "checkout does not match pin"
    tree = parse_tree(git(path, "ls-tree", "-r", "-z", "--full-tree", commit))
    if parse_index(git(path, "ls-files", "--stage", "-z")) != tree:
        return {}, "staged changes differ from pin"
    return tree, compare_worktree(path, tree)

def verify(root, registry):
    errors = schema_errors(registry)
    if errors:
        return errors, []
    root = root.resolve()
    for rel in (".gitmodules", "modules/registry.json"):
        if linked(root, root / rel):
            return [f"{rel}: linked or outside workspace"], []
    config = read_config((root / ".gitmodules").read_bytes().decode("utf-8"))
    index = {path: entry for path, entry in parse_index(git(root, "ls-files", "--stage", "-z")).items()
             if entry[0] == "160000" or path == "modules" or path.startswith("modules/sources")}
    errors = verify_registry(registry, config, index)
    if errors:
        return errors, []
    states = []
    ids = {m["id"] for m in registry["modules"]}
    sources = root / PREFIX
    if sources.is_dir() and not linked(root, sources):
        for entry in sorted(sources.iterdir()):
            if entry.name not in ids and (is_link(entry) or not entry.is_dir() or any(entry.iterdir())):
                errors.append(f"unexpected source entry {entry.name!r}")
    hub_native = {p.parent.name for p in (root / "skills").glob("*/SKILL.md")}
    for m in registry["modules"]:
        name, path = m["id"], root / m["path"]
        if linked(root, path):
            errors.append(f"{name}: linked or outside workspace")
            continue
        for skill in m["native_skills"]:
            if skill.split("/")[1] in hub_native:
                errors.append(f"{name}: duplicates an existing hub skill")
        if not os.path.lexists(path / ".git"):
            if path.exists() and (not path.is_dir() or any(path.iterdir())):
                errors.append(f"{name}: unverified content without a Git checkout")
            else:
                states.append((name, "not initialized; pin only (source not verified)"))
            continue
        try:
            tree, problem = inspect_checkout(root, path, m["commit"])
        except (OSError, ValueError, subprocess.TimeoutExpired):
            tree, problem = {}, "invalid Git checkout"
        if problem:
            errors.append(f"{name}: {problem}")
            continue
        # Content is read only after the whole checkout matched the pin.
        problems = []
        if "LICENSE" not in tree or not (path / "LICENSE").read_bytes().startswith(b"MIT License"):
            problems.append(f"{name}: checked-out MIT license missing")
        if any(skill not in tree for skill in m["native_skills"]):
            problems.append(f"{name}: native skill file missing or unsafe")
        errors += problems
        if not problems:
            states.append((name, "checkout verified"))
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
        errors = schema_errors(registry)
        if errors:
            print("\n".join(errors), file=sys.stderr)
            return 1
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
            verified = sum(state == "checkout verified" for _, state in states)
            print(f"OK: {len(registry['modules'])} pins ({verified} checkouts verified, "
                  f"{len(states) - verified} pin-only); no module commands executed")
        return 0
    except (OSError, ValueError, KeyError, TypeError, RecursionError, subprocess.TimeoutExpired):
        print("Hub verification failed: check registry, configuration and Git checkout", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
