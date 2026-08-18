#!/usr/bin/env python3
"""Transient test harness for the Stage 3 Schema Generalization Corrective Amendment.

Tests A-H per the owner-approved matrix. Retained as amendment evidence only;
NOT installed in the repository. Stage 5 owns the permanent validator.
"""
import copy, glob, hashlib, json, os, subprocess, sys, yaml
from jsonschema import Draft7Validator

REPO = "/opt/HX-Ai-Platform"
SCH  = os.path.join(REPO, "library/_schemas")
HERE = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.join(REPO, "library/catalog/index.yaml")

def load(p): return yaml.safe_load(open(p, encoding="utf-8"))
def sch(n): return load(os.path.join(SCH, f"{n}.schema.yaml"))
def errs(schema, inst): return [e.message for e in Draft7Validator(schema).iter_errors(inst)]

results, failures = [], 0
def record(test, case, expect, got, detail=""):
    global failures
    ok = (expect == got)
    if not ok: failures += 1
    results.append({"test": test, "case": case, "expected": expect, "got": got,
                    "pass": ok, "detail": detail[:300]})
    print(f"  [{'PASS' if ok else 'FAIL'}] {test} :: {case} -> {got}")

# ---------- A: existing Stage 3 instances validate byte-unchanged ----------
print("\nTEST A - existing Stage 3 instances validate byte-unchanged")
for p in sorted(glob.glob(os.path.join(REPO, "library/*/*/library.yaml"))):
    e = errs(sch("library-manifest"), load(p))
    record("A", os.path.relpath(p, REPO), "valid", "valid" if not e else "invalid", str(e))
for p in sorted(glob.glob(os.path.join(REPO, "library/*/*/source-lock.yaml"))):
    e = errs(sch("source-lock"), load(p))
    record("A", os.path.relpath(p, REPO), "valid", "valid" if not e else "invalid", str(e))
e = errs(sch("library-catalog"), load(CATALOG))
record("A", "library/catalog/index.yaml", "valid", "valid" if not e else "invalid", str(e))
S3R = "/home/hxsa/.local/state/hx-ai-platform/deferred-reports/20260818T101138Z-stage3-library-population/library-read-receipt.yaml"
s3r = load(S3R)
e = errs(sch("library-read-receipt"), s3r)
record("A", "stage3 library-read-receipt.yaml", "valid", "valid" if not e else "invalid", str(e))

# ---------- B/C/D: forward receipts validate ----------
def receipt(task, contract, agent, baseline, libs, mode="full-gate", seq=None):
    r = {"schema": "library-read-receipt@1",
         "receipt": {"agent_id": agent, "task_id": task,
                     "specification_id": "FOUNDATION-0001",
                     "contract_revision": contract, "mode": mode,
                     "review_utc": "2026-08-18T12:45:00Z",
                     "operational_baseline": baseline, "reviewed_libraries": libs},
         "pre_creation_reads": [], "post_creation_reads": [], "source_revisions": [],
         "verification": {"status": "completed", "conflicts": [], "stale_sources": [],
                          "missing_sources": [], "unresolved_questions": []},
         "receipt_sha256": "0"*64}
    if seq is not None: r["receipt"]["sequencing_exception"] = seq
    return r

print("\nTEST B - genuine Stage 4 receipt")
b = receipt("20260818T115121Z-stage4-reporting-evidence-templates", "1.0.2",
            "hx-bootstrap-implementer", "40cb303e73a685e8213b23c491330aaa471290d7",
            ["bash-ssh", "claude-code", "deepseek"])
e = errs(sch("library-read-receipt"), b)
record("B", "stage4 receipt (mode full-gate, 3 libs)", "valid", "valid" if not e else "invalid", str(e))

print("\nTEST C - Stage 5 agent receipt")
c = receipt("20260901T000000Z-stage5-repository-validator", "1.0.0",
            "owen-ubuntu-platform", "a"*40, ["bash-ssh"])
e = errs(sch("library-read-receipt"), c)
record("C", "stage5 receipt (different agent)", "valid", "valid" if not e else "invalid", str(e))

print("\nTEST D - Tessa independent-validation receipt")
d = receipt("20260902T000000Z-tessa-foundation-validation", "2.0.0",
            "tessa-independent-validation", "b"*40,
            ["ubuntu-server", "nvidia-cuda", "ollama", "qwen", "claude-code",
             "kimi", "deepseek", "bash-ssh"])
e = errs(sch("library-read-receipt"), d)
record("D", "tessa receipt (8 libs)", "valid", "valid" if not e else "invalid", str(e))

# ---------- E: catalog growth ----------
print("\nTEST E - catalog with a 9th library and 34th source")
cat = copy.deepcopy(load(CATALOG))
cat["libraries"].append({"id": "postgresql", "dir": "technologies/postgresql", "kind": "technology"})
cat["source_registry"].append({"source_id": "postgresql.docs-root", "owning_library": "postgresql"})
e = errs(sch("library-catalog"), cat)
record("E", f"catalog {len(cat['libraries'])} libs / {len(cat['source_registry'])} sources",
       "valid", "valid" if not e else "invalid", str(e))

# ---------- F: negative cases must fail ----------
print("\nTEST F - malformed inputs must be rejected")
neg = []
n = copy.deepcopy(b); n["receipt"]["reviewed_libraries"] = []
neg.append(("empty reviewed_libraries", "library-read-receipt", n))
n = copy.deepcopy(b); n["receipt"]["reviewed_libraries"] = ["bash-ssh", "bash-ssh"]
neg.append(("duplicate library identifiers", "library-read-receipt", n))
n = copy.deepcopy(b); n["receipt"]["task_id"] = "not-a-task-id"
neg.append(("malformed task_id", "library-read-receipt", n))
n = copy.deepcopy(b); n["receipt"]["contract_revision"] = "v1.2"
neg.append(("malformed contract_revision", "library-read-receipt", n))
n = copy.deepcopy(b); n["receipt"]["operational_baseline"] = "ABC123"
neg.append(("malformed git sha", "library-read-receipt", n))
n = copy.deepcopy(b); n["receipt"]["mode"] = "turbo"
neg.append(("invalid mode", "library-read-receipt", n))
n = copy.deepcopy(b); n["receipt"]["mode"] = "bootstrap-sequencing-exception"
neg.append(("exception mode without sequencing_exception", "library-read-receipt", n))
n = copy.deepcopy(b); n["receipt"]["sequencing_exception"] = "BOOTSTRAP SEQUENCING EXCEPTION"
neg.append(("full-gate falsely claiming exception", "library-read-receipt", n))
n = copy.deepcopy(b); n["receipt"]["reviewed_libraries"] = ["Bash_SSH"]
neg.append(("malformed library identifier", "library-read-receipt", n))
n = copy.deepcopy(cat); n["libraries"] = []
neg.append(("empty catalog libraries", "library-catalog", n))
n = copy.deepcopy(cat); n["source_registry"] = []
neg.append(("empty catalog source_registry", "library-catalog", n))
n = copy.deepcopy(cat); n["baseline"] = "nope"
neg.append(("malformed catalog baseline", "library-catalog", n))
n = copy.deepcopy(load(os.path.join(REPO, "library/technologies/ollama/library.yaml")))
n["library"]["lifecycle_stage"] = "whenever"
neg.append(("malformed lifecycle_stage", "library-manifest", n))
n = copy.deepcopy(load(os.path.join(REPO, "library/technologies/ollama/library.yaml")))
n["library"]["ownership"] = "Some Agent"
neg.append(("malformed ownership identifier", "library-manifest", n))
n = copy.deepcopy(load(os.path.join(REPO, "library/technologies/ollama/source-lock.yaml")))
n["baseline"] = "xyz"
neg.append(("malformed source-lock baseline", "source-lock", n))
for case, schema, inst in neg:
    e = errs(sch(schema), inst)
    record("F", case, "rejected", "rejected" if e else "ACCEPTED", str(e[:1]))

# ---------- G: semantic catalog-membership ----------
print("\nTEST G - semantic validator rejects unknown library")
chk = os.path.join(HERE, "semantic_catalog_check.py")
good = os.path.join(HERE, "fixtures/positive/receipt-known-libraries.yaml")
bad  = os.path.join(HERE, "fixtures/negative/receipt-unknown-library.yaml")
yaml.safe_dump(b, open(good, "w", encoding="utf-8"), sort_keys=False)
gb = copy.deepcopy(b); gb["receipt"]["reviewed_libraries"] = ["bash-ssh", "redis"]
yaml.safe_dump(gb, open(bad, "w", encoding="utf-8"), sort_keys=False)
for f, expect in ((good, "accepted"), (bad, "rejected")):
    rc = subprocess.run([sys.executable, chk, f, CATALOG], capture_output=True, text=True)
    got = "accepted" if rc.returncode == 0 else "rejected"
    record("G", os.path.basename(f), expect, got, rc.stdout.strip())

# ---------- H: additionalProperties: false retained ----------
print("\nTEST H - additionalProperties:false still enforced")
for name, inst, where in (
    ("library-read-receipt", b, "receipt"),
    ("library-catalog", cat, "root"),
    ("library-manifest", load(os.path.join(REPO, "library/technologies/ollama/library.yaml")), "root"),
    ("source-lock", load(os.path.join(REPO, "library/technologies/ollama/source-lock.yaml")), "root"),
):
    n = copy.deepcopy(inst)
    (n["receipt"] if where == "receipt" else n)["injected_extra_field"] = "x"
    e = errs(sch(name), n)
    record("H", f"{name} rejects unknown property", "rejected", "rejected" if e else "ACCEPTED", str(e[:1]))

# ---------- persist ----------
out = {"total": len(results), "failures": failures,
       "verdict": "ALL PASS" if failures == 0 else f"{failures} FAILURE(S)",
       "results": results}
rp = os.path.join(HERE, "results/test-results.json")
json.dump(out, open(rp, "w", encoding="utf-8"), indent=2)
print(f"\n{'='*60}\nTOTAL {len(results)} cases | FAILURES {failures} | {out['verdict']}")
sys.exit(1 if failures else 0)
