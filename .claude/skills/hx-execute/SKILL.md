---
name: hx-execute
description: Implement an approved plan in a fresh session. Takes a plan path and nothing else.
---

# hx-execute — implementation

**I of R-P-I-V.** Takes one input: the path to an approved plan.

## Run this in a fresh session

Deliberately. The plan carries everything you need; the planning conversation
does not need to come with it. A session that planned for an hour and then
implements is working at the far end of its context, where models degrade. Start
clean and read the plan.

If you find yourself needing context the plan does not carry, that is a defect in
the plan. Say so, and stop. Do not reconstruct it by guessing — an implementer
filling gaps by inference is exactly what the plan exists to prevent.

## Inputs

- `--plan <path>` — `governance/reports/agent-runs/<agent-id>/<attempt-id>/plan.md`

## Procedure

1. **Read the plan in full**, then read every file listed under *Context
   references* before touching anything.
2. **Confirm the baseline.** `git rev-parse HEAD` must match the plan's
   `operational_baseline`. If it has moved, stop and report: the plan was made
   against a repository that no longer exists.
3. **Work the ordered task list**, in order. Do not reorder to suit convenience.
4. **Stay inside the boundaries.** If the work seems to require something the
   plan lists as out of scope, stop and report. Scope grows through a new plan,
   never through an implementer's judgement mid-task.
5. **Record absence as absence.** If an expected artefact is not there, record
   that it is not there, together with the inspection that established it. Never
   fabricate, and never quietly create it to make a check pass.

## Binding, without exception

- **No commit, push, or merge without explicit owner direction.** Leave the work
  in the working tree and say it is ready.
- **No secrets in any artefact** — not in code, logs, reports, evidence, commit
  messages, command arguments, or shell history.
- **You do not validate your own work.** `hx-verify` performs implementer
  verification. That is a different thing from validation, and the distinction is
  not cosmetic — see `hx-verify`.
- **No Ghost Protocol, no deployment, no host contact** unless the plan names it
  and the tier authorises it.

## When something goes wrong

Do not fix it silently. Two things are worth more than the fix:

1. **Report it**, with what you observed rather than what you concluded.
2. **Ask what would have prevented it.** A rule that was missing, a plan section
   that was thin, a check that did not exist. That answer is worth more than the
   patch, because it stops the next occurrence rather than this one.

Every defect is an opportunity to improve the system. Take it.

## Boundaries

Implements the plan. Does not verify, report, hand off, commit, or push.

## Next

`hx-verify`.
