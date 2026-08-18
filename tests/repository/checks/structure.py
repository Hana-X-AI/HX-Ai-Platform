"""Check 01 — structure: authoritative-tree conformance (FOUNDATION-0001 R1, R3, AC-07).

Every path declared in the single authoritative tree
(specs/repository-foundation/spec.md) must exist on disk; the approved
top-level set must be present; prohibited top-level names must be absent; the
canonical identity must be asserted in the root README and the identity policy.
Smoke-asserts its inputs (S8.5): a missing or unparseable specification is a
failure, never a skip.
"""
import os
import re

from tests.repository.lib import common

PROHIBITED_TOP_LEVEL = ("docs", "agents", "templates", "validation")
APPROVED_TOP_LEVEL_DIRS = (
    ".claude", ".github", ".specify", "evidence", "governance", "knowledge",
    "library", "platform", "servers", "specs", "tests",
)
CANONICAL_IDENTITY = "HX-Ai-Platform"


def parse_tree(tree_text):
    """Parse an authoritative-tree code block into (dirs, files) path sets."""
    dirs, files = set(), set()
    stack = []  # (depth, name)
    for raw in tree_text.splitlines():
        line = raw.rstrip()
        if not line.strip() or not ("├──" in line or "└──" in line):
            continue
        marker = "├──" if "├──" in line else "└──"
        prefix = line[:line.index(marker)]
        depth = len(prefix) // 4
        while len(stack) > depth:
            stack.pop()
        name = line.split(marker, 1)[1].split("[")[0].strip()
        is_dir = name.endswith("/")
        name = name.rstrip("/")
        path = "/".join([s[1] for s in stack] + [name]) if stack else name
        if is_dir:
            dirs.add(path)
            stack.append((depth, name))
        else:
            files.add(path)
    return dirs, files


def check(repo):
    errors = []

    # Smoke-assert inputs (S8.5).
    spec_path = os.path.join(repo, "specs", "repository-foundation", "spec.md")
    if not os.path.isfile(spec_path) or os.path.getsize(spec_path) == 0:
        return [f"structure: required input missing or empty: {spec_path}"]
    try:
        spec = open(spec_path, encoding="utf-8").read()
    except OSError as e:
        return [f"structure: cannot read specification: {e}"]
    blocks = re.findall(r"```\n(.*?)```", spec, re.S)
    tree_text = next((b for b in blocks if "/opt/HX-Ai-Platform/" in b), None)
    if tree_text is None:
        return ["structure: authoritative tree block not found in the specification"]

    tree_dirs, tree_files = parse_tree(tree_text)

    for d in sorted(tree_dirs):
        p = os.path.join(repo, d)
        if not os.path.isdir(p):
            errors.append(f"structure: tree-declared directory missing on disk: {d}")
    for f in sorted(tree_files):
        p = os.path.join(repo, f)
        if not os.path.isfile(p):
            errors.append(f"structure: tree-declared file missing on disk: {f}")

    # Prohibited top-level names (ADR-0002, R3) — checked against disk.
    for name in PROHIBITED_TOP_LEVEL:
        if os.path.isdir(os.path.join(repo, name)):
            errors.append(f"structure: prohibited top-level directory exists: {name}/")

    # Approved top-level set present on disk.
    for name in APPROVED_TOP_LEVEL_DIRS:
        if not os.path.isdir(os.path.join(repo, name)):
            errors.append(f"structure: approved top-level directory missing: {name}/")

    # Canonical identity (R1, AC-07 positive assertion).
    readme = os.path.join(repo, "README.md")
    try:
        if CANONICAL_IDENTITY not in open(readme, encoding="utf-8").read():
            errors.append("structure: canonical identity missing from root README")
    except OSError as e:
        errors.append(f"structure: cannot read root README: {e}")
    identity_policy = os.path.join(repo, "governance", "policy", "repository-identity.md")
    try:
        if "Repository name: **HX-Ai-Platform**" not in open(identity_policy, encoding="utf-8").read():
            errors.append("structure: canonical identity line missing from repository-identity policy")
    except OSError as e:
        errors.append(f"structure: cannot read repository-identity policy: {e}")

    return errors


def main():
    repo = common.repo_root()
    errors = check(repo)
    if errors:
        print("[FAIL] structure")
        for e in errors:
            print("  - " + e)
        raise SystemExit(1)
    print("[PASS] structure")


if __name__ == "__main__":
    main()
