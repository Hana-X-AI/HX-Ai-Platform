# HX-Ai-Platform

Canonical repository identity: **HX-Ai-Platform** — the Hana-X agentic AI
engineering infrastructure repository.

The repository foundation is closed: frozen, independently validated, and
accepted by the owner. Deployment to HXS model servers has not begun.

## Purpose

HX-Ai-Platform is the single source of truth for Hana-X: owner intent and
specifications, governance and decisions, agent contracts, the approved
technology library, host boundaries, knowledge routing, retained evidence,
and validation.

## Operating Model

Owner intent → hx-meta-agent → Owen (Ubuntu, NVIDIA, storage) → Craig (Ollama
runtime) → Quincy (model portfolio) → retained evidence handoff → Tessa
(independent validation) → owner / governance decision.

No agent validates its own work. An implementer performs *implementer
verification*; only a separate validator with its own Library Read Receipt and
its own reproduction issues a verdict; and a verdict is not acceptance —
acceptance is an owner act taken after one.

## How work is done here

Every task runs the same four steps, each with a skill under `.claude/skills/`:

| Step | Skill | Produces |
|------|-------|----------|
| Read gate | `hx-gate` | the task's own Library Read Receipt |
| Plan | `hx-plan` | the plan **and** its acceptance gates, before any work |
| Implement | `hx-execute` | the change, in a fresh session, from the plan alone |
| Verify | `hx-verify` | the retained report and manifest |

`hx-handoff` assembles the evidence package when independent validation is
required.

**How much governance a change attracts is set by its consequence, not its
size** — see `governance/policy/task-tiering.md`. A one-line policy change is
T2; a thousand-line library population is T1. A tier may be raised by an
implementer and never lowered.

Acceptance criteria are written as runnable gates before the work begins, and
executed by `tests/repository/gate-check.py`. A ticked box whose evidence still
reads `pending` counts as unmet: a checkbox is a claim, evidence is the proof.
Gates are implementer verification — they are specified by the same agent that
does the work, which is why they are reviewed with the plan, before the outcome
is known.

## Architecture

| Plane | Role |
|-------|------|
| governance/ | Policy, decisions, registries, directives, provenance, operations, reports |
| specs/ | Authoritative specifications and templates |
| knowledge/ | Agent knowledge-routing instructions |
| library/ | Governed local technology knowledge libraries |
| platform/ | Desired-state implementation plane (reviewed tooling, configuration, implementation assets) |
| servers/ | Authoritative per-server record plane (verified inventory, roles, records) |
| evidence/ | Retained machine evidence (host / mission / attempt) |
| tests/ | Deterministic repository validation, the gate unit tests, and the acceptance-gate checker |
| .claude/ | Agent contracts and the task workflow skills |
| .github/ · .specify/ | Automation and memory control planes |

## Reference Documents

- Authoritative repository architecture and full scope:
  specs/repository-foundation/spec.md
- Identity and naming governance: governance/policy/repository-identity.md
- Operating model: governance/policy/agent-operating-model.md
- Execution and reporting, and the three acceptance classes:
  governance/policy/agent-execution-and-reporting.md
- Task tiering: governance/policy/task-tiering.md
- Decisions: governance/decisions/repository-foundation-decisions.md
- CI/CD standard, control registry, and the governed accepted-risk register:
  governance/directives/hx-sd-ci-001-cicd-process-standard.md,
  governance/registries/ci-control-registry.yaml,
  governance/registries/risk-register.yaml (HX-SD-CI-001 v2.4 S13.1)

## Validation

Deterministic repository validation runs from `tests/repository/validate.sh`,
with the gate unit suite in `tests/repository/test_checks.py`. Both run in CI on
every push and pull request, and `hx-aggregate-gate` is a required status check
on `main`.

```bash
bash tests/repository/validate.sh
python3 tests/repository/test_checks.py
```

The frozen foundation baseline is identified in the external closure
attestation, not in this repository. That is deliberate: no repository file
holds the frozen commit, its tree object, or its covering inventory digest.
