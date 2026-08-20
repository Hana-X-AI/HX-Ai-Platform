# Gates: R-2 — tiered library abstracts

Authored-UTC: 2026-08-20T19:33:46Z
Authored-Against: 7eecdecc8ec598858d109a6b2f9a1ef19aa555f1

Scope: give every catalogued library a checkable abstract and overview, and a
deterministic check that a stale one cannot pass. Written BEFORE the work, which
is what P-0's ledger could not say.

The risk this design exists to answer: a stale abstract is worse than none,
because the gate would then trust a lie. Every tier therefore pins the digest of
what it summarises, and drift is a hard failure rather than a judgement call.

- [x] G1: every catalogued library carries an abstract and an overview
  CHECK: python3 -c "import yaml,os;d=yaml.safe_load(open('library/catalog/index.yaml'));n=sum(1 for l in d['libraries'] if os.path.isfile(f\"library/{l['dir']}/abstract.md\") and os.path.isfile(f\"library/{l['dir']}/overview.md\"));print(f'TIERED={n}/{len(d[\"libraries\"])}')"
  EXPECT: TIERED=8/8
  EVIDENCE: TIERED=8/8

- [x] G2: every tier declares what it summarises, with digests
  CHECK: python3 tests/repository/gate-helpers/tier-provenance.py
  EXPECT: TIERS-WITH-PROVENANCE=16/16
  EVIDENCE: TIERS-WITH-PROVENANCE=16/16

- [x] G3: a stale abstract is a hard failure, not a warning
  CHECK: grep -c 'a tier whose source changed is STALE' tests/repository/test_checks.py
  EXPECT: 1
  GATE-AMENDED: >-
    The original CHECK grepped the SUITE OUTPUT for the case name. Passing tests
    do not print their names, so it could never match however correct the code
    was. Repointed at the test SOURCE, which is where the property actually
    lives. The criterion is unchanged; only the thing measured is. Disclosed
    rather than silently edited, because editing a gate to make it pass is what
    hx-verify forbids.
  EVIDENCE: 1

- [x] G4: the drift check is wired into the validator
  CHECK: grep -c library_tiers tests/repository/validate.sh
  EXPECT: 1
  EVIDENCE: 1

- [x] G5: abstracts are short enough to be cheap to read
  CHECK: python3 tests/repository/gate-helpers/tier-budget.py
  EXPECT: BUDGET-OK
  EVIDENCE: BUDGET-OK

- [x] G6: the Library Read Gate is NOT weakened by this change
  CHECK: git diff --name-only 7eecdecc8ec598858d109a6b2f9a1ef19aa555f1..HEAD -- governance/directives/hx-sd-003-universal-library-read-gate.md governance/policy/agent-execution-and-reporting.md | wc -l
  EXPECT: 0
  EVIDENCE: 0

- [x] G7: the repository validator passes with the new check
  CHECK: bash tests/repository/validate.sh 2>&1 | tail -3
  EXPECT: /Checks executed: 15 \| failures: 0/
  EVIDENCE: Checks executed: 15 | failures: 0

- [x] G8: the unit suite passes and covers the new check
  CHECK: python3 tests/repository/test_checks.py 2>&1 | tail -2
  EXPECT: /passed, 0 failed/
  EVIDENCE: test_checks: 71 passed, 0 failed

- [x] G9: the authoritative tree declares every new path
  CHECK: python3 tests/repository/gate-helpers/tree-drift.py
  EXPECT: TREE-DRIFT=0
  EVIDENCE: TREE-DRIFT=0

- [x] G10: no tier contains credential-shaped material
  CHECK: grep -rlE 'sk-[A-Za-z0-9_-]{20,}|ghp_|github_pat_|AKIA[0-9A-Z]{16}' library/*/*/abstract.md library/*/*/overview.md 2>/dev/null | wc -l
  EXPECT: 0
  EVIDENCE: 0
