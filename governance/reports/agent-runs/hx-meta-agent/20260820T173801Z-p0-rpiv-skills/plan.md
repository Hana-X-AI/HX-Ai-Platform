# 20260820T173801Z-p0-rpiv-skills — implementation plan

| Field | Value |
|---|---|
| Task id | `20260820T173801Z-p0-rpiv-skills` |
| Specification id | FOUNDATION-0001 |
| Agent id | hx-meta-agent |
| Tier | **T2** |
| Tier justification | Adds a governance policy and five workflow skills; a change to how the repository governs itself is T2 by definition, not T1. |
| Operational baseline | `d05cd4ef529740c5881ffb56a2b5ea1ba4edb6df` |

## Problem statement

The repository has governance calibrated for stage-level work and nothing for
ticket-level work. Stage 6 took four days because no rule said a small task did
not require the heaviest available treatment. The owner's fourth retrospective
corrective asks for micro-milestones on a continuous Execute-Test-Validate
cycle. No such cycle exists: the repository has zero skills.

## Acceptance criteria

1. Five skills exist under `.claude/skills/`, each with a `SKILL.md`.
2. No skill is named `validate`; `hx-verify` disclaims independent validation in its own text.
3. `hx-gate` enumerates all six mandatory reads and refuses a partial receipt.
4. `hx-gate` forbids receipt reuse across agents and invocations, in its own text.
5. `hx-plan` emits every required section including a verification strategy and a declared tier.
6. `hx-execute` requires a fresh session and restates the git boundary.
7. `hx-verify` emits `report.md` and `manifest.yaml` with all required contents.
8. The tiering rule is documented and each tier names its required artefacts.
9. `bash tests/repository/validate.sh` passes 13/13.
10. `python3 tests/repository/test_checks.py` passes 42/42.
11. P-0 is closed using its own skills, producing a real attempt directory.
12. The skills are added to HX-Project-Template and its CI still passes.

## Context references

| Path | Why |
|---|---|
| `governance/policy/agent-execution-and-reporting.md` | defines the three acceptance classes the skills must not blur |
| `governance/reports/agent-runs/README.md` | the attempt-directory contract the skills must produce |
| `governance/directives/hx-sd-003-universal-library-read-gate.md` | the gate `hx-gate` implements |
| `governance/directives/hx-sd-005-independent-validation.md` | why `verify` and `validate` are different words |
| existing attempt directories | the shape `hx-verify` must match |

## Files created or modified

| Path | Action | Why |
|---|---|---|
| `.claude/skills/hx-gate/SKILL.md` | created | the Library Read Gate |
| `.claude/skills/hx-plan/SKILL.md` | created | the structured plan |
| `.claude/skills/hx-execute/SKILL.md` | created | fresh-session implementation |
| `.claude/skills/hx-verify/SKILL.md` | created | implementer verification |
| `.claude/skills/hx-handoff/SKILL.md` | created | evidence handoff |
| `governance/policy/task-tiering.md` | created | the tiering rule |
| `governance/reports/agent-runs/index.yaml` | modified | register this attempt |

## Ordered task list

1. Author the five skills.
2. Author the tiering policy.
3. Run the gate for this task and write the receipt.
4. Write this plan.
5. Run implementer verification and write the report and manifest.
6. Register the attempt in the index.
7. Port the skills to HX-Project-Template.

## Verification strategy

```
bash tests/repository/validate.sh          # expect 13 checks, 0 failures
python3 tests/repository/test_checks.py    # expect 42 passed, 0 failed
```

Plus, per criterion: five `SKILL.md` files present; no skill named `validate`;
the disclaimer string present in `hx-verify`; six mandatory reads enumerated in
`hx-gate`; the tiering policy present with the T1 independent-validation
decision recorded.

## Boundaries

This task does **not**: populate any library, specification, host, or platform
content; add MCP servers; add hooks or LSP; change any existing policy,
directive, or registry other than the report index; change the 13 checks or the
42 tests; launch a validator; claim any verdict.

## Rollback

Delete `.claude/skills/`, delete `governance/policy/task-tiering.md`, revert the
index entry, delete this attempt directory. Nothing else is touched, and nothing
committed depends on any of it.

## Open questions

None. The three owner decisions this package required — the `verify` naming, the
three-tier model, and T1 requiring no independent validation — were all approved
before authoring began.
