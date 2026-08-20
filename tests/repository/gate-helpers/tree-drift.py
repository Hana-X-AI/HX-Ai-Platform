#!/usr/bin/env python3
"""Drift between the authoritative tree and disk, in both directions.

LIMIT, stated rather than hidden: the reverse direction is checked at TOP LEVEL
only. The authoritative tree declares repeated structures with summary lines —
"(each: README.md, library.yaml, ...)" — which are prose, not parsed paths, so a
full-depth reverse reading would flag legitimately-declared files as undeclared.
Independent validation raised the same limit as T-14.

What this catches: a new top-level directory nobody declared. What it does not:
a new file inside an already-declared directory. Closing that needs the tree
format to express repetition in a machine-readable way, which is a larger change
than this helper.
"""
import re, pathlib, os, sys
sys.path.insert(0, ".")
from tests.repository.checks.structure import parse_tree
spec = pathlib.Path("specs/repository-foundation/spec.md").read_text()
b = next(x for x in re.findall(r"```\n(.*?)```", spec, re.S) if "/opt/HX-Ai-Platform/" in x)
d, f = parse_tree(b)
missing = [x for x in d if not os.path.isdir(x)] + [x for x in f if not os.path.isfile(x)]
top = {e for e in os.listdir(".") if not e.startswith(".git")}
undeclared = sorted(top - {x.split("/")[0] for x in d | f})
print(f"TREE-DRIFT={len(missing) + len(undeclared)}")
for m in missing[:5]: print("  declared-but-absent:", m)
for u in undeclared[:5]: print("  undeclared:", u)
