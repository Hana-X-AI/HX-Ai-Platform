#!/usr/bin/env python3
"""Stage 5B contract 1.3.0 validator — falsifying, authentication-revision aware."""
import hashlib,json,os,re,sys,yaml
from jsonschema import Draft7Validator
B=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.abspath(__file__))
CON=os.path.join(B,"contract.md"); MAN=os.path.join(B,"path-manifest.yaml"); SCH=os.path.join(B,"execution-state.schema.yaml")
REV="1.3.0"; ATT="20260819T005412Z-stage5b-github-control-plane"
BASE="6bba6f2aab48aa6bd397a6d9f5ef9ef7c2bf3ad8"
NEWURL="https://github.com/Hana-X-AI/HX-Ai-Platform.git"
OLDURL="git@github-hx-ai-platform:Hana-X-AI/HX-Ai-Platform.git"
res=[];fails=0
def ck(i,d,ok,det=""):
    global fails
    if not ok: fails+=1
    res.append({"id":i,"desc":d,"pass":bool(ok),"detail":str(det)[:300]})
    print(f"  [{'PASS' if ok else 'FAIL'}] {i}  {d}"+(f"\n          {det}" if not ok and det else ""))
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
con=open(CON,encoding="utf-8").read(); man=yaml.safe_load(open(MAN,encoding="utf-8")); sch=yaml.safe_load(open(SCH,encoding="utf-8"))
def _n(x):
    # strip emphasis/quotes, fold all dash variants to "-", collapse whitespace, lowercase:
    # prose assertions must not fail on typography.
    for c in ("`","*",'"',"'","“","”","‘","’"): x=x.replace(c,"")
    for c in ("—","–","−"): x=x.replace(c,"-")
    return re.sub(r"\s+"," ",x).lower()
NORM=_n(con)
def has(*s): return all(_n(x) in NORM for x in s)
ap=man["authentication_planes"]; gt=ap["git_transport"]

ck("A01","one revision and canonical ID; manifest and schema agree",
   man["contract_revision"]==REV and man["canonical_attempt_id"]==ATT
   and sch["properties"]["contract_revision"]["const"]==REV
   and sch["properties"]["canonical_attempt_id"]["pattern"].strip("^$")==ATT and ATT in con)
paths=[p for v in man["sets"].values() for p in v]+man["directories"]
ck("A02","every attempt-bearing path uses the canonical ID",all(ATT in p for p in paths))
ck("A03","supersession of 1.2.0 recorded with its packet digest",
   man["supersedes"]["revision"]=="1.2.0"
   and man["supersedes"]["packet_sha256"]=="5de3d6f541db8c49d978f8829b0ca3e82a6cd48dd4f47768a4fd052ad442d305"
   and "retained unmodified" in man["supersedes"]["disposition"])
ck("A04","baseline unchanged",man["operational_baseline"]==BASE and BASE in con)
# --- authentication revision ---
ck("A05","PAT method declared, repository-scoped only",
   "PAT" in ap["method"] and "HX-Ai-Platform only" in ap["scope_requirement"]
   and "organization-wide" in ap["scope_requirement"])
ck("A06","token entered via --with-token with hidden input",
   ap["token_entry"]["command"]=="gh auth login --with-token" and "hidden" in ap["token_entry"]["input"])
ck("A07","token exposure prohibited in all nine channels",len(ap["token_entry"]["prohibited"])>=9
   and all(any(k in p for p in ap["token_entry"]["prohibited"]) for k in
           ("arguments","URLs","logs","evidence","chat","history","Git configuration","remote URLs","environment")))
ck("A08","gh auth setup-git authorized only under this revision; does not embed token",
   "AUTHORIZED UNDER THIS REVISION ONLY" in gt["gh_auth_setup_git"] and "does NOT embed" in gt["gh_auth_setup_git"])
ck("A09","origin rewrite authorized only under this revision, with new and former URLs",
   "AUTHORIZED UNDER THIS REVISION ONLY" in gt["origin_rewrite"]
   and gt["origin_new"]==NEWURL and gt["origin_former"]==OLDURL)
ck("A10","deterministic rollback to the former SSH URL recorded",
   OLDURL in gt["rollback"] and "set-url" in gt["rollback"])
ck("A11","SSH alias and deploy key left untouched",
   "untouched" in gt["ssh_alias_disposition"] and "do not delete" in gt["ssh_alias_disposition"])
ck("A12","five verifications required",
   set(ap["verification_required"])=={"authenticated GitHub login","Hana-X-AI ownership of HX-Ai-Platform",
     "repository-admin role","token expiration","effective permissions"})
ck("A13","stops BLOCKED on pending org approval or missing permission",
   any("pending organization approval" in x for x in ap["stop_blocked_if"])
   and any("permission absent" in x for x in ap["stop_blocked_if"]))
ck("A14","token lifecycle: retained through Stage 6/Tessa/merge, then logout and revoke",
   "Stage 6" in ap["token_lifecycle"]["retain_through"] and "Tessa" in ap["token_lifecycle"]["retain_through"]
   and "merge" in ap["token_lifecycle"]["retain_through"]
   and "logout" in ap["token_lifecycle"]["on_completion"] and "revoke" in ap["token_lifecycle"]["on_completion"])
# --- reversed prohibitions ---
rev={"gh auth setup-git","rewriting origin","HTTPS token transport"}
ck("A15","the three reversed prohibitions are removed from the prohibition list",
   not (rev & set(man["prohibited"])))
ck("A16","the reversal is explicitly recorded, not silent",
   "reversed_prohibitions_note" in man and "FOR THIS REVISION ONLY" in man["reversed_prohibitions_note"]
   and has("reversed prohibitions - deliberate, scoped, recorded"))
ck("A17","PAT-specific prohibitions added",
   all(any(k in p for p in man["prohibited"]) for k in
       ("embedding the PAT in Git configuration","embedding the PAT in any remote URL",
        "organization-wide","pending organization approval","deleting or modifying the existing SSH deploy key",
        "clearing GATE-M1 under the superseded 1.2.0 packet")))
# --- local mutations ---
LM=man["local_mutations"]
ck("A18","two local mutations, both with rollback and verification",
   len(LM)==2 and all("rollback" in l and "verify" in l for l in LM)
   and LM[0]["from"]==OLDURL and LM[0]["to"]==NEWURL and LM[0]["record_former_for_rollback"] is True)
# --- gates ---
ck("A19","GATE-M1 redefined to token entry, still a mandatory owner gate",
   man["gate_m1_revision"]["still_a_mandatory_owner_gate"] is True
   and "--with-token" in man["gate_m1_revision"]["now"]
   and "request, display, echo, log, or retain" in man["gate_m1_revision"]["implementer_must_not"])
ck("A20","GATE-M2 remains a separate browser owner gate",
   "separate browser owner gate" in man["gate_m2_unchanged"] and has("gate-m2 is unchanged"))
dc=man["derived_counts"]
ck("A21","gate taxonomy unchanged 2/3/5",
   dc["mandatory_owner_action_gates"]==2 and dc["conditional_owner_action_gates"]==3 and dc["total_owner_action_gates"]==5)
# --- inherited structure intact ---
RM=man["remote_mutations"]
ck("A22","nine phases and eight mutations inherited intact",
   dc["phases"]==9 and len(RM)==8 and [r["id"] for r in RM]==[f"RM{n}" for n in range(1,9)])
ck("A23","resumption model inherited: exec-state, capture model, statuses",
   "execution_state" in man and "capture_model" in man
   and man["attempt_statuses"]==["READY","RUNNING","AWAITING_OWNER_ACTION","BLOCKED","FAILED","COMPLETE"])
ck("A24","negative-test/ruleset/cleanup order inherited",
   RM[5]["phase"]=="5B.7" and RM[6]["phase"]=="5B.8" and RM[7]["phase"]=="5B.8"
   and any("before GitHub enforcement is proven" in p for p in man["prohibited"]))
# --- evidence / counts ---
ev=man["sets"]["evidence_files"]
ck("A25","deploy-key dry-run removed; three PAT artifacts added",
   not any("deploy-key-dryrun" in e for e in ev)
   and all(any(k in e for e in ev) for k in ("token-scope-verification","origin-rewrite-record","git-credential-config-redacted")))
sets=man["sets"]
rec={"report_bundle_files":len(sets["report_bundle_files"]),"evidence_files":len(ev),
 "fixed_repository_files_total":sum(len(v) for v in sets.values()),
 "new_repository_directories":len(man["directories"]),"tracked_modifications":len(man["tracked_modifications"]),
 "fixed_staging_total":sum(len(v) for v in sets.values())+len(man["tracked_modifications"]),
 "local_mutations":len(LM)}
ck("A26","derived_counts reproduce",all(dc[k]==v for k,v in rec.items()),f"{ {k:dc[k] for k in rec} } vs {rec}")
ck("A27","contract restates no fixed count",not re.search(r"\b(31|33|28|3|8|2)\s+(new\s+)?(files|directories)\b",con))
ck("A28","no token material anywhere in the artifacts",
   not re.search(r"gh[pousr]_[A-Za-z0-9]{20,}",con+str(man)))
ck("A29","contract NOT authorized; no self-digest; no placeholders",
   "NOT AUTHORIZED FOR EXECUTION" in con and not re.search(r"(?<!NOT )AUTHORIZED FOR EXECUTION",con)
   and sha(CON) not in con and not re.findall(r"<[a-zA-Z][a-zA-Z0-9_]*>",con))
ck("A30","drafting must not request or accept the token",has("do not request, display, or accept the token during drafting"))
out={"total":len(res),"failures":fails,"verdict":"ALL PASS" if not fails else f"{fails} FAILURE(S)","results":res}
json.dump(out,open(os.path.join(B,"validation-results.json"),"w",encoding="utf-8"),indent=2)
print(f"\n{'='*62}\nTOTAL {len(res)} | FAILURES {fails} | {out['verdict']}")
sys.exit(1 if fails else 0)
