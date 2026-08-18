"""Check 07 — report_index: the report-plane index contract (HX-SD-004;
FOUNDATION-0001 R6, AC-04).

Every attempt directory under governance/reports/agent-runs/<agent>/<attempt>/
carries report.md and manifest.yaml; every attempt directory is registered in
index.yaml with its actual status; every index entry resolves to an existing
attempt directory (no invented historical runs); and every recorded receipt
canonical digest reproduces from the retained receipt file.
"""
import os
import re

from tests.repository.lib import common

ATTEMPT_RE = re.compile(r"^\d{8}T\d{6}Z-[a-z0-9][a-z0-9-]*$")
REQUIRED_ENTRY_FIELDS = ("attempt_id", "agent_id", "task_id", "specification_id",
                         "provider", "implementer_status", "report_path")


def check(repo):
    base = os.path.join(repo, "governance", "reports", "agent-runs")
    index_path = os.path.join(base, "index.yaml")

    # Smoke-assert inputs (S8.5).
    if not os.path.isdir(base):
        return ["report_index: required input missing: governance/reports/agent-runs/"]
    if not os.path.isfile(index_path) or os.path.getsize(index_path) == 0:
        return ["report_index: required input missing or empty: index.yaml"]

    errors = []
    index = common.load_yaml(index_path)
    if index.get("schema") != "agent-run-index@1":
        errors.append("report_index: index schema field is not agent-run-index@1")

    # Disk attempt directories.
    disk = {}
    for agent in sorted(os.listdir(base)):
        agent_dir = os.path.join(base, agent)
        if not os.path.isdir(agent_dir):
            continue
        for attempt in sorted(os.listdir(agent_dir)):
            attempt_dir = os.path.join(agent_dir, attempt)
            if not os.path.isdir(attempt_dir):
                continue
            if not ATTEMPT_RE.match(attempt):
                errors.append(f"report_index: directory does not match attempt-id shape: {agent}/{attempt}")
                continue
            report_path = os.path.join(attempt_dir, "report.md")
            manifest_path = os.path.join(attempt_dir, "manifest.yaml")
            if not os.path.isfile(report_path) or os.path.getsize(report_path) == 0:
                errors.append(f"report_index: attempt missing report.md: {agent}/{attempt}")
            if not os.path.isfile(manifest_path) or os.path.getsize(manifest_path) == 0:
                errors.append(f"report_index: attempt missing manifest.yaml: {agent}/{attempt}")
            disk[f"{agent}/{attempt}"] = attempt_dir

    # Index entries.
    entries = index.get("attempts") or []
    if not entries:
        errors.append("report_index: index declares no attempts")
    indexed = {}
    for e in entries:
        aid = e.get("attempt_id")
        if not aid:
            errors.append("report_index: index entry missing attempt_id")
            continue
        indexed[aid] = e
        for f in REQUIRED_ENTRY_FIELDS:
            if not e.get(f):
                errors.append(f"report_index: index entry {aid} missing field {f}")
        if e.get("implementer_status") not in ("COMPLETE", "BLOCKED", "STOPPED", "FAIL"):
            errors.append(f"report_index: index entry {aid} has invalid implementer_status: {e.get('implementer_status')}")
        rp = str(e.get("report_path", "")).rstrip("/")
        rel_dir = rp.replace("governance/reports/agent-runs/", "") if rp else None
        if rel_dir and rel_dir not in disk:
            errors.append(f"report_index: index entry {aid} report_path does not resolve: {rp}")
        # Receipt canonical digest reproducibility.
        if e.get("receipt") == "present" and e.get("receipt_canonical_sha256") and rel_dir in disk:
            receipt_path = os.path.join(disk[rel_dir], "library-read-receipt.yaml")
            if os.path.isfile(receipt_path):
                try:
                    receipt = common.load_yaml(receipt_path)
                    computed = common.receipt_canonical_digest(receipt)
                    if computed != e.get("receipt_canonical_sha256"):
                        errors.append(f"report_index: index entry {aid} receipt_canonical_sha256 does not reproduce")
                except (ValueError, OSError) as ex:
                    errors.append(f"report_index: index entry {aid} receipt unreadable: {ex}")
            else:
                errors.append(f"report_index: index entry {aid} declares a receipt but none is retained")

    # Bijection: every disk attempt registered, no index entry without a disk dir.
    for rel, attempt_dir in sorted(disk.items()):
        attempt_id = rel.split("/")[1]
        if attempt_id not in indexed:
            errors.append(f"report_index: attempt directory not registered in index: {rel}")
    for aid in indexed:
        if not any(rel.split("/")[1] == aid for rel in disk):
            errors.append(f"report_index: index entry has no attempt directory on disk: {aid}")

    return errors


def main():
    repo = common.repo_root()
    errors = check(repo)
    if errors:
        print("[FAIL] report_index")
        for e in errors:
            print("  - " + e)
        raise SystemExit(1)
    print("[PASS] report_index")


if __name__ == "__main__":
    main()
