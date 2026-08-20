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
# Any line that LOOKS like a gate but does not parse is a hard error, never a
# skip. A silently skipped gate does not just vanish: its indented CHECK and
# EXPECT lines bind to the gate above it, so one unreadable id can make a
# neighbouring gate report the wrong command's result as its own evidence.
GATE_LIKE_RE = re.compile(r"^- \[( |x|X)\]")
FIELD_RE = re.compile(r"^\s+(CHECK|EXPECT|EVIDENCE)\s*:\s*(.*)$")
ABANDON_RE = re.compile(r"^ABANDON:\s*([A-Za-z][A-Za-z0-9._-]*)\s+(.*)$")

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


def parse(path):
    lines = path.read_text(encoding="utf-8").splitlines()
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
            abandoned[m.group(1)] = m.group(2)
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
        m = FIELD_RE.match(line)
        if m and current is not None:
            key, val = m.group(1), m.group(2)
            if key == "CHECK":
                current.check = val
            elif key == "EXPECT":
                current.expect = val
            else:
                current.evidence = val
                current.evidence_line = i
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
    print(f"\n  gates: {path}\n")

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
        if stated:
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

    if weak_gates:
        print("\n  WEAK: these gates state no EXPECT, so only the exit code was "
              "checked:")
        for gid in weak_gates:
            print(f"        {gid}")
        print("        An outcome with no stated expectation is barely a gate. "
              "Give it an EXPECT that can only appear on success.")

    total = len(gates)
    print(f"\n  {met + manual}/{total} met "
          f"({met} by check, {manual} manual), "
          f"{unmet} unmet, {len(abandoned)} abandoned\n")
    return 0 if unmet == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
