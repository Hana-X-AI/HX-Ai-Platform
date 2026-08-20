---
name: hx-handoff
description: Assemble the evidence handoff package for independent validation. Required for T2 and T3. The implementer stops here.
---

# hx-handoff — evidence handoff

Required for **T2** and **T3**. Not used for T1.

This skill packages an attempt so that someone else can reproduce it. That is the
whole purpose: a handoff is not a summary of what you did, it is the material
another party needs to check whether you are right.

## The line this skill does not cross

**You stop here.**

- You do **not** launch the validator.
- You do **not** interpret, summarise, or anticipate a verdict.
- You do **not** claim acceptance, approval, closure, or sign-off.
- You do **not** proceed as though a verdict were favourable.

An implementer that hands off and then acts on its own expectation of the result
has not really handed off. The gap between handoff and verdict is where the
independence lives.

## Precondition

`hx-verify` has completed and the attempt directory carries `plan.md`,
`report.md`, `manifest.yaml`, and `library-read-receipt.yaml`.

A **FAIL**, **BLOCKED**, or **STOPPED** attempt can still be handed off, and often
should be. Independent validation of a failure is how a failure gets understood
rather than repeated.

## Procedure

### 1. Pin the target

Record what, exactly, is being validated:

- the commit or object name — resolved by object name, **never by branch tip**
- the tree object id
- a covering digest over the artefact set

A branch tip moves. An object name does not. If a validator resolves the target
by branch, the thing validated and the thing accepted can differ without anyone
noticing.

### 2. Build the digest chain

Every artefact in the attempt directory, with its SHA-256. Then a covering digest
over the set, so a single value fixes the whole package.

Record how the covering digest was computed — the exact formatting and sort
order — so the validator can reproduce it rather than trust it.

### 3. State what independent validation must reproduce

Do not just supply artefacts. Say what a validator should be able to
independently arrive at:

- each pinned identity, recomputed from the target
- each acceptance criterion, checked afresh
- each deterministic check, re-run

If you cannot say how something would be reproduced, say that too. An
unreproducible claim is a finding, and it is better raised by you than
discovered.

### 4. State the boundaries of your own work

Explicitly:

- what you verified, and by what means
- what you did **not** verify, and why
- every disclosed deviation
- every assumption that remained open

Understating your limits does not make the work look better. It makes the
handoff less useful, and it invites a verdict you will not like.

### 5. Write the handoff record

```
governance/reports/agent-runs/<agent-id>/<attempt-id>/evidence-handoff.md
```

Use `specs/_template/evidence-handoff.md` as the shape.

### 6. Stop

Report to the owner that the package is ready. Then stop.

Launching a validator is an owner act. Choosing the validator is an owner act,
and it is constrained: **an agent may not validate work it implemented, and an
implementation provider may not validate what it implemented.** That constraint
is why the handoff exists at all.

## Boundaries

Writes one file — the handoff record. Launches nothing. Claims nothing.

## Next

The owner decides. A verdict is not acceptance; acceptance is a separate owner
act taken after a verdict.
