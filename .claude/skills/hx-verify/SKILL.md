---
name: hx-verify
description: Run the deterministic checks and write the retained attempt report. This is implementer verification. It is NOT independent validation.
---

# hx-verify — implementer verification

> **This skill performs IMPLEMENTER VERIFICATION.**
> **It is not independent validation, and its output may never be described as
> one.**

`governance/policy/agent-execution-and-reporting.md` defines three acceptance
classes, and they are not interchangeable:

| Class | Who performs it | What it produces |
|---|---|---|
| **Implementer verification** | the implementer, on its own work | deterministic check results |
| **Independent validation** | a separate validator, with its own Library Read Receipt and its own reproduction | a **verdict** |
| **Governance acceptance** | the owner | an **act**, taken only after a verdict |

Verbatim from that policy: *no implementer may describe its own checks as
independent validation.*

So: you may say the checks passed. You may **never** say the work is validated,
verified independently, accepted, approved, signed off, or closed. Those words
belong to other parties, and using them is not a wording slip — it is a claim of
authority you do not have.

## Inputs

- `--task-id <attempt-id>`
- `--agent-id <agent>`

## Procedure

### 1. Run the checks the plan declared

Always, at minimum:

```
bash tests/repository/validate.sh
python3 tests/repository/test_checks.py
```

Plus every command named in the plan's *Verification strategy*.

Run them. Do not reason about what they would return. A check you did not run
has no result, and reporting one as though it passed is the exact failure this
repository has already been bitten by twice.

### 2. Determine the truth state

One of: `PASS` · `FAIL` · `BLOCKED` · `STOPPED`.

- **PASS** — every declared check ran and passed, and every acceptance criterion
  in the plan is met.
- **FAIL** — a check ran and failed, or a criterion is unmet.
- **BLOCKED** — something outside your authority prevents completion. Say what,
  and say who can unblock it.
- **STOPPED** — you halted deliberately: a boundary was reached, scope grew, or
  the plan proved wrong.

A partial pass is a **FAIL**. There is no "mostly".

### Two vocabularies — they are not the same

| Where | Allowed values |
|---|---|
| the **report** truth state | `PASS` · `FAIL` · `BLOCKED` · `STOPPED` |
| the **index** `implementer_status` | `COMPLETE` · `FAIL` · `BLOCKED` · `STOPPED` |

`PASS` is correct in a report and **invalid in the index**; the `report_index`
check rejects it. A successful attempt is `PASS` in its report and `COMPLETE` in
the index. Carry both, and do not assume one word serves both places.

### 2b. Run the gates, then freeze the ledger

The gates were written by `hx-plan` before the work began and reviewed with the
plan. Run them:

```
python3 tests/repository/gate-check.py ${XDG_STATE_HOME:-$HOME/.local/state}/<project-id>/gates/<attempt-id>/GATES.md
```

**Do not edit a gate to make it pass.** If a gate is wrong, that is a finding
and it belongs in the report. If a gate is impossible, add an `ABANDON:` line
with a reason. Never delete one.

When every gate is met or honestly abandoned, **freeze the ledger**: copy
`GATES.md` into the attempt directory and record its digest in `manifest.yaml`
under `bundle_files`. From that moment it is immutable like everything else in
that directory. The working copy in the state plane stays where it is as the
mutable history.

**The gates are implementer verification too.** They were specified by the same
agent that did the work. `17/18 met` and `14/14 checks passed` look alike and
are not alike: the second is independent of the task, the first is not. Say
which is which in the report, every time.

### 3. Write the report

```
governance/reports/agent-runs/<agent-id>/<attempt-id>/report.md
```

Required contents, per the execution policy:

1. Executive outcome
2. Truth state — PASS, FAIL, BLOCKED, or STOPPED
3. Agent identity and ownership boundary
4. Provider and requested model route
5. Task, specification, and acceptance identifiers
6. Start and completion times in UTC
7. Every check run, with its actual output, and the gates ledger pasted
   with its count — N of N met, and every ABANDON line with its reason
8. Every acceptance criterion, with its result
9. Deviations from the plan, disclosed — every one, including those that turned
   out fine
10. What was **not** done, and why

Then, explicitly: **this was implementer verification; no independent validation
was performed and none is claimed.**

### 4. Write the manifest

```
governance/reports/agent-runs/<agent-id>/<attempt-id>/manifest.yaml
```

Match existing manifests under `governance/reports/agent-runs/`. Carries the
attempt identifiers, the operational baseline, the agent and provider, and a
`bundle_files` list naming every artefact in the attempt directory with its role
and digest.

### 5. Confirm the attempt directory is complete

Every task creates **exactly one** attempt directory, whatever its outcome —
PASS, FAIL, BLOCKED or STOPPED alike. It contains `report.md`, `manifest.yaml`,
and `library-read-receipt.yaml` where the gate completed, plus `plan.md`.

**A task without a report is incomplete and cannot be handed off or accepted.**
A failed task with a good report is finished work. A successful task with no
report is not.

### 6. Re-run the validator last

```
bash tests/repository/validate.sh
```

The artefacts you just wrote are themselves subject to the repository's checks.
`report_index`, `receipts`, and `evidence_paths` all read them. If writing your
report broke a check, that is your defect and it is still yours to fix.

## Append-only

Reports are append-only after handoff. A correction requires a new attempt, or
an amendment clearly linked to the original. Never edit, delete, or backdate a
terminalised record.

## Next

- **T1** — done. Report to the owner.
- **T2 or T3** — `hx-handoff`.
