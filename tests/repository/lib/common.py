"""Shared helpers for the HX-Ai-Platform deterministic repository validator.

Every check module imports from here. Helpers are deliberately small and
side-effect free so that test_checks.py can exercise them directly.
"""
import hashlib
import json
import os
import subprocess
import sys

import yaml

REPO_ROOT_MARKERS = ("specs", "governance", "library", ".github")


def repo_root(start=None):
    """Locate the repository root. Deterministic: prefers the git top level,
    falls back to walking up to a directory carrying the root markers, and
    finally to the HX_REPO_ROOT environment variable."""
    start = start or os.path.dirname(os.path.abspath(__file__))
    try:
        out = subprocess.run(
            ["git", "-C", start, "rev-parse", "--show-toplevel"],
            capture_output=True, text=True, check=True)
        return out.stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass
    env = os.environ.get("HX_REPO_ROOT")
    if env and os.path.isdir(env):
        return env
    cur = os.path.abspath(start)
    while True:
        if all(os.path.exists(os.path.join(cur, m)) for m in REPO_ROOT_MARKERS):
            return cur
        parent = os.path.dirname(cur)
        if parent == cur:
            return None
        cur = parent


def sha256_file(path):
    """Byte-level SHA-256 of a file."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_bytes(data):
    """SHA-256 of bytes."""
    return hashlib.sha256(data).hexdigest()


def load_yaml(path):
    """Load a YAML file; raises ValueError with a path-labelled message."""
    with open(path, encoding="utf-8") as f:
        try:
            return yaml.safe_load(f)
        except yaml.YAMLError as e:
            raise ValueError(f"{path}: YAML parse error: {e}") from e


def load_json(path):
    """Load a JSON file; raises ValueError with a path-labelled message."""
    with open(path, encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"{path}: JSON parse error: {e}") from e


def canonical_json_digest(data):
    """Erratum 2.1.2 canonical serialization: JSON with lexicographically
    sorted keys, no insignificant whitespace, UTF-8; SHA-256 of the bytes."""
    s = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return sha256_bytes(s.encode("utf-8"))


def receipt_canonical_digest(receipt):
    """Canonical digest of a receipt dict with the self-hash key excluded
    (erratum 2.1.2 accepted interpretation: reading B)."""
    data = {k: v for k, v in receipt.items() if k != "receipt_sha256"}
    return canonical_json_digest(data)


def git_show(repo, commit, path):
    """Return the bytes of `path` at `commit`, or None if absent/unreadable."""
    try:
        out = subprocess.run(
            ["git", "-C", repo, "show", f"{commit}:{path}"],
            capture_output=True, check=True)
        return out.stdout
    except subprocess.CalledProcessError:
        return None


def git_head(repo):
    """Return the current HEAD commit or None."""
    try:
        out = subprocess.run(
            ["git", "-C", repo, "rev-parse", "HEAD"],
            capture_output=True, text=True, check=True)
        return out.stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def walk_files(root, exclusions=None):
    """Yield (abs_path, rel_path) for every regular file under root that is
    not inside a git-excluded directory."""
    exclusions = set(exclusions or ())
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in exclusions]
        for fn in filenames:
            abs_path = os.path.join(dirpath, fn)
            rel = os.path.relpath(abs_path, root)
            yield abs_path, rel


def require_inputs(label, paths):
    """Smoke-assert runtime inputs (S8.5): every path must exist, be a file,
    be non-empty, and be parseable as YAML. Returns the list of parsed docs or
    raises ValueError. Failing closed is the caller's responsibility: callers
    catch ValueError and report the error."""
    docs = []
    for p in paths:
        if not os.path.isfile(p):
            raise ValueError(f"{label}: required input missing: {p}")
        if os.path.getsize(p) == 0:
            raise ValueError(f"{label}: required input empty: {p}")
        docs.append(load_yaml(p))
    return docs


class CheckError(Exception):
    """Raised by checks for reported failures; message is the error line."""
