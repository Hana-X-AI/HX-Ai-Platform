# HX-Ai-Platform

Canonical repository identity: **HX-Ai-Platform** — the Hana-X agentic AI
engineering infrastructure repository.

Repository foundation initialization is in progress. Deployment to HXS model servers has not begun.

## Purpose

HX-Ai-Platform is the single source of truth for Hana-X: owner intent and
specifications, governance and decisions, agent contracts, the approved
technology library, host boundaries, knowledge routing, retained evidence,
and validation.

## Operating Model

Owner intent → hx-meta-agent → Owen (Ubuntu, NVIDIA, storage) → Craig (Ollama
runtime) → Quincy (model portfolio) → retained evidence handoff → Tessa
(independent validation) → owner / governance decision.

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
| tests/ | Deterministic repository validation |
| .claude/ · .github/ · .specify/ | Agent, automation, and memory control planes |

## Reference Documents

- Authoritative repository architecture and full scope:
  specs/repository-foundation/spec.md
- Identity and naming governance: governance/policy/repository-identity.md
- Operating model: governance/policy/agent-operating-model.md
- Decisions: governance/decisions/repository-foundation-decisions.md
- Deterministic validation: tests/repository/validate.sh (Stage 5)
- CI/CD standard, control registry, and the governed accepted-risk register:
  governance/directives/hx-sd-ci-001-cicd-process-standard.md,
  governance/registries/ci-control-registry.yaml,
  governance/registries/risk-register.yaml (HX-SD-CI-001 v2.4 S13.1)

## Validation

Deterministic repository validation will run from `tests/repository/validate.sh`.
