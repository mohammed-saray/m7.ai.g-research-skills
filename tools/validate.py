#!/usr/bin/env python3
"""Read-only static validator for this skill library. Opt-in, no network.

Usage:  python -I -B tools/validate.py [repository-root]
Exit 0 when clean, 1 when there are findings ("code: detail" per line).

It checks files. It does not install skills, run skill content, call a model
or prove that any platform activates a skill. The privacy scan matches a few
common markers only; it does not replace a human review.
"""
import hashlib
import json
import os
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "__pycache__", ".superpowers"}
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
VERSION = re.compile(r"(\d+)\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?")
FRONTMATTER_KEYS = {"name", "description", "license", "compatibility", "metadata"}
LINK = re.compile(r"\[[^\]]*\]\(\s*<?([^)\s>]+)>?[^)]*\)")
PRIVACY = {
    "access token": r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,}|sk-[A-Za-z0-9_-]{20,}"
                    r"|AIza[A-Za-z0-9_-]{30,}|AKIA[A-Z0-9]{16}|xox[baprs]-[A-Za-z0-9-]{10,})",
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "machine path": r"(?:\b[A-Za-z]:\\Users\\|(?<![\w.])/(?:home|Users)/)[\w.-]+",
    "private link": r"(?:drive|docs)\.google\.com/[\w/]*(?:d|folders)/|chatgpt\.com/(?:c|share)/"
                    r"|claude\.ai/(?:chat|share|code/session_|messages\?task=)|gemini\.google\.com/(?:u/\d+/)?(?:app|share)/",
    "email address": r"\b[\w.+-]+@[\w-]+\.[A-Za-z]{2,}\b",
}


def read(path):
    return path.read_bytes().decode("utf-8-sig").replace("\r\n", "\n")


def is_link(path):
    return path.is_symlink() or getattr(path, "is_junction", lambda: False)()


def repo_files(root):
    # Do not traverse directory symlinks or Windows junctions.
    found = []
    for directory, dirs, files in os.walk(root, followlinks=False):
        parent = Path(directory)
        for name in dirs[:]:
            child = parent / name
            if child == root / "modules/sources" and not is_link(child):
                # Source trees are separately pinned and checked by tools/hub.py.
                dirs.remove(name)
                continue
            if name in SKIP_DIRS or is_link(child):
                dirs.remove(name)
                if name not in SKIP_DIRS:
                    found.append(child)
        found.extend(parent / name for name in files if name not in SKIP_DIRS)
    return sorted(found)


def inside(root, path):
    return path.resolve().is_relative_to(root.resolve())


def frontmatter(text):
    """Parse the flat `key: value` subset of YAML used here; return (fields, problems)."""
    lines = text.split("\n")
    if lines[0] != "---" or "---" not in lines[1:]:
        return {}, ["missing or unterminated block"]
    fields, problems = {}, []
    for line in lines[1:lines.index("---", 1)]:
        key, colon, value = line.partition(":")
        value = value.strip()
        if not colon or not re.fullmatch(r"[a-z][a-z-]*", key):
            problems.append(f"unsupported line {line!r}")
            continue
        if key in fields:
            problems.append(f"repeated key {key}")
        if key not in FRONTMATTER_KEYS:
            problems.append(f"key {key} is not allowed (skills must not grant tools or add hooks)")
        if value[:1] in ("'", '"'):
            if len(value) < 2 or value[-1] != value[0]:
                problems.append(f"unbalanced quote in {key}")
            value = value[1:-1]
        elif ": " in value or " #" in value or value.endswith(":"):
            problems.append(f"{key} needs quotes: unquoted ': ' or ' #' is not safe YAML")
        fields[key] = value
    return fields, problems


def check_skills(root, errors):
    names = {}
    for path in sorted(root.glob("skills/*/SKILL.md")):
        rel = path.relative_to(root).as_posix()
        fields, problems = frontmatter(read(path))
        name, description = fields.get("name", ""), fields.get("description", "")
        if not NAME.fullmatch(name) or len(name) > 64:
            problems.append("name must be 1-64 lowercase letters, digits and single hyphens")
        elif name != path.parent.name:
            problems.append(f"name {name} does not match its folder")
        if not 1 <= len(description) <= 1024:
            problems.append("description must be 1-1024 characters")
        errors += [f"frontmatter: {rel}: {p}" for p in problems]
        if name in names:
            errors.append(f"duplicate: frontmatter name {name} in {names[name]} and {rel}")
        names[name] = rel
    for directory in sorted(root.glob("skills/*")):
        if not (directory / "SKILL.md").is_file():
            errors.append(f"frontmatter: {directory.relative_to(root).as_posix()}: no SKILL.md")
    for path in repo_files(root):
        rel = path.relative_to(root)
        if rel.parts[0] == "skills" and (path.is_symlink() or path.suffix.lower() != ".md"):
            errors.append(f"skill-code: {rel.as_posix()}: skills may contain Markdown files only")


def check_boundaries(root, skills, errors):
    """Adapted skills must say when not to use them and name only real skill ids."""
    names = {str(s.get("name", "")) for s in skills}
    for skill in skills:
        path = root / str(skill.get("path", ""))
        if skill.get("type") != "original-adapted" or not inside(root, path) or not path.is_file():
            continue
        description = frontmatter(read(path))[0].get("description", "")
        _, marker, boundary = description.partition("Not for ")
        if not marker:
            errors.append(f"boundary: {skill.get('name')}: description needs a 'Not for' boundary")
        for target in re.findall(r"\(use ([a-z0-9-]+)\)", boundary):
            if target not in names or target == skill.get("name"):
                errors.append(f"boundary: {skill.get('name')}: unknown or self route {target}")


def load_catalog(root, errors):
    try:
        data = json.loads(read(root / "catalog.json"))
        skills = data["skills"]
        if not all(isinstance(s, dict) for s in skills):
            raise ValueError("every entry must be an object")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append(f"catalog-json: {exc}")
        return {}, []
    return data, skills


def check_catalog(root, data, skills, errors):
    listed, seen = set(), {"name": set(), "path": set()}
    for skill in skills:
        name, path = str(skill.get("name", "")), str(skill.get("path", ""))
        for key, value in (("name", name), ("path", path)):
            if value in seen[key]:
                errors.append(f"duplicate: catalog {key} {value}")
            seen[key].add(value)
        listed.add(path)
        target = root / path
        if not path or not inside(root, target) or not target.is_file():
            errors.append(f"catalog-path: {name}: {path!r} is not a file inside the repository")
        elif path != f"skills/{name}/SKILL.md" or frontmatter(read(target))[0].get("name") != name:
            errors.append(f"catalog-path: {name}: name, folder and frontmatter disagree")
        match = VERSION.fullmatch(str(skill.get("version", "")))
        if not match:
            errors.append(f"version: {name}: not a semantic version")
        elif skill.get("type") == "original-adapted" and match[1] != "0":
            errors.append(f"version: {name}: untested adaptations stay at 0.x")
        if not skill.get("verification"):
            errors.append(f"version: {name}: state what was verified")
        if not data.get("license") or skill.get("license") != data.get("license"):
            errors.append(f"license: {name}: entry must repeat the catalog license")
        if not skill.get("author"):
            errors.append(f"license: {name}: author is required for attribution")
    for path in sorted(root.glob("skills/*/SKILL.md")):
        rel = path.relative_to(root).as_posix()
        if rel not in listed:
            errors.append(f"catalog-unlisted: {rel}")


def check_license(root, data, errors):
    try:
        text = read(root / "LICENSE")
    except OSError:
        errors.append("license: LICENSE file is missing")
        return
    if data.get("license") != "MIT":
        errors.append("license: catalog license must be MIT")
    if not text.startswith("MIT License") or not re.search(r"Copyright \(c\) \d{4} \S", text):
        errors.append("license: LICENSE must be MIT with a copyright holder")


def check_text(root, errors):
    for path in repo_files(root):
        rel = path.relative_to(root).as_posix()
        if path.is_symlink():
            errors.append(f"link: {rel}: symbolic links are not allowed")
            continue
        try:
            text = read(path)
        except UnicodeDecodeError:
            errors.append(f"privacy: {rel}: not UTF-8 text, cannot be scanned")
            continue
        for label, pattern in PRIVACY.items():
            match = re.search(pattern, text)
            if match:  # report the line only, never echo the matched value
                errors.append(f"privacy: {rel}:{text.count(chr(10), 0, match.start()) + 1}: {label}")
        if path.suffix.lower() != ".md":
            continue
        prose = re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)
        for target in LINK.findall(prose):
            if target.startswith("#") or re.match(r"[a-z][a-z0-9+.-]*:", target, re.I):
                continue
            resolved = path.parent / target.split("#")[0]
            if not inside(root, resolved) or not resolved.exists():
                errors.append(f"link: {rel}: broken or outside the repository: {target}")


def check_docs(root, skills, errors):
    names = [str(s.get("name", "")) for s in skills]
    try:
        readme, usage = read(root / "README.md"), read(root / "docs/USAGE.md")
    except OSError as exc:
        errors.append(f"usage: {exc.filename and Path(exc.filename).name} is missing")
        return
    for skill in skills:
        line = f"- [{skill.get('name')}]({skill.get('path')}) — {skill.get('version')}\n"
        if line not in readme:
            errors.append(f"readme: {skill.get('name')}: list entry or version differs from catalog")
    parts = re.split(r"^## ([a-z0-9-]+)\s*$", usage, flags=re.M)
    sections = dict(zip(parts[1::2], parts[2::2]))
    errors += [f"usage: no section for {n}" for n in names if n not in sections]
    errors += [f"usage: section for unknown skill {n}" for n in sections if n not in names]
    for name, body in sections.items():
        for marker in ("```text\n", "**Expected:**", "**Not when:**"):
            if marker not in body:
                errors.append(f"usage: {name}: missing {marker.strip()}")


def check_routing(root, skills, errors):
    names, seen = {s.get("name") for s in skills}, set()
    try:
        cases = json.loads(read(root / "tests/routing-examples.json"))["cases"]
        for case in cases:
            ident = case["id"]
            if ident in seen:
                errors.append(f"routing: duplicate id {ident}")
            seen.add(ident)
            if case["expected_skill"] is not None and case["expected_skill"] not in names:
                errors.append(f"routing: {ident}: unknown skill {case['expected_skill']}")
            if not case["prompt"] or not case["checks"]:
                errors.append(f"routing: {ident}: prompt and checks are required")
            if case["status"] != "not-run":
                errors.append(f"routing: {ident}: a static file cannot record a model run")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append(f"routing: unreadable examples: {type(exc).__name__}")


def check_protected(root, errors):
    """The released v0.1.0 files must stay byte-identical (line endings aside)."""
    try:
        lines = read(root / "tests/protected-v0.1.0.sha256").split("\n")
    except OSError:
        errors.append("protected: manifest is missing")
        return
    for line in filter(None, lines):
        digest, _, rel = line.partition("  ")
        target = root / rel
        if not rel or Path(rel).is_absolute() or not inside(root, target):
            errors.append("protected: manifest path is outside the repository")
            continue
        try:
            actual = hashlib.sha256(read(target).encode("utf-8")).hexdigest()
        except (OSError, UnicodeDecodeError):
            actual = None
        if actual != digest:
            errors.append(f"protected: {rel} differs from release v0.1.0")


def validate(root):
    root = Path(root).resolve()
    errors = []
    # Fail before reading any content from linked trees or files.
    for path in repo_files(root):
        if is_link(path) or not inside(root, path):
            errors.append("link: repository contains a linked or out-of-root path")
    if errors:
        return errors
    data, skills = load_catalog(root, errors)
    check_skills(root, errors)
    check_catalog(root, data, skills, errors)
    check_boundaries(root, skills, errors)
    check_license(root, data, errors)
    check_text(root, errors)
    check_docs(root, skills, errors)
    check_routing(root, skills, errors)
    check_protected(root, errors)
    return errors


if __name__ == "__main__":
    findings = validate(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[1])
    print("\n".join(findings) if findings else "OK: no findings")
    sys.exit(1 if findings else 0)
