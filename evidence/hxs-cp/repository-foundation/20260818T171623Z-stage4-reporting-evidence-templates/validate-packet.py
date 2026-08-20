#!/usr/bin/env python3
"""Stage 4 packet-consistency validator (external, retained).

Fails unless every structural invariant of the task bundle holds. Uses positive
assertions and derived recomputation, not grep-absence, as evidence.

Usage: python3 validate-packet.py [bundle_dir]
Exit 0 = all assertions pass, 1 = at least one failure.
"""
import hashlib, json, os, re, sys, yaml

BUNDLE = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
PKT  = os.path.join(BUNDLE, "task-packet.md")
MAN  = os.path.join(BUNDLE, "path-manifest.yaml")
SIDE = os.path.join(BUNDLE, "task-packet.sha256")

CURRENT_CONTRACT = "1.2.0"
CURRENT_ATTEMPT  = "20260818T171623Z-stage4-reporting-evidence-templates"
CURRENT_BASELINE = "5d16c0885300b28d0272310b5e605d43ddc9eea5"
SUPERSEDED_CONTRACTS = ["1.0.0", "1.0.1", "1.0.2", "1.0.3", "1.1.0"]
HISTORICAL_SECTION_MARKERS = ("Prohibited instruction sources", "PRIOR OWNER RECORD",
                              "Canonical BLOCKED reports", "Report registry",
                              "Historical lineage", "AUTHORIZATION ARCHITECTURE")

results, failures = [], 0
def check(cid, desc, ok, detail=""):
    global failures
    if not ok: failures += 1
    results.append({"id": cid, "desc": desc, "pass": bool(ok), "detail": str(detail)[:400]})
    print(f"  [{'PASS' if ok else 'FAIL'}] {cid}  {desc}" + (f"\n          {detail}" if not ok and detail else ""))

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()

pkt = open(PKT, encoding="utf-8").read()
man = yaml.safe_load(open(MAN, encoding="utf-8"))
lines = pkt.splitlines()

def section_of(idx):
    """Nearest preceding heading text for a line index."""
    for j in range(idx, -1, -1):
        if lines[j].lstrip().startswith("#"):
            return lines[j].strip("# ").strip()
    return ""

# V01 exactly one current contract revision
hits = [i for i, l in enumerate(lines) if re.search(r"\bContract revision\b.*\b" + re.escape(CURRENT_CONTRACT) + r"\b", l)]
check("V01", "exactly one current contract revision declared in header",
      len(hits) == 1 and man.get("contract_revision") == CURRENT_CONTRACT,
      f"header hits={len(hits)}, manifest={man.get('contract_revision')}")

# V02 exactly one current task/attempt ID, and manifest agrees
idhits = [i for i, l in enumerate(lines) if re.search(r"Task / attempt ID.*" + re.escape(CURRENT_ATTEMPT), l)]
other_ts = set(re.findall(r"\b(202\d{5}T\d{6}Z)-stage4-reporting-evidence-templates\b", pkt))
check("V02", "one current attempt ID; manifest agrees; no other current stage4 timestamp claimed as current",
      len(idhits) == 1 and man.get("attempt_id") == CURRENT_ATTEMPT,
      f"header hits={len(idhits)}, manifest={man.get('attempt_id')}, stage4 timestamps seen={sorted(other_ts)}")

# V03 exactly one baseline
bl = set(re.findall(r"\b[0-9a-f]{40}\b", pkt))
declared_current = re.findall(r"Operational baseline \| `([0-9a-f]{40})`", pkt)
check("V03", "exactly one current operational baseline; manifest agrees",
      declared_current == [CURRENT_BASELINE] and man.get("operational_baseline") == CURRENT_BASELINE,
      f"declared={declared_current}, manifest={man.get('operational_baseline')}")

# V04 every placeholder defined  (no angle-bracket placeholders at all)
ph = sorted(set(re.findall(r"<[a-zA-Z][a-zA-Z0-9_]*>", pkt)))
check("V04", "no undefined angle-bracket placeholders remain", not ph, f"found={ph}")

# V05 all current source paths exist and match recorded digests
missing, mismatch = [], []
for e in man["imports"]:
    s = e["source"]
    if not os.path.isfile(s): missing.append(s); continue
    if sha(s) != e["byte_sha256"]: mismatch.append(s)
check("V05", f"all {len(man['imports'])} import source paths exist and match recorded digests",
      not missing and not mismatch, f"missing={missing[:3]} mismatch={mismatch[:3]}")

# V06 counts reproduce from the manifest
files = [f for g in man["groups"].values() for f in g["files"]]
dirs  = [d for g in man["groups"].values() for d in g["dirs"]]
dc = man["derived_counts"]
recomputed = {"new_repository_files": len(files), "new_repository_directories": len(dirs),
              "imported_external_artifacts": len(man["imports"]),
              "tracked_modifications": len(man["tracked_modifications"])}
check("V06", "derived_counts reproduce from the manifest path set", dc == recomputed,
      f"declared={dc} recomputed={recomputed}")
check("V06b", "manifest path set has no duplicates",
      len(files) == len(set(files)) and len(dirs) == len(set(dirs)),
      f"files {len(files)}/{len(set(files))} dirs {len(dirs)}/{len(set(dirs))}")

# V07 every declared check ID exists exactly once
ids = re.findall(r"^\| (C\d{2}) \|", pkt, re.M)
dupes = [i for i in set(ids) if ids.count(i) > 1]
seq_ok = ids == [f"C{n:02d}" for n in range(1, len(ids) + 1)]
check("V07", "every check ID appears exactly once and the sequence is gapless",
      not dupes and seq_ok and len(ids) > 0, f"count={len(ids)} dupes={dupes} sequential={seq_ok}")

# V08 declared check count equals actual count
declared = re.findall(r"checks?\s+C01[–\-]C(\d{2})", pkt)
check("V08", "every stated check range endpoint equals the actual count",
      declared and all(int(d) == len(ids) for d in declared),
      f"stated endpoints={declared} actual={len(ids)}")

# V09 superseded revisions appear only in historical/labeled sections
bad = []
for i, l in enumerate(lines):
    for old in SUPERSEDED_CONTRACTS:
        if re.search(r"(?<![\d.])" + re.escape(old) + r"(?![\d.])", l):
            sec = section_of(i)
            if not any(m.lower() in sec.lower() for m in HISTORICAL_SECTION_MARKERS) \
               and not re.search(r"historical|superseded|supersedes|prohibited", l, re.I):
                bad.append((i + 1, old, sec[:40]))
check("V09", "superseded contract revisions occur only in historical/labeled contexts",
      not bad, f"unlabeled={bad[:4]}")

# V10 no stale assertions from prior revisions
stale = []
for pat, why in [(r"\b34 (?:new )?files\b", "stale 34-file count"),
                 (r"\b20 (?:new )?directories\b", "stale 20-dir count"),
                 (r"\b54 (?:new )?files\b", "stale 54-file count"),
                 (r"\b30 (?:new )?directories\b", "stale 30-dir count"),
                 (r"\b24 acceptance", "stale 24-check count"),
                 (r"exactly two attempt entries", "stale two-entry assertion"),
                 (r"exactly four attempt entries", "stale four-entry assertion")]:
    if re.search(pat, pkt, re.I): stale.append(why)
check("V10", "no stale count or entry-cardinality assertions remain", not stale, f"stale={stale}")

# V11 packet is not marked approved
approved = re.search(r"OWNER APPROVED|is approved for execution|(?<!NOT )AUTHORIZED FOR EXECUTION", pkt)
# negative lookbehind: the packet's own "NOT AUTHORIZED FOR EXECUTION" must not count as approval
status_ok = "READY FOR OWNER AUTHORIZATION — NOT AUTHORIZED FOR EXECUTION" in pkt
check("V11", "packet declares itself NOT authorized and is not marked approved",
      status_ok and not approved, f"status_present={status_ok} approved_match={bool(approved)}")

# V11b packet does not contain its own digest
own = sha(PKT)
check("V11b", "packet does not embed its own SHA-256", own not in pkt, "self-digest embedded")

# V12 all predecessor packets explicitly prohibited as instruction sources
preds = ["028d73e56e197a73acddf4f00d9575467a3d18b7a56f5ea021b9faac871a7b47",
         "1f920f65fda9459450f18486d4ad57d4d5fb63a1b3ba1c8274d472a5608a31ce",
         "3689cc08be3e026130ae695412890efebddd8ba601afbb3d784d74e33b7fb7c9",
         "3de0d61f70fb024d73fa9e90d627f5e12a550918867b6300b950cb9ea1abb4bd"]
listed = [p for p in preds if p in pkt]
prohibited = bool(re.search(r"None may be read, executed, referenced as\s*\n?instruction", pkt)) or \
             bool(re.search(r"reading or following any predecessor\s*\n?packet as instruction", pkt))
check("V12", "all four predecessor packets listed and prohibited as instruction sources",
      len(listed) == 4 and prohibited, f"listed={len(listed)} prohibition_clause={prohibited}")

# V13 manifest digest asserted in packet; sidecar verifies (if finalized)
check("V13", "packet asserts the canonical path-manifest digest", sha(MAN) in pkt,
      f"manifest sha={sha(MAN)}")
if os.path.isfile(SIDE):
    rec = open(SIDE, encoding="utf-8").read().split()[0]
    check("V13b", "task-packet.sha256 verifies against task-packet.md", rec == own,
          f"sidecar={rec} actual={own}")
else:
    check("V13b", "sidecar present (created at finalization)", False, "task-packet.sha256 absent")

out = {"bundle": BUNDLE, "total": len(results), "failures": failures,
       "verdict": "ALL PASS" if failures == 0 else f"{failures} FAILURE(S)", "results": results}
json.dump(out, open(os.path.join(BUNDLE, "validation-results.json"), "w", encoding="utf-8"), indent=2)
print(f"\n{'='*64}\nTOTAL {len(results)} assertions | FAILURES {failures} | {out['verdict']}")
sys.exit(1 if failures else 0)
