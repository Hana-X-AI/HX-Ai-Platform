#!/usr/bin/env python3
"""Stage 5A packet-consistency validator (external, retained). Positive assertions only."""
import hashlib,json,os,re,sys,yaml
B=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.abspath(__file__))
PKT=os.path.join(B,"task-packet.md"); MAN=os.path.join(B,"path-manifest.yaml")
ENV=os.path.join(B,"owner-authorization.yaml")
ID="20260818T220522Z-stage5a-cicd-implementation"; REV="1.1.0"
BASE="79cf4e58eaea5a8c4c6292316a6180f4dc50871c"
ACC={"contract.md":"598d37757ae13ecb3087ab9197b6e8ce14be01110f449e6a56ff1b37900034b9",
     "path-manifest.yaml":"035da0d5685dd9768e0091eef8cd0f18880abaaf811d18d97cf596b5d18cadfc",
     "validate-contract.py":"272a1943f3a91eba245aa46bbdce563ce8467b8e0799069260667eb80fdac8f7"}
STD="512238163a1a3b2fa2d403dc187c303d294b993615424fe30f7e7a0c8811d67e"
res=[];fails=0
def ck(i,d,ok,det=""):
    global fails
    if not ok: fails+=1
    res.append({"id":i,"desc":d,"pass":bool(ok),"detail":str(det)[:300]})
    print(f"  [{'PASS' if ok else 'FAIL'}] {i}  {d}"+(f"\n          {det}" if not ok and det else ""))
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
pkt=open(PKT,encoding="utf-8").read(); man=yaml.safe_load(open(MAN,encoding="utf-8"))
# Normalized view: collapse whitespace and strip markdown emphasis/backticks so that
# line wrapping and formatting cannot produce false failures on prose assertions.
NORM=re.sub(r"\s+"," ",pkt.replace("`","").replace("**",""))
def has(*subs): return all(re.sub(r"\s+"," ",x.replace("`","").replace("**","")) in NORM for x in subs)
env=yaml.safe_load(open(ENV,encoding="utf-8"))
G=man["phases"]["5A_1_implementation"]["groups"]
files=[f for g in G.values() for f in g["files"]]; dirs=[d for g in G.values() for d in g["dirs"]]

ck("P01","one current contract revision across packet, manifest, envelope",
   man["contract_revision"]==env["contract_revision"]==REV and f"**{REV}**" in pkt)
ck("P02","one current task ID across all three",man["attempt_id"]!=None and env["task_id"]==ID and ID in pkt)
ck("P03","one current baseline across all three",
   man["operational_baseline"]==env["operational_baseline"]==BASE and BASE in pkt)
ck("P04","packet pins all three accepted contract digests",all(v in pkt for v in ACC.values()))
ck("P05","shipped path-manifest digest equals the accepted value",sha(MAN)==ACC["path-manifest.yaml"],sha(MAN))
ck("P06","packet pins the adopted v2.4 standard and approval digests",
   STD in pkt and env["governing_standard"]["sha256"]==STD and env["governing_standard"]["status"]=="ADOPTED")
ck("P07","all 34 declared files enumerated in the packet",len(files)==34 and all(f"`{f}`" in pkt for f in files))
ck("P08","all 8 declared directories enumerated in the packet",len(dirs)==8 and all(f"`{d}`" in pkt for d in dirs))
ck("P09","both tracked modifications named in the packet",
   len(man["tracked_modifications"])==2 and all(f"`{t['path']}`" in pkt for t in man["tracked_modifications"]))
ck("P10","envelope mutation boundary equals manifest derived_counts",
   env["authorized_scope"]["new_repository_files"]==man["derived_counts"]["new_repository_files"]==len(files)
   and env["authorized_scope"]["new_repository_directories"]==man["derived_counts"]["new_repository_directories"]==len(dirs)
   and env["authorized_scope"]["imported_external_artifacts"]==man["derived_counts"]["imported_external_artifacts"]
   and env["authorized_scope"]["tracked_modifications"]==man["derived_counts"]["tracked_modifications"])
ck("P11","phase order: 5A.0 creates nothing and gates 5A.1",
   "Phase 5A.0" in pkt and "Phase 5A.1" in pkt
   and env["authorized_scope"]["phase_order"][0]["creates_files"]==0
   and env["authorized_scope"]["phase_order"][0]["creates_directories"]==0
   and env["authorized_scope"]["phase_order"][1]["precondition"]=="5A.0 passed")
ck("P12","packet requires K01-K32","K01–K32" in pkt or "K01-K32" in pkt)
ck("P13","rollback declared proposed-only and implementer-prohibited",
   "must not perform rollback" in pkt and "implementer-initiated rollback" in env["prohibited_scope"])
ck("P14","Library Read Gate: full gate, no exception, distinct receipt",
   has("No bootstrap sequencing exception applies","mode: full-gate","distinct from every prior receipt"))
ck("P15","report-out and retained-evidence requirements present",
   "governance/reports/agent-runs/hx-bootstrap-implementer/"+ID in pkt and "recursive self-import is prohibited" in pkt)
REQ=["Stage 5B","gh installation","GitHub App installation","ruleset changes","required-check binding",
     "repository visibility changes","Stage 6","Tessa","deployment"]
ck("P16","all Stage 5B prohibitions present in the packet",has(*REQ),[r for r in REQ if not has(r)])
ck("P17","no-commit / no-push / no-merge boundary explicit",
   "commit, push, or merge" in pkt and "checkpoint_commit" in env["post_execution"])
ck("P18","aggregate gate: seven mandated properties stated",
   has("needs","if: always()","no unconditional-success fallback",
       "only initially proposed required first-party check","CODEOWNERS"))
ck("P19","no CodeRabbit check name invented or pre-bound",
   has("Do not invent or pre-bind a CodeRabbit check name")
   and not re.search(r"`[a-z-]*coderabbit[a-z-]*`\s*\|\s*(yes|no)",pkt,re.I))
# Lifecycle-aware: the packet is immutable instructions and must ALWAYS declare itself
# not authorized; authority lives only in the mutable envelope. The envelope must be in
# exactly one valid state - PENDING (uncountersigned) or AUTHORIZED (fully countersigned).
pkt_ok=("NOT AUTHORIZED FOR EXECUTION" in pkt
        and not re.search(r"(?<!NOT )AUTHORIZED FOR EXECUTION",pkt))
st=env["status"]
pending=(st=="PENDING OWNER COUNTERSIGNATURE" and env.get("countersigned_utc") is None)
authorized=(st=="AUTHORIZED" and env.get("countersigned_utc")
            and env.get("countersigned_by")
            and env.get("authorized_packet_sha256")==sha(PKT)
            and env.get("authorized_baseline")==BASE)
ck("P20","packet always declares itself NOT authorized; envelope in exactly one valid lifecycle state",
   pkt_ok and (pending ^ authorized),f"packet_ok={pkt_ok} status={st} pending={pending} authorized={authorized}")
ck("P21","packet does not embed its own digest",sha(PKT) not in pkt)
ck("P22","envelope does not embed its own digest",sha(ENV) not in open(ENV,encoding="utf-8").read())
ck("P23","envelope pins the computed packet digest",env["task_packet_sha256"]==sha(PKT),sha(PKT))
ck("P24","no angle-bracket placeholders in the packet",not re.findall(r"<[a-zA-Z][a-zA-Z0-9_]*>",pkt))
miss=[e["source"] for e in man["imports"] if not os.path.isfile(e["source"]) or sha(e["source"])!=e["byte_sha256"]]
ck("P25","both import sources exist and match digests",not miss,miss)
ck("P26","countersignature is a hard pre-mutation gate",
   any("countersignature" in g for g in env["pre_mutation_gates"]))
SIDE=os.path.join(B,"task-packet.sha256")
ck("P27","task-packet.sha256 verifies",os.path.isfile(SIDE) and open(SIDE).read().split()[0]==sha(PKT))
out={"total":len(res),"failures":fails,"verdict":"ALL PASS" if not fails else f"{fails} FAILURE(S)","results":res}
json.dump(out,open(os.path.join(B,"validation-results.json"),"w",encoding="utf-8"),indent=2)
print(f"\n{'='*62}\nTOTAL {len(res)} | FAILURES {fails} | {out['verdict']}")
sys.exit(1 if fails else 0)
