#!/usr/bin/env python3
"""Acceptance-gate checker.

Runs the CHECK command of every gate in a gates file, compares its combined
output against EXPECT, and writes the deciding line back as EVIDENCE. Only this
script may tick a box.

The rule this exists to enforce:

    A checkbox is a claim. Evidence is the proof.
    A ticked box whose EVIDENCE still reads `pending` is UNMET — and it counts
    as worse than an unticked box, because an unticked box is at least honest
    about where the work got to.

Repository acceptance criteria used to be prose in a report: an agent wrote
"PASS" beside a sentence describing what it believed. That is self-attestation,
and it looks identical whether it is true or not. A gate converts each criterion
into a command whose output either contains the expected string or does not.

Format (compatible with the unlazy gate format, MIT, Leonxlnx):

    - [ ] G1: <outcome, stated as an outcome and not an activity>
      CHECK: <shell command>
      EXPECT: <substring, or /regex/>
      EVIDENCE: pending

A gate passes only when EXPECT matches AND the command exited zero. Add
`ALLOW-NONZERO` to EXPECT when a non-zero exit is the expected outcome. Make
EXPECT decisive: match a line that can only appear on success. A bare `1` will
happily match `File "<string>", line 1`.

    ABANDON: G1 <reason>

A gate with no CHECK is manual: a human or agent fills EVIDENCE by hand with a
measurement, a quoted line, or a file:line citation. It is still unmet while
EVIDENCE reads pending.

Exit 0 when every gate is met or honestly abandoned. Exit 1 otherwise.
"""
from __future__ import annotations

import argparse
import pathlib
import re
import subprocess
import sys

GATE_RE = re.compile(r"^- \[( |x|X)\] ([A-Za-z][A-Za-z0-9._-]*)\s*:\s*(.*)$")
# Indentation is not decoration here: an indented gate line evades a
# column-anchored guard, is skipped in silence, and binds its CHECK to the
# gate above it. GATE_LIKE_RE therefore tolerates leading whitespace so that
# such a line is refused rather than swallowed.
# Any line that LOOKS like a gate but does not parse is a hard error, never a
# skip. A silently skipped gate does not just vanish: its indented CHECK and
# EXPECT lines bind to the gate above it, so one unreadable id can make a
# neighbouring gate report the wrong command's result as its own evidence.
GATE_LIKE_RE = re.compile(r"^\s*- \[( |x|X)\]")
FIELD_RE = re.compile(r"^\s+(CHECK|EXPECT|EVIDENCE)\s*:\s*(.*)$")
# A field written at column zero does not match FIELD_RE at all, so it used to
# be read as ordinary prose and dropped in silence — leaving its gate looking
# manual and able to pass on hand-typed evidence. Detect the shape at any
# indentation so the unindented form can be refused rather than ignored.
FIELD_ANY_RE = re.compile(r"^\s*(CHECK|EXPECT|EVIDENCE)\s*:\s*(.*)$")
ABANDON_RE = re.compile(r"^ABANDON:\s*([A-Za-z][A-Za-z0-9._-]*)\s+(.*)$")
# Provenance. Independent validation found that nothing recorded when a ledger
# was authored, so "gates precede the work" was unfalsifiable from the record.
# Authored-Against names the tree state the ledger was written against, which is
# the strongest thing a file can prove about its own ordering. It cannot prove
# the ledger was written first; it makes the claim checkable instead of
# volunteered.
AUTHORED_UTC_RE = re.compile(r"^Authored-UTC:\s*(\S+)\s*$", re.M)
AUTHORED_AGAINST_RE = re.compile(r"^Authored-Against:\s*([0-9a-f]{7,40})\s*$", re.M)

EVIDENCE_CAP = 240  # deciding lines, never a whole log


class Gate:
    def __init__(self, gid, desc, line_no):
        self.id, self.desc, self.line_no = gid, desc, line_no
        self.checked = False
        self.check = self.expect = None
        self.evidence = "pending"
        self.evidence_line = None

    @property
    def has_evidence(self):
        return self.evidence.strip().lower() not in ("", "pending")


def provenance(text, path):
    """Return (authored_utc, authored_against). Both are required."""
    u, a = AUTHORED_UTC_RE.search(text), AUTHORED_AGAINST_RE.search(text)
    if not u or not a:
        missing = [n for n, m in (("Authored-UTC", u), ("Authored-Against", a)) if not m]
        raise ValueError(
            f"{path}: gates ledger declares no {' and no '.join(missing)}.\n"
            "  A ledger must record when it was written and against which commit.\n"
            "  Without that, the order of gates and work is a claim nobody can check.")
    return u.group(1), a.group(1)


def parse(path):
    raw = path.read_text(encoding="utf-8")
    provenance(raw, path)
    lines = raw.splitlines()
    gates, abandoned, current = [], {}, None
    for i, line in enumerate(lines):
        m = GATE_RE.match(line)
        if m:
            current = Gate(m.group(2), m.group(3), i)
            current.checked = m.group(1).lower() == "x"
            gates.append(current)
            continue
        m = ABANDON_RE.match(line)
        if m:
            reason = m.group(2).strip()
            # Abandoning is a disclosed decision, not a shrug. A reason too thin
            # to argue with is the cheapest possible exit from a failing gate.
            if len(reason) < 20:
                raise ValueError(
                    f"{path}:{i+1}: ABANDON {m.group(1)} gives no real reason.\n"
                    f"  {line}\n"
                    "  Surrendering a gate requires at least 20 characters saying why.\n"
                    "  Absence is never permission, and neither is brevity.")
            abandoned[m.group(1)] = reason
            current = None
            continue
        if GATE_LIKE_RE.match(line):
            raise ValueError(
                f"{path}:{i+1}: line looks like a gate but the id is unreadable:\n"
                f"  {line}\n"
                "  Expected: - [ ] <id>: <outcome>\n"
                "  This is refused rather than skipped, because a skipped gate's\n"
                "  CHECK and EXPECT lines bind to the gate above it and make that\n"
                "  gate report another command's output as its own evidence.")
        any_field = FIELD_ANY_RE.match(line)
        if any_field and not FIELD_RE.match(line):
            raise ValueError(
                f"{path}:{i+1}: {any_field.group(1)} is not indented and belongs to no gate.\n"
                f"  {line}\n"
                "  Refused rather than dropped: an unindented CHECK leaves its gate\n"
                "  looking manual, free to pass on hand-typed evidence alone.")
        m = FIELD_RE.match(line)
        if m and current is not None:
            key, val = m.group(1), m.group(2)
            # A repeated field is refused, not overwritten. Last-wins lets a gate
            # read top-down as running one command and actually run another.
            existing = {"CHECK": current.check, "EXPECT": current.expect,
                        "EVIDENCE": current.evidence_line}[key]
            if existing is not None and not (key == "EVIDENCE" and current.evidence_line is None):
                raise ValueError(
                    f"{path}:{i+1}: gate {current.id} declares {key} more than once.\n"
                    f"  {line}\n"
                    "  Refused rather than overwritten: last-wins lets a gate read as one\n"
                    "  command and run a different one.")
            if key == "CHECK":
                current.check = val
            elif key == "EXPECT":
                current.expect = val
            else:
                current.evidence = val
                current.evidence_line = i
        elif m and current is None:
            raise ValueError(
                f"{path}:{i+1}: {m.group(1)} line belongs to no gate.\n"
                f"  {line}\n"
                "  A field outside a gate is refused rather than dropped, because a\n"
                "  dropped CHECK makes its gate look manual and pass on evidence alone.")
    return lines, gates, abandoned


ALLOW_NONZERO = "ALLOW-NONZERO"


def split_expect(expect):
    """Return (expectation, allow_nonzero).

    ALLOW-NONZERO is a marker, not text to match. Leaving it in the expectation
    makes the gate search its command's output for the marker itself, which no
    real output contains — so the gate can never pass. Strip it here, once.
    """
    if expect is None:
        return None, False
    allow = ALLOW_NONZERO in expect
    if allow:
        expect = expect.replace(ALLOW_NONZERO, "", 1)
    return expect.strip(), allow


def has_expect(expect):
    """True when the gate states an expectation at all.

    An empty EXPECT is not an expectation. Treating it as a substring makes it
    match every possible output, which is the difference between a gate that
    fails closed and one that cannot fail at all.
    """
    return expect is not None and expect.strip() != ""


def is_vacuous(expect):
    """True when the expectation cannot fail.

    An empty EXPECT was already refused. `//`, `/.*/` and `/^/` are not empty
    strings, so they passed that guard — and each matches every possible output.
    An expectation that matches the empty string matches anything.
    """
    e = (expect or "").strip()
    if not e:
        return True
    if len(e) >= 2 and e.startswith("/") and e.endswith("/"):
        try:
            return re.search(e[1:-1], "") is not None
        except re.error:
            return False
    return False


def matches(expect, output):
    """EXPECT is a plain substring, unless wrapped in slashes: then a regex.

    Callers must check has_expect() first. An empty EXPECT reaching here would
    match everything, so it is refused rather than silently accepted.
    """
    if not has_expect(expect):
        raise ValueError("matches() called with no expectation; use has_expect()")
    expect = expect.strip()
    if len(expect) >= 2 and expect.startswith("/") and expect.endswith("/"):
        return re.search(expect[1:-1], output) is not None
    return expect in output


def deciding_line(expect, output):
    """The line that decided it — never the whole log."""
    expect = (expect or "").strip()
    pat = expect[1:-1] if len(expect) >= 2 and expect.startswith("/") and expect.endswith("/") else None
    for line in output.splitlines():
        if not expect:
            break
        hit = re.search(pat, line) if pat else (expect in line)
        if hit:
            return line.strip()[:EVIDENCE_CAP]
    tail = [l for l in output.splitlines() if l.strip()]
    return (tail[-1].strip()[:EVIDENCE_CAP] if tail else "(no output)")


def run(cmd, cwd):
    """Return (combined_output, exit_code). Exit code is not advisory."""
    try:
        p = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True,
                           text=True, timeout=600)
        return (p.stdout or "") + (p.stderr or ""), p.returncode
    except subprocess.TimeoutExpired:
        return "GATE-CHECK: command timed out after 600s", 124


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("gates_file")
    ap.add_argument("--cwd", default=".")
    ap.add_argument("--dry-run", action="store_true",
                    help="report without writing evidence back")
    args = ap.parse_args()

    path = pathlib.Path(args.gates_file)
    if not path.is_file():
        print(f"gate-check: no such gates file: {path}", file=sys.stderr)
        return 2

    try:
        lines, gates, abandoned = parse(path)
    except ValueError as e:
        print(f"gate-check: {e}", file=sys.stderr)
        return 2
    if not gates:
        print(f"gate-check: {path} declares no gates", file=sys.stderr)
        return 2

    met = unmet = manual = 0
    weak_gates = []
    au, aa = provenance(path.read_text(encoding="utf-8"), path)
    print(f"\n  gates: {path}")
    print(f"  authored: {au}  against: {aa}\n")

    for g in gates:
        if g.id in abandoned:
            print(f"  ABANDON  {g.id}  {g.desc}")
            print(f"           reason: {abandoned[g.id]}")
            continue

        if g.check is None:
            # Manual gate. This script never ticks it; it only reports honestly.
            if g.checked and not g.has_evidence:
                print(f"  UNMET    {g.id}  {g.desc}")
                print("           ticked, but EVIDENCE still reads pending — "
                      "a checkbox is a claim, evidence is the proof")
                unmet += 1
            elif g.has_evidence and g.checked:
                print(f"  MANUAL   {g.id}  {g.desc}")
                print(f"           evidence: {g.evidence[:100]}")
                manual += 1
            else:
                print(f"  UNMET    {g.id}  {g.desc}  (manual, not yet evidenced)")
                unmet += 1
            continue

        out, code = run(g.check, args.cwd)
        expectation, allow_nonzero = split_expect(g.expect)
        stated = has_expect(expectation)
        if stated and is_vacuous(expectation):
            # Refused, not downgraded. An empty EXPECT is an omission and falls
            # back to exit status; `//`, `/.*/` and `/^/` are something else —
            # an author wrote an expectation that cannot fail. Falling back to
            # the exit code would still pass `echo`, and the write-back would
            # then stamp a line reading FAIL as the evidence for a gate whose
            # text claims PASS. Refuse it where it is written.
            print(f"  REFUSED  {g.id}  {g.desc}")
            print(f"           EXPECT {g.expect!r} matches every possible output.")
            print("           An expectation that cannot fail is not an expectation.")
            unmet += 1
            continue
        elif stated:
            matched = matches(expectation, out)
        else:
            # No expectation stated: the exit code is the only signal left.
            # This is upstream's fallback, and it fails closed.
            matched = code == 0
            weak_gates.append(g.id)
        # A non-zero exit cannot pass unless the gate says so explicitly, by
        # declaring `ALLOW-NONZERO` in its EXPECT. Otherwise a crashing command
        # whose traceback happens to contain the expected substring would tick
        # its own box.
        ok = matched and (code == 0 or allow_nonzero)
        if ok:
            evidence = deciding_line(expectation if stated else "", out)
            print(f"  MET      {g.id}  {g.desc}")
            print(f"           {evidence}")
            met += 1
            if not args.dry_run:
                lines[g.line_no] = lines[g.line_no].replace("- [ ]", "- [x]", 1)
                if g.evidence_line is not None:
                    indent = re.match(r"^(\s*)", lines[g.evidence_line]).group(1)
                    lines[g.evidence_line] = f"{indent}EVIDENCE: {evidence}"
        else:
            print(f"  UNMET    {g.id}  {g.desc}")
            print(f"           expected: {expectation if stated else '(none stated - exit 0 required)'}"
                  + ("  [non-zero exit allowed]" if allow_nonzero else ""))
            print(f"           got:      {deciding_line(g.expect or '', out)}")
            if matched and code != 0:
                print(f"           NOTE: EXPECT matched but the command exited {code}. "
                      "A weak EXPECT can match a traceback; sharpen it, or "
                      "declare ALLOW-NONZERO if failure is the expected outcome.")
            elif code != 0:
                print(f"           exit code: {code}")
            unmet += 1
            if not args.dry_run:
                # Never leave a tick standing over a failed check.
                lines[g.line_no] = re.sub(r"- \[[xX]\]", "- [ ]", lines[g.line_no], count=1)
                if g.evidence_line is not None:
                    indent = re.match(r"^(\s*)", lines[g.evidence_line]).group(1)
                    lines[g.evidence_line] = f"{indent}EVIDENCE: pending"

    if not args.dry_run:
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    checked_by_command = sum(1 for g in gates if g.check is not None)
    if gates and checked_by_command == 0:
        print("\n  WARNING: not one gate in this ledger carries a CHECK. Every result\n"
              "           above is an assertion typed by hand. A ledger of manual\n"
              "           gates records what someone said, not what a command did.")
    elif gates and checked_by_command < len(gates) / 2:
        print(f"\n  NOTE: only {checked_by_command} of {len(gates)} gates carry a CHECK. The rest are\n"
              "        hand-asserted. Prefer runnable gates: every CHECK converts an\n"
              "        opinion into a command.")

    if weak_gates:
        print("\n  WEAK: these gates state no EXPECT, so only the exit code was "
              "checked:")
        for gid in weak_gates:
            print(f"        {gid}")
        print("        An outcome with no stated expectation is barely a gate. "
              "Give it an EXPECT that can only appear on success.")

    if abandoned:
        print(f"\n  ABANDONED: {len(abandoned)} gate(s) were surrendered, not met. A report\n"
              "             citing this ledger must list every one with its reason.")

    total = len(gates)
    print(f"\n  {met + manual}/{total} met "
          f"({met} by check, {manual} manual), "
          f"{unmet} unmet, {len(abandoned)} abandoned\n")
    return 0 if unmet == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
