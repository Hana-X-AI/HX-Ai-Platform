#!/usr/bin/env python3
"""Deterministic semantic validator (transient, amendment-scoped).

JSON Schema cannot express catalog membership. This checker verifies that every
library named in a receipt's reviewed_libraries exists in the current catalog.
Stage 5 is responsible for the permanent repository validator; this file is
retained as amendment evidence only and is NOT installed in the repository.

Exit 0 = accepted, 1 = rejected.
"""
import sys, yaml

def catalog_ids(catalog_path):
    c = yaml.safe_load(open(catalog_path, encoding="utf-8"))
    return {l["id"] for l in c["libraries"]}

def check(receipt_path, catalog_path):
    r = yaml.safe_load(open(receipt_path, encoding="utf-8"))
    known = catalog_ids(catalog_path)
    named = r["receipt"]["reviewed_libraries"]
    unknown = [n for n in named if n not in known]
    if unknown:
        return False, f"reviewed_libraries names library not in catalog: {unknown}"
    return True, f"all {len(named)} reviewed libraries present in catalog"

if __name__ == "__main__":
    ok, msg = check(sys.argv[1], sys.argv[2])
    print(("ACCEPT: " if ok else "REJECT: ") + msg)
    sys.exit(0 if ok else 1)
