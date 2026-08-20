#!/usr/bin/env python3
"""Every abstract must stay cheap enough to read for a relevance decision."""
import yaml, pathlib, re, sys
cat = yaml.safe_load(open("library/catalog/index.yaml"))
over = []
for l in cat["libraries"]:
    for n, cap in (("abstract.md", 700), ("overview.md", 4000)):
        p = pathlib.Path("library", l["dir"], n)
        if not p.is_file(): continue
        body = p.read_text().split("---", 2)[2]
        body = re.sub(r"<!--.*?-->", "", body, flags=re.S).strip()
        if len(body) > cap: over.append(f"{p} {len(body)}>{cap}")
print("BUDGET-OK" if not over else "BUDGET-OVER: " + "; ".join(over))
sys.exit(0 if not over else 1)
