---
name: hx-plan
description: Turn a task into a structured, reviewable plan with a declared tier and a verification strategy. Run after hx-gate, before any code is written.
---

# hx-plan — the structured plan

**P of R-P-I-V.** Produces the single artefact that `hx-execute` will work from.

The plan is a **handoff document**. It exists so the next session can start
fresh, carrying the conclusion of this one rather than its whole transcript.
Planning burns context; execution should not inherit it.

## Precondition

`hx-gate` has completed and this task's `library-read-receipt.yaml` exists. If it
does not, stop and run `hx-gate` first. Planning without the gate produces a plan
nobody may execute.

## Step 1 — interview before you write

**Do not write the plan yet.**

Surface your assumptions and put them to the owner as questions. The single
largest cause of bad agent output is an unstated assumption, not a weak model. An
assumption you name is one you cannot silently act on.

Ask about anything where two defensible readings exist: scope edges, naming,
where an artefact belongs, what happens on failure, what is deliberately out of
scope. Use the question tool so answers can be picked quickly.

Stop asking when you can state the task in one sentence and predict the shape of
the diff. Not before.

## Step 2 — declare the tier

Every plan declares its tier. See `governance/policy/task-tiering.md`.

| Tier | What it covers | Requires |
|---|---|---|
| **T1** routine | a change inside existing, already-specified structure | gate → plan → execute → verify |
| **T2** substantive | new structure, a new library, a new agent, a policy change | T1 + `hx-handoff` + independent validation |
| **T3** baseline | freezing, publishing, or accepting a baseline | T2 + contract + task packet + detached authorization envelope + owner countersignature |

**You may raise the tier. You may never lower it.** If a task looks T1 but touches
a policy, a registry, or anything that will be frozen, it is T2 or higher. When
genuinely torn, raise it and say why.

Record the tier and one sentence of justification.

## Step 3 — write the gates, BEFORE the work

**Rule zero. Gates before work.** Not in your head, not in prose, in a file:

```
${XDG_STATE_HOME:-$HOME/.local/state}/<project-id>/gates/<attempt-id>/GATES.md
```

The gates root is derived, not hardcoded: `<project-id>` is `project.id` from
`project.yaml`. A literal path baked into a skill is an operator's home
directory and a single project's name, and it silently becomes wrong for
everyone else.

The ledger lives in the **external state plane**, never in the attempt
directory. The attempt directory is immutable and its reports are append-only;
a ledger that rewrites itself on every run cannot live inside one. `hx-verify`
copies the finished ledger in and pins its digest at the end.

One gate per acceptance criterion:

```markdown
- [ ] G1: <outcome, stated as an outcome and not an activity>
  CHECK: <shell command>
  EXPECT: <substring, or /regex/, that can only appear on success>
  EVIDENCE: pending
```

Run them with:

```
python3 tests/repository/gate-check.py <path to GATES.md>
```

### Why this is in the PLAN and not in verification

A gate is written by the same agent that does the work, so it chooses its own
command and its own expectation. That is a real limit and it does not go away.
A gate proves the check *ran*; it cannot prove the check was *worth running*:

```
- [ ] G1: the entire feature is fully implemented and correct
  CHECK: echo done
  EXPECT: done
  → MET
```

That gate passes. It means nothing.

**The only defence is review, and review only works before the outcome is
known.** Gates written after the work are fitted to answers already in hand;
they measure tidiness. Gates written before it, and reviewed with the plan, are
where a weak one gets caught while strengthening it is still cheap.

So the gates are part of what you present at the review gate in Step 5. The
reviewer's question is not "did these pass" — they cannot have yet. It is:
**would I believe this outcome if this command returned that output?**

### Writing gates that are worth having

- **Outcomes, not activities.** "All six mandatory reads enumerated" is
  checkable. "Work on the gate skill" is not.
- **Make EXPECT decisive.** Match a line that can only appear on success. A
  bare `1` will cheerfully match `File "<string>", line 1` in a traceback.
- **Every number you will report needs a gate that measures it.** Numbers
  stated from memory are the most reproducible falsehood in agent reports. If a
  number matters enough to report, it matters enough to re-measure at report
  time.
- **Five to twelve gates per task.** Two means the task is under-specified;
  twenty means it should have been two tasks.
- **A gate with no EXPECT is barely a gate.** The checker falls back to exit
  status and marks it WEAK. Fix it rather than leaving it.
- **If you cannot think of a CHECK**, ask whether the outcome is observable at
  all. If it is not, sharpen the criterion — do not lower the bar.

### Abandoning a gate honestly

If a gate turns out to be impossible, do not delete it. Add:

```
ABANDON: G7 <reason>
```

A deleted gate is invisible. An abandoned one is a disclosed decision, and the
report must list it. Deleting the failing gate is the exact laziness this file
exists to catch — and it has already happened once in this repository, by
accident, within minutes of the mechanism being built.

## Step 4 — write the plan

```
governance/reports/agent-runs/<agent-id>/<attempt-id>/plan.md
```

Fixed structure, so every plan is reviewable the same way:

```markdown
# <task-id> — implementation plan

| Field | Value |
|---|---|
| Task id | |
| Specification id | |
| Agent id | |
| Tier | T1 / T2 / T3 |
| Tier justification | one sentence |
| Operational baseline | commit sha |

## Problem statement
What is wrong or missing, in the owner's terms.

## Acceptance criteria
Numbered, each one checkable. If you cannot say how a criterion would be
checked, it is not a criterion.

## Context references
Existing files the implementer must read before touching anything, and why.

## Files created or modified
A table: path, created-or-modified, why.

## Ordered task list
The sequence. Dependencies explicit.

## Verification strategy
The exact deterministic checks `hx-verify` will run. At minimum:
  bash tests/repository/validate.sh
  python3 tests/repository/test_checks.py
plus anything specific to this task. Name the command, not the intention.

## Boundaries
What this task explicitly does NOT do. Be generous here; scope creep is
prevented by writing it down, not by intending to avoid it.

## Rollback
How to undo this, exactly. If it cannot be undone, say so — that is a fact the
owner needs before approving, not after.

## Open questions
Anything the interview did not settle. An empty section is a claim; make sure
it is true.
```

## Step 5 — hold

The plan **and its gates** are a review gate. Stop and present both. Do not proceed to
`hx-execute` on your own initiative.

For T2 and T3, the plan is reviewed before execution as a matter of course. For
T1 the owner may wave it through — but that is the owner's call to make, not
yours to assume.

## Boundaries

Writes exactly two files — the plan, and the gates ledger in the external
state plane. No implementation. No commit, push, or merge.

## Next

`hx-execute`, in a fresh session.
