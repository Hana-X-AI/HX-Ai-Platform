# Gates: P-0 — author the R-PIV skills

Scope: every acceptance criterion in plan.md, restated as a runnable check.
Written after the fact, which is itself a deviation (see D-6). From P-1 the
gates file is written BEFORE work begins.

- [x] G1: five skills exist, each with a SKILL.md
  CHECK: ls .claude/skills/*/SKILL.md | wc -l
  EXPECT: 5
  EVIDENCE: 5

- [x] G2a: no skill is named validate
  CHECK: ls .claude/skills/ | grep -cx validate || echo "0 named validate"
  EXPECT: 0 named validate
  EVIDENCE: 0 named validate

- [x] G2b: hx-verify disclaims independent validation in its own text
  CHECK: grep -c 'It is not independent validation' .claude/skills/hx-verify/SKILL.md
  EXPECT: 1
  EVIDENCE: 1

- [x] G3a: hx-gate enumerates six mandatory reads
  CHECK: sed -n '/### 2. Read the six mandatory paths/,/^### 3/p' .claude/skills/hx-gate/SKILL.md | grep -cE '^[1-6]\.'
  EXPECT: 6
  EVIDENCE: 6

- [x] G3b: hx-gate refuses a partial receipt
  CHECK: grep -c 'A partial receipt is worse than no receipt' .claude/skills/hx-gate/SKILL.md
  EXPECT: 1
  EVIDENCE: 1

- [x] G4: hx-gate forbids receipt reuse across agents
  CHECK: grep -c "cannot satisfy another agent's gate" .claude/skills/hx-gate/SKILL.md
  EXPECT: 1
  EVIDENCE: 1

- [x] G5: hx-plan requires a declared tier and a verification strategy
  CHECK: grep -c '^## Verification strategy' .claude/skills/hx-plan/SKILL.md && grep -c 'Every plan declares its tier' .claude/skills/hx-plan/SKILL.md
  EXPECT: 1
  EVIDENCE: 1

- [x] G6: hx-execute requires a fresh session and restates the git boundary
  CHECK: grep -c 'No commit, push, or merge without explicit owner direction' .claude/skills/hx-execute/SKILL.md
  EXPECT: 1
  EVIDENCE: 1

- [x] G7: this attempt directory carries all four required artefacts
  CHECK: ls governance/reports/agent-runs/hx-meta-agent/*-p0-rpiv-skills/ | grep -cE 'report.md|manifest.yaml|plan.md|library-read-receipt.yaml'
  EXPECT: 4
  EVIDENCE: 4

- [x] G8: the tiering policy records the T1 independent-validation decision
  CHECK: grep -c 'Does not require independent validation' governance/policy/task-tiering.md
  EXPECT: 1
  EVIDENCE: 1

- [x] G9: the repository validator passes every check
  CHECK: bash tests/repository/validate.sh 2>&1 | tail -3
  EXPECT: /Checks executed: 13 \| failures: 0/
  EVIDENCE: Checks executed: 13 | failures: 0

- [x] G10: the unit suite passes
  CHECK: python3 tests/repository/test_checks.py 2>&1 | tail -2
  EXPECT: /51 passed, 0 failed/
  EVIDENCE: test_checks: 51 passed, 0 failed

- [x] G11: this attempt is registered in the report index exactly once
  CHECK: python3 tests/repository/lib/../../../tests/repository/gate-helpers/count-index-entries.py p0-rpiv-skills
  EXPECT: INDEX-ENTRIES=1
  EVIDENCE: INDEX-ENTRIES=1

- [ ] G12: the skills are ported to HX-Project-Template
  CHECK: ls /home/hxsa/HX-Project-Template/.claude/skills/*/SKILL.md 2>/dev/null | wc -l
  EXPECT: 5
  EVIDENCE: pending

- [x] G13: this gates file still declares every gate the plan required
  CHECK: python3 -c "import sys;n=sum(1 for l in open(sys.argv[1]) if l.startswith('- ['));print(f'GATE-COUNT={n}')" /home/hxsa/.local/state/hx-ai-platform/gates/20260820T173801Z-p0-rpiv-skills/GATES.md
  EXPECT: GATE-COUNT=19
  EVIDENCE: GATE-COUNT=19

ABANDON: G12 The template port is a change to a different repository and is its own bounded package. Deferred, not done. Recorded here rather than deleted, because deleting a failing gate is the exact laziness this file exists to catch — and it already happened once in this attempt by accident.

- [x] G14: an empty EXPECT can no longer match everything
  CHECK: grep -c 'empty EXPECT falls back to exit code' tests/repository/test_checks.py
  EXPECT: 1
  EVIDENCE: 1

- [x] G15: the gate checker itself is under regression test
  CHECK: grep -c 'def test_gate_check' tests/repository/test_checks.py
  EXPECT: 1
  EVIDENCE: 1

- [x] G16: the WORKING ledger lives in the external state plane, not in the attempt directory
  CHECK: test -f /home/hxsa/.local/state/hx-ai-platform/gates/20260820T173801Z-p0-rpiv-skills/GATES.md && echo WORKING-LEDGER-EXTERNAL=yes
  EXPECT: WORKING-LEDGER-EXTERNAL=yes
  EVIDENCE: WORKING-LEDGER-EXTERNAL=yes

- [x] G17: the frozen ledger in the attempt directory is declared in the manifest with a digest
  CHECK: python3 -c "import yaml;m=yaml.safe_load(open('governance/reports/agent-runs/hx-meta-agent/20260820T173801Z-p0-rpiv-skills/manifest.yaml'));e=[x for x in m['bundle_files'] if x['path'].endswith('GATES.md')];print('LEDGER-PINNED=yes' if e and e[0].get('byte_sha256') else 'LEDGER-PINNED=no')"
  EXPECT: LEDGER-PINNED=yes
  EVIDENCE: LEDGER-PINNED=yes
