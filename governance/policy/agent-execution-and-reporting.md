# Agent Execution and Reporting

Status: ACCEPTED — OWNER DIRECTIVE
Decision owner: Hana-X CAIO
Date: 2026-08-18

## Lifecycle

Assigned → Library review → Ready → Execute → Implementer verification → Report → Evidence handoff → Tessa independent validation → Governance decision

Three distinct acceptance classes:

1. Implementer verification — deterministic checks performed by the
   implementer as part of its own task execution. Bootstrap-stage structural
   checks are implementer verification.
2. Independent validation — a separate Tessa attempt with her own Library
   Read Receipt, independent reproduction, evidence review, and a PASS,
   FAIL, BLOCKED, or STOPPED verdict.
3. Governance acceptance — the owner / governance decision, taken only after
   Tessa's verdict.

Neither DeepSeek nor any other implementer may describe its own checks as independent validation.

## Library Read Gate

No task execution may begin until the applicable local technology libraries,
manifests, source locks, and required retained references have been read and
recorded in the task's Library Read Receipt.

An agent may move from Assigned to Execute only through Library review →
Ready.

For every task, the assigned agent must read:

1. AGENTS.md
2. .specify/memory/constitution.md
3. knowledge/instructions.md
4. the active specification and task
5. every applicable library/technologies/<technology>/README.md
6. every applicable library.yaml
7. every applicable source-lock.yaml
8. relevant retained references or pinned source material required by the
   task

And must record a Library Read Receipt containing:

- agent identity;
- task identifier;
- technology libraries reviewed;
- files read;
- upstream version or revision from each source lock;
- verification status;
- UTC review time;
- conflicts, stale sources, missing sources, or unresolved questions.

Fail-closed stop conditions — the agent must stop before mutation when:

- an applicable library is missing;
- a required source lock is absent or malformed;
- required knowledge is stale, mismatched, or unverified;
- library guidance conflicts with higher authority;
- the task requires knowledge that has not been retained.

A failed gate produces a BLOCKED report. Silence is not an acceptable
outcome.

The gate is per-task and per-agent. The agent must read the applicable
libraries before every task, even if it read the same library during an
earlier task or session. Prior memory is not evidence of a current review.
Use only applicable libraries; do not indiscriminately load unrelated
technology knowledge.

Applicability is universal: the Meta-Agent, Owen, Craig, Quincy, Tessa, every
temporary implementation or validation agent, every native subagent, and
every provider process, including Kimi and DeepSeek.

One agent's Library Read Receipt cannot satisfy another agent's gate. A
parent agent's review cannot satisfy a subagent's gate. A prior task's review
cannot satisfy a new task's gate. A prior session's memory cannot satisfy the
current task's gate. Planning, implementation, remediation, audit, and
independent validation are all task execution and require the gate. Tessa
must independently read the same applicable library knowledge before
validation; she may not rely solely on the implementer's receipt.

Final policy statement:

- No library review → no execution.
- No individual Library Read Receipt → no completed agent task.
- No retained report → no handoff.
- No independent validation receipt → no acceptance.

## Report-Out Contract

Every assigned task terminates in a retained agent report with PASS, FAIL,
BLOCKED, or STOPPED status. A task without a report is incomplete and cannot
be handed off or accepted.

Every task — including tasks that PASS, FAIL, are BLOCKED, or are stopped —
creates one immutable attempt directory:

governance/reports/agent-runs/<agent-id>/<attempt-id>/

Attempt id format:

<yyyymmddTHHMMSSZ>-<task-slug>

Each attempt directory contains report.md and manifest.yaml, and report.html
when the output is intended for executive or broader human review. Exported
or shareable report files follow the naming:

<agent-id>_<provider-model>_<yyyymmdd_hhmm>_<task-slug>.<ext>

The report must contain:

1. Executive outcome
2. Truth state: PASS, FAIL, BLOCKED, or STOPPED
3. Agent identity and ownership boundary
4. Provider and requested model route
5. Task, specification, and acceptance identifiers
6. Start and completion times in UTC
7. Authority and instructions reviewed
8. Complete Library Read Receipt
9. Preconditions and entry-gate results
10. Actions performed
11. Commands executed, with secrets redacted
12. Files created or changed
13. Validation and acceptance results
14. Evidence paths and hashes where appropriate
15. Decisions, assumptions, blockers, and deviations
16. Rollback status
17. Explicit unsupported claims or unavailable evidence
18. Handoff recipient and exact next action

## Report and Evidence Boundary

- governance/reports/agent-runs/ contains durable, human-reviewable reports
  suitable for Git review and controlled sharing.
- evidence/<host>/<mission-id>/<attempt-id>/ contains machine-generated
  execution evidence.
- Reports reference evidence by repository-relative path; they do not
  duplicate large raw output.
- Reports and evidence must never contain API keys, tokens, passwords,
  private keys, authorization headers, or secret-bearing environment output.
- An implementer must not modify or overwrite Tessa's report.
- Tessa creates a new independent attempt directory.
- Reports are append-only after handoff. Corrections require a new attempt or
  a clearly linked amendment.

## Meta-Agent Enforcement

The Meta-Agent must enforce the sequence: Assigned → applicable libraries
identified → Library Read Receipt created → knowledge gate passed → task
routed for execution → evidence retained → agent report created → handoff
authorized. The Meta-Agent must refuse routing when any stage is missing, and
must refuse to route a task forward without a completed Library Read Receipt,
a retained agent report, evidence paths, and an explicit handoff.

Tessa must fail acceptance when an implementer lacks a valid Library Read
Receipt, a required source was not reviewed, a source lock was missing or
mismatched, or the report cannot identify which knowledge governed execution.

## Report Index Contract

governance/reports/agent-runs/index.yaml registers every retained report
with: attempt_id, agent_id, task_id, specification_id, provider, model,
status, started_at, completed_at, report_path, evidence_path, handoff_to,
supersedes, notes. No report is acceptance evidence without an explicit
status. Invented historical runs are never populated.

## Subagents

Before invoking a native subagent, its task definition must identify:
applicable libraries; required files; required source revisions; receipt
path; report path; stop conditions. The subagent performs and records its own
read; the parent may review the receipt but may not manufacture it.
