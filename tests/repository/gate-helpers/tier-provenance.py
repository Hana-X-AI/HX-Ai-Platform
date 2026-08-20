#!/usr/bin/env python3
"""Count tier files that declare digest-pinned provenance."""
import yaml, pathlib
cat = yaml.safe_load(open("library/catalog/index.yaml"))
ok = total = 0
for l in cat["libraries"]:
    for n in ("abstract.md", "overview.md"):
        total += 1
        p = pathlib.Path("library", l["dir"], n)
        if not p.is_file(): continue
        head = p.read_text().split("---")[1]
        fm = yaml.safe_load(head)
        if fm.get("summarises") and all(e.get("sha256") for e in fm["summarises"]):
            ok += 1
print(f"TIERS-WITH-PROVENANCE={ok}/{total}")
