"""Check 05 — catalog_membership: semantic catalog membership of
reviewed_libraries (erratum 2.1.2 carried requirement; K16).

The receipt schema constrains shape, not which libraries exist. This check
enforces, as repository policy, that every reviewed_libraries entry names a
library in the current catalog. A receipt naming an uncatalogued library
fails this check (negative fixture: receipt-unknown-library.yaml).
"""
import os

from tests.repository.lib import common


def check_membership(receipt, catalog):
    """Return error strings for one receipt against the catalog doc."""
    catalog_ids = {l.get("id") for l in (catalog.get("libraries") or [])}
    errors = []
    r = receipt.get("receipt") or {}
    reviewed = r.get("reviewed_libraries") or []
    if not reviewed:
        return ["catalog_membership: reviewed_libraries is empty"]
    for lib in reviewed:
        if lib not in catalog_ids:
            errors.append(f"catalog_membership: reviewed library not in catalog: {lib}")
    return errors


def check(repo):
    catalog_path = os.path.join(repo, "library", "catalog", "index.yaml")
    receipts_dir = os.path.join(repo, "governance", "reports", "agent-runs")

    # Smoke-assert inputs (S8.5).
    if not os.path.isfile(catalog_path) or os.path.getsize(catalog_path) == 0:
        return ["catalog_membership: required input missing or empty: library/catalog/index.yaml"]
    if not os.path.isdir(receipts_dir):
        return ["catalog_membership: required input missing: governance/reports/agent-runs/"]

    catalog = common.load_yaml(catalog_path)
    errors = []
    found = 0
    for agent in sorted(os.listdir(receipts_dir)):
        agent_dir = os.path.join(receipts_dir, agent)
        if not os.path.isdir(agent_dir):
            continue
        for attempt in sorted(os.listdir(agent_dir)):
            p = os.path.join(agent_dir, attempt, "library-read-receipt.yaml")
            if os.path.isfile(p):
                found += 1
                try:
                    receipt = common.load_yaml(p)
                except (ValueError, OSError) as e:
                    errors.append(f"catalog_membership: {p} unreadable: {e}")
                    continue
                errors.extend(check_membership(receipt, catalog))
    if found == 0:
        errors.append("catalog_membership: no receipts found to check")
    return errors


def main():
    repo = common.repo_root()
    errors = check(repo)
    if errors:
        print("[FAIL] catalog_membership")
        for e in errors:
            print("  - " + e)
        raise SystemExit(1)
    print("[PASS] catalog_membership")


if __name__ == "__main__":
    main()
