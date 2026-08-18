"""Check 02 — schemas: syntax and schema conformance of the governed library plane
and registry JSON (FOUNDATION-0001 R10, AC-03; HX-SD-CI-001 v2.4 Part 3.2 item 3).

Validates the catalog, every library manifest, every source lock, the
retention boundary (every retained file declared exactly once; every
local_artifact declaration resolves), and the machine-readable operating
model JSON. Smoke-asserts its inputs (S8.5).
"""
import os

from tests.repository.lib import common

CATALOG_IDS = (
    "ubuntu-server", "nvidia-cuda", "ollama", "qwen", "claude-code", "kimi",
    "deepseek", "bash-ssh",
)


def check(repo):
    errors = []

    catalog_path = os.path.join(repo, "library", "catalog", "index.yaml")
    try:
        catalog = common.load_yaml(catalog_path)
    except (ValueError, OSError) as e:
        return [f"schemas: catalog unreadable: {e}"]
    if catalog.get("schema") != "library-catalog@1":
        errors.append("schemas: catalog schema field is not library-catalog@1")
    libs = catalog.get("libraries") or []
    ids = [l.get("id") for l in libs]
    if sorted(ids) != sorted(CATALOG_IDS):
        errors.append(f"schemas: catalog library ids do not equal the eight-library set: {sorted(ids)}")
    for l in libs:
        d = l.get("dir")
        if d and not os.path.isdir(os.path.join(repo, "library", d)):
            errors.append(f"schemas: catalog library dir missing: library/{d}")
    registry = catalog.get("source_registry") or []
    for entry in registry:
        if entry.get("owning_library") not in ids:
            errors.append(f"schemas: source registry entry names unknown owning library: {entry.get('source_id')}")
    for dep in catalog.get("cross_library_dependencies") or []:
        if dep.get("owning_library") not in ids or dep.get("citing_library") not in ids:
            errors.append(f"schemas: cross-library dependency names unknown library: {dep.get('source_id')}")

    for lib_id, lib_dir in ((l.get("id"), l.get("dir")) for l in libs):
        base = os.path.join(repo, "library", lib_dir)
        man_path = os.path.join(base, "library.yaml")
        lock_path = os.path.join(base, "source-lock.yaml")
        for label, p in (("library.yaml", man_path), ("source-lock.yaml", lock_path)):
            if not os.path.isfile(p) or os.path.getsize(p) == 0:
                errors.append(f"schemas: {lib_id} {label} missing or empty")
                continue
        try:
            man = common.load_yaml(man_path)
        except (ValueError, OSError) as e:
            errors.append(f"schemas: {lib_id} library.yaml unreadable: {e}")
            man = {}
        if man.get("schema") != "library-manifest@1":
            errors.append(f"schemas: {lib_id} library.yaml schema field is not library-manifest@1")
        if (man.get("library") or {}).get("id") != lib_id:
            errors.append(f"schemas: {lib_id} library.yaml library.id mismatch")
        if man.get("dependencies") is None or not isinstance(man.get("dependencies"), list):
            errors.append(f"schemas: {lib_id} library.yaml dependencies missing or not a list")
        for d in man.get("dependencies") or []:
            src = d.get("source_id", "")
            owner = next((e.get("owning_library") for e in registry if e.get("source_id") == src), None)
            if owner != d.get("owning_library"):
                errors.append(f"schemas: {lib_id} dependency source_id {src} not owned as declared")
        try:
            lock = common.load_yaml(lock_path)
        except (ValueError, OSError) as e:
            errors.append(f"schemas: {lib_id} source-lock.yaml unreadable: {e}")
            lock = {}
        if lock.get("schema") != "source-lock@1":
            errors.append(f"schemas: {lib_id} source-lock.yaml schema field is not source-lock@1")
        sources = lock.get("sources") or []
        if not sources:
            errors.append(f"schemas: {lib_id} source-lock.yaml declares no sources")
        declared_local = []
        for s in sources:
            for k in ("id", "owning_library", "canonical_url", "retention_mode",
                      "verification_status"):
                if not s.get(k):
                    errors.append(f"schemas: {lib_id} source {s.get('id')} missing field {k}")
            if s.get("owning_library") != lib_id:
                errors.append(f"schemas: {lib_id} source {s.get('id')} owning_library mismatch")
            if s.get("retention_mode") == "metadata_only":
                if not s.get("retention_reason"):
                    errors.append(f"schemas: {lib_id} source {s.get('id')} metadata_only entry missing retention_reason")
            elif s.get("retention_mode") == "local_artifact":
                declared_local.append(s)
                # Retained artifacts justify retention through the verified
                # license terms, the declared local path, and the byte hash
                # (governed Stage 3 source-lock content).
                if not s.get("license_or_terms"):
                    errors.append(f"schemas: {lib_id} source {s.get('id')} local_artifact missing license_or_terms")
                if not s.get("sha256"):
                    errors.append(f"schemas: {lib_id} source {s.get('id')} local_artifact missing sha256")
            else:
                errors.append(f"schemas: {lib_id} source {s.get('id')} unknown retention_mode {s.get('retention_mode')!r}")
            if s.get("id") not in [r.get("source_id") for r in registry]:
                errors.append(f"schemas: {lib_id} source {s.get('id')} not registered in catalog source registry")
        # Retention boundary: every file under sources/ declared exactly once as
        # local_artifact; every local_artifact declaration resolves to a file.
        sources_dir = os.path.join(base, "sources")
        if not os.path.isdir(sources_dir):
            errors.append(f"schemas: {lib_id} sources/ directory missing")
        else:
            on_disk = [f for f in os.listdir(sources_dir) if f != "README.md"]
            by_local = {}
            for s in declared_local:
                lp = s.get("local_path")
                if not lp:
                    errors.append(f"schemas: {lib_id} local_artifact {s.get('id')} has no local_path")
                    continue
                if lp in by_local:
                    errors.append(f"schemas: {lib_id} local_path declared twice: {lp}")
                by_local[lp] = s
                if not os.path.isfile(os.path.join(base, lp)):
                    errors.append(f"schemas: {lib_id} local_artifact path missing on disk: {lp}")
            declared_set = set(by_local)
            disk_set = {os.path.join("sources", f) for f in on_disk}
            undeclared = disk_set - declared_set
            if undeclared:
                errors.append(f"schemas: {lib_id} files under sources/ not declared in source-lock: {sorted(undeclared)}")

    # Machine-readable operating model JSON (normative encoding of the
    # control flow: nodes and edges).
    om_path = os.path.join(repo, "governance", "registries", "agent-operating-model.json")
    try:
        om = common.load_json(om_path)
    except (ValueError, OSError) as e:
        errors.append(f"schemas: agent-operating-model.json unreadable: {e}")
        om = {}
    for k in ("nodes", "edges"):
        if k not in om:
            errors.append(f"schemas: agent-operating-model.json missing key {k}")
    if om.get("version") is None:
        errors.append("schemas: agent-operating-model.json missing key version")

    return errors


def main():
    repo = common.repo_root()
    errors = check(repo)
    if errors:
        print("[FAIL] schemas")
        for e in errors:
            print("  - " + e)
        raise SystemExit(1)
    print("[PASS] schemas")


if __name__ == "__main__":
    main()
