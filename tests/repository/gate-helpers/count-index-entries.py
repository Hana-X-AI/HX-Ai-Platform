#!/usr/bin/env python3
"""Count attempt entries in the report index whose id ends with a suffix.

A gate helper exists so a CHECK stays a short, quotable command. Inlining a
multi-line python -c into a gates file invites the quoting damage that produced
this repository's first false-pass gate.
"""
import sys, yaml
suffix = sys.argv[1]
d = yaml.safe_load(open("governance/reports/agent-runs/index.yaml"))
n = sum(1 for a in d["attempts"] if str(a.get("attempt_id","")).endswith(suffix))
print(f"INDEX-ENTRIES={n}")
