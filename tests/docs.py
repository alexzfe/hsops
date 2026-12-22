"""Checks on the suite's Markdown and manifests, run by tests/run.py."""

import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
FOLDERS = ("skills", "shared", "agents")
PREFIXES = ("../", "references/", "shared/", "skills/", "agents/", "tests/", "hooks/")
MANIFESTS = (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json",
             ".codex-plugin/plugin.json", ".agents/plugins/marketplace.json")
SKILL_LIMIT = 60
LONG_SKILL_LIMIT = 100
LONG_SKILLS = ("review", "fix", "setup", "learn", "evolve")
FILE_LIMIT = 150


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def documents():
    for folder in FOLDERS:
        for base, _, names in sorted(os.walk(os.path.join(ROOT, folder))):
            for name in sorted(names):
                if name.endswith(".md"):
                    yield os.path.join(base, name)


def missing_paths(path, text):
    prefixes = PREFIXES + tuple(skill + "/" for skill in os.listdir(SKILLS))
    bases = [os.path.dirname(path)]
    parts = os.path.relpath(path, SKILLS).split(os.sep)
    if len(parts) > 1 and parts[0] != "..":
        bases.append(os.path.join(SKILLS, parts[0]))
    bases += [ROOT, SKILLS]
    for token in re.findall(r"`([^`\n]+)`", text):
        if not token.endswith((".md", ".txt", ".py")) or not token.startswith(prefixes):
            continue
        if "<" in token or "*" in token or "YYYY" in token:
            continue
        if not any(os.path.exists(os.path.join(base, token)) for base in bases):
            yield token


def description_problem(path, text):
    skill = os.path.basename(os.path.dirname(path))
    starts = ("Use when", "Use at the end") if skill == "review-changes" else ("Use when",)
    front = text.split("---")[1] if text.startswith("---") else ""
    found = re.search(r"^description: *(.*)$", front, re.MULTILINE)
    if not found or not found.group(1).startswith(starts):
        return "description doesn't start with " + " or ".join(repr(s) for s in starts)
    return None


def line_limit(path):
    if os.path.basename(path) != "SKILL.md":
        return FILE_LIMIT
    skill = os.path.basename(os.path.dirname(path))
    return LONG_SKILL_LIMIT if skill in LONG_SKILLS else SKILL_LIMIT


def versions(node):
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "version":
                yield value
            else:
                yield from versions(value)
    elif isinstance(node, list):
        for value in node:
            yield from versions(value)


def version_problems():
    found = {name: sorted(set(versions(json.loads(read(os.path.join(ROOT, name)))))) for name in MANIFESTS}
    if any(len(v) != 1 for v in found.values()) or len({v[0] for v in found.values()}) != 1:
        return ["versions differ or are missing: " + ", ".join(f"{name} {v}" for name, v in found.items())]
    return []


def problems():
    """One message per problem; an empty list when the documents are sound."""
    out = []
    for path in documents():
        name, text = os.path.relpath(path, ROOT), read(path)
        out += [f"{name}: no such path {token}" for token in missing_paths(path, text)]
        is_skill = os.path.basename(path) == "SKILL.md"
        limit, lines = line_limit(path), len(text.splitlines())
        if lines > limit:
            out.append(f"{name}: {lines} lines, limit {limit}")
        problem = description_problem(path, text) if is_skill else None
        if problem:
            out.append(f"{name}: {problem}")
    return out + version_problems()
