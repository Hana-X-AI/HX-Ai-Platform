"""Check 06 — baseline_libraries: the mandatory baseline-library set as
repository policy (K17; FOUNDATION-0001 R10, AC-03).

The mandatory set is the eight catalog libraries, declared here as policy —
not as a schema constant. Every member must be populated: README.md,
library.yaml, source-lock.yaml, a references/ directory, and a sources/
directory, all non-empty. A catalog that declares no libraries fails this
check (negative fixture: catalog-empty.yaml).
"""
import os

from tests.repository.lib import common

MANDATORY_BASELINE_LIBRARIES = (
    "ubuntu-server", "nvidia-cuda", "ollama", "qwen", "claude-code", "kimi",
    "deepseek", "bash-ssh",
)


def check_library_set(repo, catalog):
    """Return error strings for the library set declared by a catalog doc."""
    errors = []
    libs = catalog.get("libraries") or []
    ids = [l.get("id") for l in libs]
    if not ids:
        return ["baseline_libraries: catalog declares no libraries"]
    missing = [m for m in MANDATORY_BASELINE_LIBRARIES if m not in ids]
    if missing:
        errors.append(f"baseline_libraries: mandatory baseline libraries absent from catalog: {missing}")
    for l in libs:
        lib_id = l.get("id")
        d = l.get("dir")
        if not lib_id or not d:
            errors.append(f"baseline_libraries: catalog entry missing id or dir: {l}")
            continue
        base = os.path.join(repo, "library", d)
        for f in ("README.md", "library.yaml", "source-lock.yaml"):
            p = os.path.join(base, f)
            if not os.path.isfile(p) or os.path.getsize(p) == 0:
                errors.append(f"baseline_libraries: {lib_id} {f} missing or empty")
        for sub in ("references", "sources"):
            p = os.path.join(base, sub)
            if not os.path.isdir(p):
                errors.append(f"baseline_libraries: {lib_id} {sub}/ directory missing")
                continue
            entries = os.listdir(p)
            if not entries:
                errors.append(f"baseline_libraries: {lib_id} {sub}/ directory empty")
                continue
            # sources/ carries a retention-boundary README; for metadata-only
            # libraries that README is the populated state. references/ must
            # hold authored guidance beyond its README.
            if sub == "sources":
                boundary = os.path.join(p, "README.md")
                if not os.path.isfile(boundary) or os.path.getsize(boundary) == 0:
                    errors.append(f"baseline_libraries: {lib_id} sources/README.md retention boundary missing or empty")
            else:
                if sorted(e for e in entries if e != "README.md") == []:
                    errors.append(f"baseline_libraries: {lib_id} references/ has no authored guidance")
    return errors


def check(repo):
    catalog_path = os.path.join(repo, "library", "catalog", "index.yaml")

    # Smoke-assert inputs (S8.5).
    if not os.path.isfile(catalog_path) or os.path.getsize(catalog_path) == 0:
        return ["baseline_libraries: required input missing or empty: library/catalog/index.yaml"]

    catalog = common.load_yaml(catalog_path)
    return check_library_set(repo, catalog)


def main():
    repo = common.repo_root()
    errors = check(repo)
    if errors:
        print("[FAIL] baseline_libraries")
        for e in errors:
            print("  - " + e)
        raise SystemExit(1)
    print("[PASS] baseline_libraries")


if __name__ == "__main__":
    main()
