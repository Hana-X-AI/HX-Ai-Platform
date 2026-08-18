"""Check 12 — secrets: first-party secret scan (HX-SD-CI-001 v2.4 S2.4;
FOUNDATION-0001 AC-07-adjacent).

High-signal pattern scan over every repository file (excluding .git):
private-key material, GitHub personal-access tokens, AWS access keys, and
Slack tokens. A confirmed match fails the check; a credential in git history
is treated as compromised (S2.4.4), so the scan covers the full working
tree. No secret-bearing environment output is produced. Smoke-asserts its
inputs (S8.5).
"""
import os
import re

from tests.repository.lib import common

PATTERNS = [
    (re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH |PGP |DSA )?PRIVATE KEY"), "private-key material"),
    (re.compile(rb"gh[pousr]_[A-Za-z0-9]{20,}"), "GitHub token"),
    (re.compile(rb"github_pat_[A-Za-z0-9_]{20,}"), "GitHub fine-grained token"),
    (re.compile(rb"AKIA[0-9A-Z]{16}"), "AWS access key"),
    (re.compile(rb"xox[baprs]-[A-Za-z0-9-]{10,}"), "Slack token"),
]


def scan_files(paths):
    """Scan an iterable of absolute paths; return (path, line_no, kind) hits."""
    hits = []
    for path in paths:
        try:
            with open(path, "rb") as f:
                for lineno, raw in enumerate(f, 1):
                    for pattern, kind in PATTERNS:
                        if pattern.search(raw):
                            hits.append((path, lineno, kind))
        except OSError:
            continue
    return hits


def check(repo):
    files = [p for p, _ in common.walk_files(repo, exclusions={".git"})]

    # Smoke-assert inputs (S8.5).
    if not files:
        return ["secrets: required input empty: no files found to scan"]

    errors = []
    for path, lineno, kind in scan_files(files):
        rel = os.path.relpath(path, repo)
        errors.append(f"secrets: potential {kind} at {rel}:{lineno}")
    return errors


def main():
    repo = common.repo_root()
    errors = check(repo)
    if errors:
        print("[FAIL] secrets")
        for e in errors:
            print("  - " + e)
        raise SystemExit(1)
    print("[PASS] secrets")


if __name__ == "__main__":
    main()
