---
name: hx-gate
description: Complete the Library Read Gate and author this task's own Library Read Receipt. Run this before any execution. No library read, no execution.
---

# hx-gate — the Library Read Gate

**R of R-P-I-V.** Not generic research. This is the mandatory gate defined in
HX-SD-003 and `governance/policy/agent-execution-and-reporting.md`.

> No task execution may begin until the applicable local technology libraries,
> manifests, source locks, and required retained references have been read and
> recorded in the task's Library Read Receipt.

A task moves Assigned → Library review → **Ready** only by completing this gate.
Skipping it is not a shortcut; it is a task that cannot be handed off.

## Inputs

- `--task-id <attempt-id>` — format `<yyyymmddTHHMMSSZ>-<task-slug>`
- `--agent-id <agent>` — must appear in `governance/registries/agent-catalog.yaml`
- `--spec <specification-id>` — the active specification

## Your own receipt, and only your own

**One agent's receipt cannot satisfy another agent's gate.** A receipt may not be
reused across agents, across invocations, or from an earlier attempt of the same
task. If a prior receipt exists, read it for context if you wish, but author your
own from your own reads.

If you did not read it in this invocation, it does not go in your receipt.

## Procedure

### 1. Resolve the baseline

```
git rev-parse HEAD
```

Record it as `operational_baseline`. Every digest in this receipt is computed
against the repository as it stands at that commit. A receipt whose digests
cannot be resolved against its own baseline is worthless — that failure is real,
and it is what the `receipts` check exists to catch.

### 2. Read the six mandatory paths, in order

1. `AGENTS.md`
2. `.specify/memory/constitution.md`
3. `knowledge/instructions.md`
4. the active specification and the task
5. every applicable `library/technologies/<technology>/README.md`
6. every applicable `library.yaml`

Also read `CLAUDE.md` and `.claude/AGENTS.md`.

"Applicable" means: a technology this task touches, reads, configures, or relies
on. When in doubt, read it. Over-reading costs tokens; under-reading costs a
false receipt.

### 3. Record every read

For each path: its repository-relative path, its SHA-256 as of the baseline, and
its role. Roles already in use: `agent-instructions`, `specification`,
`library-readme`, `library-manifest`, `source-lock`, `retained-reference`.

### 4. Write the receipt

```
governance/reports/agent-runs/<agent-id>/<attempt-id>/library-read-receipt.yaml
```

Match the shape of existing receipts under `governance/reports/agent-runs/`.
Required: `schema: library-read-receipt@1`, then a `receipt` block carrying
`agent_id`, `task_id`, `specification_id`, `mode`, `review_utc`,
`operational_baseline`, and `reviewed_libraries`; then `pre_creation_reads`.

`reviewed_libraries` must name only libraries present in
`library/catalog/index.yaml`. Naming an uncatalogued library fails the
`catalog_membership` check, which is the intent.

### 5. Verify before you claim the gate

```
bash tests/repository/validate.sh
```

`receipts` and `catalog_membership` must both pass. If either fails, the gate is
not complete — fix the receipt, do not proceed.

## Fail closed

Stop **BLOCKED** and write nothing further if:

- any mandatory path is missing or unreadable
- a library this task touches is absent from the catalog
- you cannot resolve the baseline
- you are asked to reuse another receipt

A partial receipt is worse than no receipt: it asserts a gate was completed when
it was not, and nothing downstream can tell the difference.

## Boundaries

Reads only. This skill writes exactly one file — the receipt. It does not plan,
implement, commit, or push.

## Next

`hx-plan`.
