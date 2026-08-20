# Task Tiering

Status: ACCEPTED — OWNER DIRECTIVE
Decision owner: Hana-X CAIO
Date: 2026-08-20

## Why this exists

Stage 6 took four days. It produced a contract, a task packet, a detached
authorization envelope, a validator suite, an independent verdict, and an owner
acceptance record. For freezing a foundation that was correct.

It was applied because **nothing said it did not have to be.** There was one
level of governance, so every task got the heaviest one available.

That failure runs both ways. Baseline-grade ceremony on a routine change wastes
days. Routine treatment of a baseline change skips the gate that catches a
mistake before it is frozen. This policy separates the two.

## The three tiers

### T1 — routine

A change **inside existing, already-specified structure.** The shape of the
repository does not change; content within an established shape does.

Examples: populating a declared library; adding a reference to an existing
library; correcting a report; editing documentation that no check binds.

**Requires:** `hx-gate` → `hx-plan` → `hx-execute` → `hx-verify`.

**Does not require independent validation.** *(Owner decision, 2026-08-20.)*

Implementer verification is sufficient at T1 because the deterministic checks
are themselves independent of the implementer: 13 repository checks and 42 unit
tests, authored separately, run identically for everyone, and enforced in CI on
every push. A T1 change that passes them has been checked by something that did
not write it.

### T2 — substantive

**New structure**, or a change to how the repository governs itself.

Examples: a new technology library; a new agent contract or registry entry; a
change to a policy, directive, or standard; a change to the checks themselves; a
new specification.

**Requires:** everything in T1, plus `hx-handoff` and **independent
validation**.

Independent validation is required here because the deterministic checks no
longer provide independence. A task that adds structure also decides what the
checks will look at, and a task that changes a check decides what "passing"
means. Something outside the work must look at it.

### T3 — baseline

**Freezing, publishing, or accepting a baseline.**

Examples: a frozen commit; a stage closure; publication to a remote; marking a
release; owner acceptance of a verdict.

**Requires:** everything in T2, plus a contract, a task packet, a **detached
authorization envelope**, and owner countersignature before execution.

T3 is where a mistake stops being editable. A baseline is what everything after
it is measured against, so the cost of getting it wrong is not the cost of the
change — it is the cost of everything built on it. The envelope exists because a
task must not be able to authorise itself.

## Declaring the tier

**Every plan declares its tier, with one sentence of justification.**

- An implementer **may raise** a tier.
- An implementer **may never lower** one.
- When genuinely torn, raise it and record why.

Lowering is an owner act. The reason is structural: the implementer benefits
from a lower tier — less work, fewer gates — so it is the party least able to
judge impartially.

## Tier is decided by consequence, not by size

A one-line change to a policy file is **T2**. A thousand-line library population
is **T1**.

The question is never "how much work is this?" It is:

> **If this is wrong, what does it take to find out, and what does it take to
> undo?**

- Found by an existing check, undone by editing a file → **T1**
- Needs someone else to look, or changes what the checks see → **T2**
- Found only after other work is built on it → **T3**

## What tiering does not relax

Every tier, without exception:

- the Library Read Gate, with the task's own fresh receipt
- exactly one attempt directory, whatever the outcome
- a retained report — a task without one is incomplete
- no agent validates its own work
- no secrets in any artefact
- no commit, push, or merge without explicit owner direction
- absence is never permission

Tiering changes **how much review a change attracts.** It never changes whether
the work is recorded, whether the gate was passed, or who may claim what.

## Relationship to the skills

| Tier | `hx-gate` | `hx-plan` | `hx-execute` | `hx-verify` | `hx-handoff` | Independent validation | Envelope |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| T1 | ● | ● | ● | ● | — | — | — |
| T2 | ● | ● | ● | ● | ● | ● | — |
| T3 | ● | ● | ● | ● | ● | ● | ● |

## Review

This policy is reviewed after the repository-population phase completes. The
question to ask then is empirical, not theoretical: **did any T1 change turn out
to need independent validation?** If one did, the boundary is in the wrong place
and this policy moves it.
