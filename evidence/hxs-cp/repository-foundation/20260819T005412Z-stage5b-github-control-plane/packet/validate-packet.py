#!/usr/bin/env python3
"""Stage 5B packet validator (contract 1.2.0) — falsifying, resumption-aware."""
import hashlib,json,os,re,sys,yaml
B=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.abspath(__file__))
PKT=os.path.join(B,"task-packet.md"); MAN=os.path.join(B,"path-manifest.yaml")
ENV=os.path.join(B,"owner-authorization.yaml"); SCH=os.path.join(B,"execution-state.schema.yaml")
SIDE=os.path.join(B,"task-packet.sha256")
ATT="20260819T005412Z-stage5b-github-control-plane"; REV="1.3.0"
BASE="6bba6f2aab48aa6bd397a6d9f5ef9ef7c2bf3ad8"
ACC={"contract":"f33f7ecdd9c298776a471a0605bd126a660b4c4f47b7410a92b7fed02920c92d",
 "manifest":"2bbf980980e2b1662e37486abf294ff264ff6d206556813061d3950c8ef1c5c4",
 "schema":"28546dd7cb83e484dee1e43270977274ed91759546b02e7f1e0881c659ddf799",
 "validator":"841180e03f7f5087abfb8f8153e5d9e5550367fa969ae669875ed98bf238de6e"}
REJ="5de3d6f541db8c49d978f8829b0ca3e82a6cd48dd4f47768a4fd052ad442d305"
res=[];fails=0
def ck(i,d,ok,det=""):
    global fails
    if not ok: fails+=1
    res.append({"id":i,"desc":d,"pass":bool(ok),"detail":str(det)[:300]})
    print(f"  [{'PASS' if ok else 'FAIL'}] {i}  {d}"+(f"\n          {det}" if not ok and det else ""))
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
pkt=open(PKT,encoding="utf-8").read(); man=yaml.safe_load(open(MAN,encoding="utf-8"))
env=yaml.safe_load(open(ENV,encoding="utf-8")); sch=yaml.safe_load(open(SCH,encoding="utf-8"))
def _n(x):
    for c in ("`","*",'"',"'","“","”","‘","’"): x=x.replace(c,"")
    for c in ("—","–","−"): x=x.replace(c,"-")
    return re.sub(r"\s+"," ",x)
# Case-insensitive: prose assertions must not fail on sentence-position capitalisation.
NORM=_n(pkt).lower()
def has(*s): return all(_n(x).lower() in NORM for x in s)
RM=man["remote_mutations"]; dc=man["derived_counts"]

# --- canonical identity ---
ck("P01","canonical ID identical in packet, manifest, envelope, schema",
   man["canonical_attempt_id"]==env["canonical_attempt_id"]==ATT and ATT in pkt
   and sch["properties"]["canonical_attempt_id"]["pattern"].strip("^$")==ATT)
allp=[p for v in man["sets"].values() for p in v]+man["directories"]
ck("P02","every attempt-bearing path uses the canonical ID",all(ATT in p for p in allp))
ck("P03","execution-state and capture parent paths use the canonical ID",
   ATT in man["execution_state"]["path"] and ATT in man["capture_model"]["parent"]
   and ATT in _n(pkt).replace(" ",""))
found=set(re.findall(r"20260\d+T\d+Z-stage5b-github-control-plane(?:-i[0-9\[\]()|-]*)?",pkt+str(man)+str(env)))
ck("P04","no foreign attempt ID; only canonical and sanctioned -iNN children",
   not [x for x in found if not (x==ATT or x.startswith(ATT+"-i"))],
   sorted(x for x in found if not (x==ATT or x.startswith(ATT+"-i"))))
ck("P05","contract digests pinned and reproduce",
   all(v in pkt for v in ACC.values()) and sha(MAN)==ACC["manifest"] and sha(SCH)==ACC["schema"])
ck("P06","baseline consistent; revision consistent",
   man["operational_baseline"]==env["operational_baseline"]==BASE and BASE in pkt
   and man["contract_revision"]==env["contract_revision"]==REV and f"**{REV}**" in pkt)
# --- resumption ---
ck("P07","INITIAL and RESUME modes defined with preconditions",has("INITIAL — all must hold","RESUME — all must hold"))
ck("P08","resume never auto-restarts from 5B.0",
   has("must never restart automatically from 5B.0")
   and env["authorized_scope"]["resume_may_not_restart_from_5B_0"] is True
   and any("automatic restart from 5B.0" in p for p in env["prohibited_scope"]))
ck("P09","resume starts at the first incomplete phase",has("execution begins at the first incomplete phase"))
ck("P10","phase-aware preflight; target-path gate not unconditional on RESUME",
   has("must never run unconditionally during RESUME")
   and any("RESUME mode" in g for g in env["pre_mutation_gates"])
   and any("INITIAL mode" in g for g in env["pre_mutation_gates"]))
ck("P11","execution-state integrity rules present",
   has("atomic updates","sidecar refreshed after every transition","routing and recovery control, not independent truth"))
ck("P12","state/reality disagreement and orphan-mutation both stop BLOCKED",
   has("State and observed reality disagree","stop BLOCKED for explicit recovery review","Never silently adopt or repeat it"))
ck("P13","schema enforces 9 phases / 8 mutations / 5 gates and child-ID pattern",
   sch["properties"]["phases"]["minItems"]==9 and sch["properties"]["mutations"]["maxItems"]==8
   and sch["properties"]["owner_gates"]["minItems"]==5
   and ATT in sch["properties"]["invocations"]["items"]["properties"]["child_invocation_id"]["pattern"])
# --- status model ---
ck("P14","six statuses; AWAITING_OWNER_ACTION not a failure; resume command recorded",
   man["attempt_statuses"]==["READY","RUNNING","AWAITING_OWNER_ACTION","BLOCKED","FAILED","COMPLETE"]
   and has("AWAITING_OWNER_ACTION is not a failed attempt","the exact resume command","evidence required to clear the gate"))
ck("P15","AWAITING_OWNER_ACTION is an accepted terminal state",has("Exactly one of COMPLETE, BLOCKED, STOPPED, or AWAITING_OWNER_ACTION"))
# --- idempotency ---
ck("P16","eight mutations with detect/verify and already_complete_if",
   len(RM)==8 and all("detect" in r and "verify" in r and "already_complete_if" in r for r in RM))
ck("P17","packet publishes the idempotency table for all eight",all(f"| RM{n} |" in pkt for n in range(1,9)))
ck("P18","no duplicate PR, branch, App, or ruleset action",
   RM[2]["never"]=="create a duplicate" and RM[4]["never"]=="create a duplicate"
   and "replacement ruleset" in RM[5]["never"] and "without repushing" in RM[0]["already_complete_if"])
ck("P19","RM7/RM8 gated on enforcement proof and ordered after RM6",
   "blocked from merge" in RM[6]["precondition"] and RM[7]["precondition"]=="RM7 verified complete"
   and RM[5]["phase"]=="5B.7" and RM[6]["phase"]=="5B.8" and RM[7]["phase"]=="5B.8")
ck("P20","negative PR retained through ruleset verification",
   has("keep the failing PR open","Only then close the PR","Only then delete the branch")
   and any("before GitHub enforcement is proven" in p for p in env["prohibited_scope"]))
ck("P21","primary PR and branch preserved",
   RM[6]["never"]=="close the primary PR" and RM[7]["never"]=="delete bootstrap/repository-foundation"
   and len(env["authorized_scope"]["must_remain_present"])==3)  # 1.3.0 adds the SSH deploy key
# --- gates ---
ck("P22","gate taxonomy 2/3/5 in packet and envelope",
   dc["mandatory_owner_action_gates"]==env["authorized_scope"]["mandatory_owner_action_gates"]==2
   and dc["conditional_owner_action_gates"]==env["authorized_scope"]["conditional_owner_action_gates"]==3
   and dc["total_owner_action_gates"]==env["authorized_scope"]["total_owner_action_gates"]==5
   and has("Two is the count of mandatory gates, not the total"))
ck("P23","GATE-M1/M2 verification rules on resume",
   has("authenticated GitHub login is the approved owner identity","origin is the approved HTTPS URL and contains no credential",
       "authorized for Hana-X-AI/HX-Ai-Platform","no broader access is silently accepted"))
ck("P24","conditional gates need evidence-backed NOT_APPLICABLE",has("recorded NOT_APPLICABLE with evidence"))
ck("P25","cleared-gate flag is verified, never trusted",has("assertion to be verified, never trusted"))
ck("P26","headless may not answer an owner interaction",has("must not manufacture, bypass, simulate, or answer an owner interaction"))
# --- captures / dynamic accounting ---
cm=man["capture_model"]; dp=man["dynamic_paths"]
ck("P27","per-child capture dirs, three files, never overwrite",
   cm["never_overwrite"] is True and len(cm["per_child_files"])==3
   and has("Never truncate or overwrite an earlier invocation"))
ck("P28","child captures dynamic and not statically counted",
   dp["counted_statically"] is False and dc["dynamic_child_invocation_captures"]=="derived at completion from execution-state.yaml"
   and env["authorized_scope"]["dynamic_child_invocation_captures"]==dc["dynamic_child_invocation_captures"])
ck("P29","validator rejects the six dynamic-path failure modes",len(dp["validator_rejects"])==6)
# --- commands ---
for cid,flag in (("P30","--mode initial"),("P31","--cleared-gate GATE-M1"),("P32","--cleared-gate GATE-M2"),
                 ("P33","--cleared-gate GATE-C1"),("P34","--mode status"),("P35","--mode abort")):
    ck(cid,f"command present: {flag}",flag in pkt)
ck("P36","every invocation revalidates packet and envelope",
   has("Every invocation — initial and every resume — revalidates both artifacts"))
# --- counts / prohibitions / lifecycle ---
sets=man["sets"]
rec={"fixed_repository_files_total":sum(len(v) for v in sets.values()),
     "new_repository_directories":len(man["directories"]),
     "tracked_modifications":len(man["tracked_modifications"])}
ck("P37","fixed counts reproduce and agree with envelope",
   dc["fixed_repository_files_total"]==rec["fixed_repository_files_total"]==env["authorized_scope"]["fixed_repository_files_total"]
   and dc["new_repository_directories"]==rec["new_repository_directories"]==env["authorized_scope"]["new_repository_directories"]
   and dc["tracked_modifications"]==rec["tracked_modifications"]==env["authorized_scope"]["tracked_modifications"])
for cid,t in (("P38","Stage 6"),("P39","Tessa validation"),("P40","Ghost Protocol"),("P41","PR merge"),("P42","release or deployment")):
    ck(cid,f"{t} prohibited in packet and envelope",
       has(t) and any(t.lower() in p.lower() for p in env["prohibited_scope"]))
ck("P43","superseded predecessor named and forbidden as instruction",
   REJ in pkt and env["superseded_predecessor"]["task_packet_sha256"]==REJ
   and has("Do not read, execute, or reference it as instruction")
   and has("Do not clear GATE-M1 under it"))
ck("P44","no token retained; credentials never displayed",
   has("no credential is displayed or retained") and not re.search(r"gh[pousr]_[A-Za-z0-9]{20,}",pkt))
pkt_ok=("NOT AUTHORIZED FOR EXECUTION" in pkt and not re.search(r"(?<!NOT )AUTHORIZED FOR EXECUTION",pkt))
st=env["status"]
pending=(st=="PENDING OWNER COUNTERSIGNATURE" and env.get("countersigned_utc") is None and env.get("countersigned_by") is None)
authorized=(st=="AUTHORIZED" and env.get("countersigned_utc") and env.get("countersigned_by")
            and env.get("authorized_packet_sha256")==sha(PKT))
ck("P45","packet always NOT authorized; envelope in exactly one valid lifecycle state",
   pkt_ok and (pending ^ authorized),f"status={st}")
ck("P46","envelope pins computed packet digest; no self-digests; sidecar verifies",
   env["task_packet_sha256"]==sha(PKT) and sha(PKT) not in pkt
   and sha(ENV) not in open(ENV,encoding="utf-8").read()
   and os.path.isfile(SIDE) and open(SIDE).read().split()[0]==sha(PKT))
ck("P47","countersignature is a hard pre-mutation gate; no undefined placeholders",
   any("countersignature" in g for g in env["pre_mutation_gates"])
   and not re.findall(r"<[a-zA-Z][a-zA-Z0-9_]*>",pkt.replace("<child-invocation-id>","")))
am=env["authentication_method"]; lm=env["authorized_local_mutations"]
ck("P48","PAT method with hidden-input token entry",
   "PAT" in am["type"] and "--with-token" in am["entry"] and "hidden" in am["entry"]
   and has("hidden terminal input"))
ck("P49","token exposure prohibited in all nine channels",len(am["token_never"])>=9
   and has("Do not request, display, echo, log, or retain it"))
ck("P50","token exposure triggers STOPPED and exposure report",
   has("stop STOPPED immediately and report exposure"))
ck("P51","repository-scoped only; no organization-wide access",
   "HX-Ai-Platform only" in am["scope"] and any("organization-wide" in p for p in env["prohibited_scope"]))
ck("P52","five verifications required",len(am["verify"])==5)
ck("P53","blocks on pending org approval or missing permission",
   any("pending organization approval" in x for x in am["stop_blocked_if"])
   and any("permission absent" in x for x in am["stop_blocked_if"]))
ck("P54","token lifecycle: Stage 6/Tessa/merge then logout and owner revocation",
   "Stage 6" in am["lifecycle"] and "Tessa" in am["lifecycle"] and "merge" in am["lifecycle"]
   and "logout" in am["lifecycle"] and "revoke" in am["lifecycle"]
   and has("Revocation is an owner action"))
ck("P55","three reversed prohibitions authorized here only and absent from prohibitions",
   set(env["reversed_prohibitions_authorized_here_only"])=={"gh auth setup-git","rewriting origin","HTTPS token transport"}
   and not ({"gh auth setup-git","rewriting origin","HTTPS token transport"} & set(env["prohibited_scope"]))
   and has("They remain prohibited outside a packet built from contract 1.3.0"))
ck("P56","two local mutations with rollback; former SSH URL recorded",
   len(lm)==2 and lm[0]["to"]=="https://github.com/Hana-X-AI/HX-Ai-Platform.git"
   and lm[0]["former"]=="git@github-hx-ai-platform:Hana-X-AI/HX-Ai-Platform.git"
   and "set-url" in lm[0]["rollback"] and has("Record the former SSH URL before LM1"))
ck("P57","credential helper does not embed the token",
   has("installs a credential helper; it does not embed the token in Git configuration")
   and any("embedding the PAT in Git configuration" in p for p in env["prohibited_scope"]))
ck("P58","SSH deploy key and config preserved",
   any("deploy key" in x for x in env["authorized_scope"]["must_remain_present"])
   and any("deleting or modifying the existing SSH deploy key" in p for p in env["prohibited_scope"])
   and has("Leave ~/.ssh/config and the deploy key untouched"))
ck("P59","GATE-M1 still mandatory; GATE-M2 still a separate browser gate",
   has("It remains a mandatory owner gate","GATE-M2 unchanged: CodeRabbit App installation remains a separate browser owner gate"))
ck("P60","countersignature completeness rule present and requires all five elements",
   "countersignature_completeness_rule" in env
   and "internally inconsistent" in env["countersignature_completeness_rule"]
   and env["authorized_packet_sha256"] is None and env["authorized_baseline"] is None
   and has("or internally inconsistent about whether approval was granted"))
ck("P61","no token material anywhere",not re.search(r"gh[pousr]_[A-Za-z0-9]{20,}",pkt+str(env)))
out={"total":len(res),"failures":fails,"verdict":"ALL PASS" if not fails else f"{fails} FAILURE(S)","results":res}
json.dump(out,open(os.path.join(B,"validation-results.json"),"w",encoding="utf-8"),indent=2)
print(f"\n{'='*62}\nTOTAL {len(res)} | FAILURES {fails} | {out['verdict']}")
sys.exit(1 if fails else 0)
