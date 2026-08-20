"""Check 14 — gates: frozen acceptance-gate ledgers are complete and provenanced.

Independent validation on 2026-08-20 raised two findings that no artefact in this
repository could answer:

  1. No deterministic check and no CI job invoked `gate-check.py`. The gate
     mechanism existed and nothing enforced it. A ledger could be frozen into an
     attempt directory with unmet gates and every check would still pass.

  2. No artefact recorded when a gates file was authored, so the claim that
     gates precede the work was unfalsifiable from the record. It was known only
     because the implementer volunteered it.

This check answers both, as far as either can be answered.

What it enforces on every `GATES.md` frozen into an attempt directory:

  * the ledger parses under the same rules `gate-check.py` uses;
  * every gate is met or explicitly abandoned — an unmet gate in a frozen ledger
    is a task that was filed as finished while its own criteria said otherwise;
  * every abandoned gate carries a reason of substance;
  * no ticked box sits over `pending` evidence;
  * the ledger declares `Authored-UTC` and `Authored-Against`, and the commit it
    names resolves in this repository.

What it deliberately does NOT claim to enforce. `Authored-Against` proves which
tree state a ledger was written against. It cannot prove the ledger was written
*before* the work — an author who wrote gates afterwards can still name the
baseline. Ordering is therefore made *recordable and falsifiable*, not
guaranteed. That limit is stated here rather than papered over, because a check
that overclaims is worse than one that admits its edge.
"""
import os
import re
import subprocess
import sys

from tests.repository.lib import common

GATE_RE = re.compile(r"^- \[( |x|X)\] ([A-Za-z][A-Za-z0-9._-]*)\s*:\s*(.*)$")
GATE_LIKE_RE = re.compile(r"^\s*- \[( |x|X)\]")
FIELD_RE = re.compile(r"^\s+(CHECK|EXPECT|EVIDENCE)\s*:\s*(.*)$")
ABANDON_RE = re.compile(r"^ABANDON:\s*([A-Za-z][A-Za-z0-9._-]*)\s+(.*)$")
AUTHORED_UTC_RE = re.compile(r"^Authored-UTC:\s*(\S+)\s*$", re.M)
AUTHORED_AGAINST_RE = re.compile(r"^Authored-Against:\s*([0-9a-f]{7,40})\s*$", re.M)

RUNS = os.path.join("governance", "reports", "agent-runs")

# Ledgers frozen before the provenance requirement existed.
#
# Grandfathered EXPLICITLY, by name and with a reason, never by silence. The
# alternative was to amend a ledger that independent validation had already
# examined, so that it would satisfy a rule written afterwards. Editing
# validated evidence to make a later check pass is a worse failure than the gap
# the check was closing, and it is the precise habit this repository exists to
# refuse.
#
# The gap is not hidden: the P-0 attempt report discloses at D-6 that its gates
# were authored after the work, and independent validation confirmed and
# sharpened that finding. Anyone reading either can see what this exemption
# stands for. Nothing may be added to this list; a new ledger carries
# provenance or it fails.
PROVENANCE_EXEMPT = {
    "governance/reports/agent-runs/hx-meta-agent/"
    "20260820T173801Z-p0-rpiv-skills/GATES.md":
        "Frozen 2026-08-20, before Authored-UTC and Authored-Against existed. "
        "Independently validated in that state. Its post-hoc authoring is "
        "disclosed at D-6 in the attempt report and confirmed by the validator.",
}


def find_ledgers(repo):
    """Every GATES.md frozen inside an attempt directory."""
    root = os.path.join(repo, RUNS)
    out = []
    if not os.path.isdir(root):
        return out
    for agent in sorted(os.listdir(root)):
        ad = os.path.join(root, agent)
        if not os.path.isdir(ad):
            continue
        for attempt in sorted(os.listdir(ad)):
            p = os.path.join(ad, attempt, "GATES.md")
            if os.path.isfile(p):
                out.append((os.path.relpath(p, repo), p))
    return out


def commit_exists(repo, sha):
    """True / False / None.

    None means the question could not be asked — git is absent, or this path is
    not a work tree. That is not the ledger's fault and must not be reported as
    if the commit were missing. Conflating "cannot check" with "check failed" is
    how a tool starts inventing findings.
    """
    try:
        probe = subprocess.run(["git", "-C", repo, "rev-parse", "--git-dir"],
                               capture_output=True, timeout=30)
        if probe.returncode != 0:
            return None
        r = subprocess.run(["git", "-C", repo, "cat-file", "-e", f"{sha}^{{commit}}"],
                           capture_output=True, timeout=30)
        return r.returncode == 0
    except (OSError, subprocess.SubprocessError):
        return None


def check_ledger(rel, path, repo):
    errors = []
    try:
        text = open(path, encoding="utf-8").read()
    except OSError as e:
        return [f"gates: {rel} unreadable: {e}"]

    # -- provenance ---------------------------------------------------------
    if rel.replace(os.sep, "/") in PROVENANCE_EXEMPT:
        exempt_reason = PROVENANCE_EXEMPT[rel.replace(os.sep, "/")]
        print(f"  gates: {rel} is provenance-exempt — {exempt_reason}")
        m_utc = m_against = True  # completeness is still enforced below
    else:
        m_utc = AUTHORED_UTC_RE.search(text)
        m_against = AUTHORED_AGAINST_RE.search(text)
    if not m_utc:
        errors.append(f"gates: {rel} declares no Authored-UTC; when a ledger was "
                      "written is part of what it proves")
    if not m_against:
        errors.append(f"gates: {rel} declares no Authored-Against; a ledger must name "
                      "the commit it was written against")
    elif m_against is not True and commit_exists(repo, m_against.group(1)) is False:
        errors.append(f"gates: {rel} names Authored-Against "
                      f"{m_against.group(1)} which does not resolve in this repository")

    # -- parse --------------------------------------------------------------
    gates, abandoned, cur = [], {}, None
    for i, line in enumerate(text.splitlines(), 1):
        g = GATE_RE.match(line)
        if g:
            cur = {"id": g.group(2), "checked": g.group(1).lower() == "x",
                   "evidence": "pending", "desc": g.group(3)}
            gates.append(cur)
            continue
        a = ABANDON_RE.match(line)
        if a:
            reason = a.group(2).strip()
            if len(reason) < 20:
                errors.append(f"gates: {rel}:{i} ABANDON {a.group(1)} gives no real "
                              "reason; surrender is a disclosed decision, not a shrug")
            abandoned[a.group(1)] = reason
            cur = None
            continue
        if GATE_LIKE_RE.match(line):
            errors.append(f"gates: {rel}:{i} looks like a gate but its id is unreadable; "
                          "a skipped gate binds its CHECK to the gate above it")
            continue
        f = FIELD_RE.match(line)
        if f and cur is not None and f.group(1) == "EVIDENCE":
            cur["evidence"] = f.group(2)

    if not gates:
        errors.append(f"gates: {rel} declares no gates")
        return errors

    # -- completeness -------------------------------------------------------
    for g in gates:
        if g["id"] in abandoned:
            continue
        if not g["checked"]:
            errors.append(f"gates: {rel} gate {g['id']} is unmet and not abandoned "
                          "— a frozen ledger records a finished task")
        elif g["evidence"].strip().lower() in ("", "pending"):
            errors.append(f"gates: {rel} gate {g['id']} is ticked over pending evidence "
                          "— a checkbox is a claim, evidence is the proof")

    for gid in abandoned:
        if not any(g["id"] == gid for g in gates):
            errors.append(f"gates: {rel} abandons {gid}, which no gate declares")

    return errors


def check(repo):
    ledgers = find_ledgers(repo)
    # No ledger is not a failure: attempts predating the mechanism carry none,
    # and a T1 task may legitimately have none. What is refused is a ledger that
    # is present and incomplete.
    errors = []
    for rel, path in ledgers:
        errors.extend(check_ledger(rel, path, repo))
    return errors


def main():
    repo = common.repo_root()
    errors = check(repo)
    if errors:
        print("[FAIL] gates")
        for e in errors:
            print("  - " + e)
        raise SystemExit(1)
    print("[PASS] gates")


if __name__ == "__main__":
    main()
