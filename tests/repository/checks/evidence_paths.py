"""Check 08 — evidence_paths: evidence path shape (FOUNDATION-0001 R6;
knowledge/instructions.md routing table).

evidence/ may contain only its README and the five host directories
(hxs-cp, hxs-1..4). Each host directory may contain only its README and
mission directories; each mission directory only attempt directories; each
attempt directory matches the attempt-id shape. No files may appear at the
evidence/ root other than README.md.
"""
import os
import re

from tests.repository.lib import common

HOSTS = ("hxs-cp", "hxs-1", "hxs-2", "hxs-3", "hxs-4")
ATTEMPT_RE = re.compile(r"^\d{8}T\d{6}Z-[a-z0-9][a-z0-9-]*$")


def check(repo):
    evidence = os.path.join(repo, "evidence")

    # Smoke-assert inputs (S8.5).
    if not os.path.isdir(evidence):
        return ["evidence_paths: required input missing: evidence/"]
    top = sorted(os.listdir(evidence))
    if not top:
        return ["evidence_paths: required input empty: evidence/"]

    errors = []
    for name in top:
        p = os.path.join(evidence, name)
        if name == "README.md":
            if not os.path.isfile(p):
                errors.append("evidence_paths: evidence/README.md is not a file")
            continue
        if name not in HOSTS:
            errors.append(f"evidence_paths: undeclared entry at evidence/ root: {name}")
            continue
        if not os.path.isdir(p):
            errors.append(f"evidence_paths: host entry is not a directory: {name}")
            continue
        for child in sorted(os.listdir(p)):
            cp = os.path.join(p, child)
            if child == "README.md":
                if not os.path.isfile(cp):
                    errors.append(f"evidence_paths: {name}/README.md is not a file")
                continue
            if not os.path.isdir(cp):
                errors.append(f"evidence_paths: file directly under host dir {name}: {child}")
                continue
            # Mission directory: only attempt directories inside.
            for attempt in sorted(os.listdir(cp)):
                ap = os.path.join(cp, attempt)
                if not os.path.isdir(ap):
                    errors.append(f"evidence_paths: file directly under mission dir {name}/{child}: {attempt}")
                    continue
                if not ATTEMPT_RE.match(attempt):
                    errors.append(f"evidence_paths: mission dir entry does not match attempt-id shape: {name}/{child}/{attempt}")
    return errors


def main():
    repo = common.repo_root()
    errors = check(repo)
    if errors:
        print("[FAIL] evidence_paths")
        for e in errors:
            print("  - " + e)
        raise SystemExit(1)
    print("[PASS] evidence_paths")


if __name__ == "__main__":
    main()
