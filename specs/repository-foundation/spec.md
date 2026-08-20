---
id: FOUNDATION-0001
title: Repository foundation (bootstrap)
status: In Progress — Stage 6 of 6; in execution under contract 1.3.0
version: 1.0.0
ratified: 2026-08-18
---

# FOUNDATION-0001 — Repository foundation (bootstrap)

## Owner Intent

Establish the professional, specification-driven foundation of the
HX-Ai-Platform repository: canonical structure, governance, agent contracts,
a governed local knowledge library, a universal Library Read Gate, agent
report-out, host boundaries, a future HXS-4 audit charter, specification
templates, deterministic validation, and bootstrap records. The foundation is
created and validated locally in owner-approved stages; the owner reviews
each stage before the next begins and before any publication.

## Scope

- Canonical repository structure and root controls (Stage 1).
- Governance policies, decisions, registries, directives, backlog,
  provenance, and operations charters (Stage 2).
- Permanent agent contracts with the universal Library Read Gate and the
  Report-Out Contract (Stage 2).
- Host boundaries: the platform/ desired-state plane and the servers/
  authoritative record plane, without fabricated host state (Stage 2).
- Governed local knowledge library with bounded source acquisition
  (Stage 3).
- Reporting plane, evidence layout, receipts, and specification templates
  (Stage 4).
- Deterministic repository validator (Stage 5).
- Bootstrap attempt records and independent-validation handoff (Stage 6).

## Authoritative Repository Architecture

This section is the single authoritative detailed tree of the repository; no
competing structure definitions are permitted (ADR-0002).

Plane semantics: platform/ is the desired-state implementation plane
(reusable native Bash/SSH tooling, configuration, installation logic,
validation helpers, host-targeted implementation assets; no fabricated
as-built claims). servers/ is the authoritative per-server record plane
(verified inventory, intended role, approved assignments, discovery results,
configuration records, links to retained evidence; unknown or unverified
facts remain null, pending, or explicitly unverified). No Ansible content may
appear in either plane.

```
/opt/HX-Ai-Platform/
├── .claude/                                       [S2]
│   ├── AGENTS.md                                  [S2]
│   └── agents/
│       ├── hx-meta-agent.md                       [S2]
│       ├── owen-ubuntu-platform.md                [S2]
│       ├── craig-ollama.md                        [S2]
│       ├── quincy-model-portfolio.md              [S2]
│       └── tessa-independent-validation.md        [S2]
│   └── skills/                                    [P0 — the task workflow]
│       ├── hx-gate/
│       │   └── SKILL.md                           [P0]
│       ├── hx-plan/
│       │   └── SKILL.md                           [P0]
│       ├── hx-execute/
│       │   └── SKILL.md                           [P0]
│       ├── hx-verify/
│       │   └── SKILL.md                           [P0]
│       └── hx-handoff/
│           └── SKILL.md                           [P0]
├── .coderabbit.yaml                                [S5]
├── .github/                                       [S2]
│   ├── CODEOWNERS                                 [S5]
│   ├── copilot-instructions.md                    [S2]
│   ├── pull_request_template.md                   [S2]
│   └── workflows/                                 [S5]
│       └── ci.yml                                 [S5]
├── .specify/                                      [S2]
│   └── memory/
│       └── constitution.md                        [S2]
├── evidence/                                      [S4]
│   ├── README.md                                  [S4]
│   ├── hxs-cp/                                    [S4; Stage 3, amendment, and blocked Stage 4 attempt evidence imported S4; Stage 4 final, Stage 5A, and Stage 5B external evidence imported S6; bootstrap evidence S6]
│   │   └── repository-foundation/                 [S4 mission dir; attempt-shaped evidence dirs; Stage 6 imports and observation records S6]
│   │       ├── 20260818T101138Z-stage3-library-population/ [S3 attempt evidence; imported S4; reconciled S6]
│   │       ├── 20260818T115121Z-stage4-reporting-evidence-templates-r2/ [S4 blocked-attempt evidence; imported S4; reconciled S6]
│   │       ├── 20260818T115121Z-stage4-reporting-evidence-templates-r3/ [S4 blocked-attempt evidence; imported S4; reconciled S6]
│   │       ├── 20260818T124500Z-stage3-schema-generalization/ [S3 corrective-amendment attempt evidence; imported S4; reconciled S6]
│   │       ├── 20260818T171623Z-stage4-reporting-evidence-templates/ [S6 — Stage 4 final external packet, invocation captures, and findings imported byte-identically]
│   │       │   ├── findings/                      [S6 — register and F1 addendum relocated beneath the originating attempt per their recorded provenance]
│   │       │   │   ├── F1-receipt-path-addendum.yaml [S6]
│   │       │   │   └── findings-register.yaml     [S6]
│   │       │   ├── session/                       [S6 — Stage 4 final invocation captures]
│   │       │   │   ├── exit-code.txt              [S6]
│   │       │   │   ├── stderr.log                 [S6]
│   │       │   │   └── stdout.log                 [S6]
│   │       │   ├── import-manifest.yaml           [S6 — import closure record authored by Stage 6]
│   │       │   ├── owner-authorization.sha256     [S6]
│   │       │   ├── owner-authorization.yaml       [S6]
│   │       │   ├── path-manifest.yaml             [S6]
│   │       │   ├── task-packet.md                 [S6]
│   │       │   ├── task-packet.sha256             [S6]
│   │       │   ├── validate-packet.py             [S6]
│   │       │   └── validation-results.json        [S6]
│   │       ├── 20260818T220522Z-stage5a-cicd-implementation/ [S6 — Stage 5A external packet, erratum boundary, and invocation captures imported byte-identically]
│   │       │   ├── session/                       [S6 — Stage 5A invocation captures]
│   │       │   │   ├── exit-code.txt              [S6]
│   │       │   │   ├── stderr.log                 [S6]
│   │       │   │   └── stdout.log                 [S6]
│   │       │   ├── erratum-boundary-1.md          [S6]
│   │       │   ├── erratum-boundary-1.sha256      [S6]
│   │       │   ├── import-manifest.yaml           [S6]
│   │       │   ├── owner-authorization.sha256     [S6]
│   │       │   ├── owner-authorization.yaml       [S6]
│   │       │   ├── path-manifest.yaml             [S6]
│   │       │   ├── SHA256SUMS                     [S6]
│   │       │   ├── task-packet.md                 [S6]
│   │       │   ├── task-packet.sha256             [S6]
│   │       │   ├── validate-packet.py             [S6]
│   │       │   └── validation-results.json        [S6]
│   │       ├── 20260819T001414Z-stage5b-github-control-plane/ [S6 — superseded Stage 5B contract 1.2.0 packet retained unmodified, with i01 invocation captures]
│   │       │   ├── session/                       [S6]
│   │       │   │   └── 20260819T001414Z-stage5b-github-control-plane-i01/ [S6]
│   │       │   │       ├── invocation-metadata.yaml [S6]
│   │       │   │       ├── stderr.log             [S6]
│   │       │   │       └── stdout.log             [S6]
│   │       │   ├── execution-state.schema.yaml    [S6]
│   │       │   ├── import-manifest.yaml           [S6]
│   │       │   ├── owner-authorization.sha256     [S6]
│   │       │   ├── owner-authorization.yaml       [S6]
│   │       │   ├── path-manifest.yaml             [S6]
│   │       │   ├── SHA256SUMS                     [S6]
│   │       │   ├── task-packet.md                 [S6]
│   │       │   ├── task-packet.sha256             [S6]
│   │       │   ├── validate-packet.py             [S6]
│   │       │   └── validation-results.json        [S6]
│   │       ├── 20260819T005412Z-stage5b-github-control-plane/ [S5B canonical attempt; safe-stop evidence committed at the checkpoint baseline; packet and contract bundles and absence observation S6]
│   │       │   ├── contract/                      [S6 — Stage 5B contract 1.3.0 bundle]
│   │       │   │   ├── contract.md                [S6]
│   │       │   │   ├── execution-state.schema.yaml [S6]
│   │       │   │   ├── path-manifest.yaml         [S6]
│   │       │   │   ├── SHA256SUMS                 [S6]
│   │       │   │   ├── validate-contract.py       [S6]
│   │       │   │   └── validation-results.json    [S6]
│   │       │   ├── packet/                        [S6 — canonical Stage 5B packet and uncountersigned envelope]
│   │       │   │   ├── execution-state.schema.yaml [S6]
│   │       │   │   ├── owner-authorization.sha256 [S6]
│   │       │   │   ├── owner-authorization.yaml   [S6]
│   │       │   │   ├── path-manifest.yaml         [S6]
│   │       │   │   ├── SHA256SUMS                 [S6]
│   │       │   │   ├── task-packet.md             [S6]
│   │       │   │   ├── task-packet.sha256         [S6]
│   │       │   │   ├── validate-packet.py         [S6]
│   │       │   │   └── validation-results.json    [S6]
│   │       │   ├── execution-state-absence-observation-listing.txt [S6 — supporting listing capture]
│   │       │   ├── execution-state-absence-observation.yaml [S6 — result NO EXECUTION EVIDENCE OBSERVED]
│   │       │   ├── github-readonly-observations.json [S5B checkpoint]
│   │       │   ├── import-manifest.yaml           [S6]
│   │       │   ├── local-control-plane-state.txt  [S5B checkpoint]
│   │       │   └── manifest.yaml                  [S5B checkpoint]
│   │       ├── 20260819T020910Z-stage5b-deferred-checkpoint/ [S5B deferred-checkpoint evidence; committed at the checkpoint baseline]
│   │       └── 20260819T153922Z-stage6-local-closure/ [S6 — this attempt's evidence plane]
│   │           ├── findings-disposition.yaml      [S6]
│   │           ├── frozen-baseline-inventory.yaml [S6]
│   │           ├── import-manifest.yaml           [S6]
│   │           ├── provenance-verification.txt    [S6]
│   │           ├── registry-verification.txt      [S6]
│   │           ├── stage5b-controls-verification.txt [S6]
│   │           └── validation-results.txt         [S6]
│   ├── hxs-1/                                     [S4 governed-empty]
│   ├── hxs-2/                                     [S4 governed-empty]
│   ├── hxs-3/                                     [S4 governed-empty]
│   └── hxs-4/                                     [S4 governed-empty]
├── governance/                                    [S1]
│   ├── AGENTS.md                                  [S2]
│   ├── backlog.md                                 [S2]
│   ├── decisions/
│   │   └── repository-foundation-decisions.md     [S1]
│   ├── directives/                                [S2 — HX-SD-001 through HX-SD-005]
│   │   ├── hx-sd-ci-001-cicd-process-standard.md  [S5 — adopted HX-SD-CI-001 v2.4]
│   │   └── hx-sd-ci-001-owner-approval.yaml       [S5 — detached owner approval]
│   ├── operations/
│   │   ├── exceptions/                            [S6 — operational exceptions plane (D-8)]
│   │   │   └── ghost-protocol-operational-exception.yaml [S6 — ratified Ghost Protocol exception record; effective only after Tessa's scoped validation and final owner acceptance]
│   │   └── ollama/
│   │       └── hxs-4-audit-charter.md             [S2]
│   ├── policy/
│   │   ├── agent-execution-and-reporting.md       [S2]
│   │   ├── agent-operating-model.md               [S1]
│   │   ├── ghost-protocol-autonomous-execution-standard.md [S6 — Ghost Protocol Autonomous Execution Standard (D-8)]
│   │   ├── repository-identity.md                 [S1]
│   │   ├── task-tiering.md                        [P0 — T1/T2/T3, owner decision 2026-08-20]
│   │   └── tessa-independent-validation-methodology.md [S2]
│   ├── provenance/
│   │   └── source-register.yaml                   [S2 — two owner-supplied artifacts]
│   ├── registries/
│   │   ├── agent-catalog.yaml                     [S2]
│   │   ├── agent-operating-model.json             [S1]
│   │   ├── ci-control-registry.yaml               [S5]
│   │   ├── document-registry.yaml                 [S6 — governed foundation document inventory (D-10)]
│   │   └── risk-register.yaml                     [S5]
│   └── reports/
│       └── agent-runs/                            [S4]
│           ├── README.md                          [S4]
│           ├── index.yaml                         [S4]
│           ├── hx-meta-agent/                     [S4]
│           ├── owen-ubuntu-platform/              [S4]
│           ├── craig-ollama/                      [S4]
│           ├── quincy-model-portfolio/            [S4]
│           ├── tessa-independent-validation/      [S4]
│           └── hx-bootstrap-implementer/          [S4 dir; Stage 3, amendment, two blocked Stage 4 attempts, and Stage 4 final attempt recorded S4; Stage 5A, Stage 5B safe-stop, and Stage 5B deferred-checkpoint records S5; Stage 6 attempt recorded S6]
│               └── 20260819T153922Z-stage6-local-closure/ [S6 — Stage 6 report bundle]
│                   ├── library-read-receipt.yaml  [S6]
│                   ├── manifest.yaml              [S6]
│                   └── report.md                  [S6]
├── knowledge/                                     [S2]
│   └── instructions.md                            [S2]
├── library/                                       [S3]
│   ├── README.md                                  [S3]
│   ├── _schemas/
│   │   └── library-read-receipt.schema.yaml       [S3]
│   ├── _shared/
│   │   └── bash-ssh/                              [S3]
│   ├── catalog/
│   │   └── index.yaml                             [S3]
│   └── technologies/
│       ├── ubuntu-server/                         [S3]
│       ├── nvidia-cuda/                           [S3]
│       ├── ollama/                                [S3]
│       ├── qwen/                                  [S3]
│       ├── claude-code/                           [S3]
│       ├── kimi/                                  [S3]
│       └── deepseek/                              [S3]
│       (each: README.md, library.yaml, source-lock.yaml, references/, sources/,
│        and R2 tiers abstract.md [L0] and overview.md [L1], each pinning the
│        digests of the files it summarises)
├── platform/                                      [S2]
│   ├── README.md                                  [S2]
│   ├── _shared/
│   │   └── bash/                                  [S2]
│   ├── hxs-cp/                                    [S2]
│   ├── hxs-1/                                     [S2]
│   ├── hxs-2/                                     [S2]
│   ├── hxs-3/                                     [S2]
│   └── hxs-4/                                     [S2]
├── servers/                                       [S2]
│   ├── README.md                                  [S2]
│   ├── hxs-cp/                                    [S2]
│   ├── hxs-1/                                     [S2]
│   ├── hxs-2/                                     [S2]
│   ├── hxs-3/                                     [S2]
│   └── hxs-4/                                     [S2]
├── specs/                                         [S1]
│   ├── README.md                                  [S1]
│   ├── _template/                                 [S4]
│   │   ├── spec.md                                [S4]
│   │   ├── tasks.md                               [S4]
│   │   ├── runbook.md                             [S4]
│   │   ├── acceptance.md                          [S4]
│   │   ├── evidence-handoff.md                    [S4]
│   │   └── tech-library-entry.md                  [S4]
│   └── repository-foundation/
│       └── spec.md                                [S1]
├── tests/                                         [S5]
│   ├── README.md                                  [S5]
│   └── repository/
│       ├── validate.sh                            [S5]
│       ├── gate-check.py                          [P0 — acceptance-gate checker]
│       ├── gate-helpers/                          [P0]
│       │   ├── count-index-entries.py             [P0]
│       │   ├── tier-budget.py                     [R2]
│       │   ├── tier-provenance.py                 [R2]
│       │   └── tree-drift.py                      [R2]
│       ├── lib/                                   [S5]
│       │   └── common.py                          [S5]
│       ├── checks/                                [S5 — fifteen deterministic checks]
│       │   ├── gates.py                           [P0 — frozen gate ledgers]
│       │   ├── library_tiers.py                   [R2 — tier currency]
│       │   ├── structure.py                       [S5]
│       │   ├── schemas.py                         [S5]
│       │   ├── agent_contracts.py                 [S5]
│       │   ├── receipts.py                        [S5]
│       │   ├── catalog_membership.py              [S5]
│       │   ├── baseline_libraries.py              [S5]
│       │   ├── report_index.py                    [S5]
│       │   ├── evidence_paths.py                  [S5]
│       │   ├── coderabbit_config.py               [S5]
│       │   ├── markup.py                          [S5]
│       │   ├── workflows.py                       [S5]
│       │   ├── secrets.py                         [S5]
│       │   └── control_registry.py                [S5]
│       ├── fixtures/                              [S5 — positive and negative]
│       │   ├── README.md                          [S5]
│       │   ├── positive/                          [S5]
│       │   │   ├── receipt-valid.yaml             [S5]
│       │   │   └── coderabbit-compliant.yaml      [S5]
│       │   └── negative/                          [S5]
│       │       ├── receipt-empty-libraries.yaml   [S5]
│       │       ├── receipt-unknown-library.yaml   [S5]
│       │       ├── catalog-empty.yaml             [S5]
│       │       ├── coderabbit-autofix-enabled.yaml [S5]
│       │       ├── workflow-unpinned-action.yml   [S5]
│       │       ├── workflow-missing-timeout.yml   [S5]
│       │       └── aggregate-gate-skipped-subordinate.yml [S5]
│       └── test_checks.py                         [S5]
├── .editorconfig                                  [S1]
├── .gitignore                                     [S1]
├── AGENTS.md                                      [S2]
├── CLAUDE.md                                      [S2]
├── LICENSE                                        [S1]
└── README.md                                      [S1]
```

Top-level directory names that must never exist: docs, agents, templates,
validation (ADR-0002).

All Stage 5 additions in the tree above are classified as Foundation Stage 5
CI/CD implementation paths. This amendment authorizes repository structure only. It does not claim CI execution, GitHub enforcement, CodeRabbit operation, deployment authority, or independent validation.

All Stage 6 additions in the tree above are classified as Foundation Stage 6
closure paths. This amendment authorizes repository structure only. It does
not claim remote enforcement, publication, deployment, Ghost Protocol
effectiveness, or independent validation.

## Requirements

| ID | Requirement | Implemented by |
|----|-------------|----------------|
| R1 | Canonical identity HX-Ai-Platform; former identity never reintroduced | governance/policy/repository-identity.md [S1]; validator [S5] |
| R2 | Operating model encoded: owner intent → hx-meta-agent → Owen → Craig → Quincy → retained evidence handoff → Tessa → owner / governance decision | governance/policy/agent-operating-model.md, governance/registries/agent-operating-model.json [S1] |
| R3 | Approved top-level architecture; prohibited top-level names enforced path-aware | this specification, ADR-0002 [S1]; validator [S5] |
| R4 | Five permanent agent contracts with mandated frontmatter fields, Library Read Gate section, Report-Out Contract section, explicit BLOCKED behavior | .claude/agents/*.md [S2]; validator dynamic scan [S5] |
| R5 | Universal Library Read Gate policy for every agent, including providers and temporary agents; bootstrap exception recorded | governance/policy/agent-execution-and-reporting.md, AGENTS.md, .claude/AGENTS.md, .specify/memory/constitution.md, knowledge/instructions.md, .github/copilot-instructions.md [S2]; receipt schema library/_schemas/library-read-receipt.schema.yaml [S3] |
| R6 | Report-out plane: attempt directories, report contents, index contract, report/evidence boundary | governance/reports/agent-runs/* [S4] |
| R7 | Host boundaries: platform/ desired-state plane and servers/ authoritative record plane; no fabricated as-built state; no Ansible | platform/*, servers/* [S2] |
| R8 | Standing owner directives HX-SD-001 through HX-SD-005 recorded as durable directives only | governance/directives/ [S2] |
| R9 | HXS-4 audit charter as accepted future mission, not authorized for execution; backlog entry; provenance of the two owner-supplied Craig artifacts with the exact metadata fixed by owner direction; historical version boundary preserved | governance/operations/ollama/hxs-4-audit-charter.md, governance/backlog.md, governance/provenance/source-register.yaml [S2] |
| R10 | Governed local knowledge library: eight libraries with README/library.yaml/source-lock.yaml/references/sources; bounded acquisition controls; catalog; non-placeholder content | library/* [S3] |
| R11 | Specification templates requiring Library Read Receipts and report paths | specs/_template/* [S4] |
| R12 | Tessa methodology policy: Trace requirements, Examine evidence, Separately reproduce, Stress boundaries, Authorize a verdict; no claim that Tessa validated the bootstrap merely because the policy exists | governance/policy/tessa-independent-validation-methodology.md [S2] |
| R13 | Deterministic repository validator with the final success line "HX-Ai-Platform repository validation: PASS" | tests/repository/validate.sh [S5] |
| R14 | Bootstrap attempt records: report.md, report.html, manifest.yaml, library-read-receipt.yaml; index update; evidence at evidence/hxs-cp/repository-foundation/<attempt-id>/; BOOTSTRAP EXCEPTION recorded; independent acceptance pending | governance/reports/agent-runs/hx-bootstrap-implementer/*, evidence/hxs-cp/repository-foundation/* [S6] |

## Execution Controls

1. All work proceeds in six owner-approved stages; each stage requires
   separate explicit owner approval before execution.
2. Bootstrap work exists only on branch bootstrap/repository-foundation.
   No commits, pushes, merges, pull requests, branch-protection changes, or
   remote changes occur without explicit owner direction; publication is an
   owner act.
3. Implementation and independent validation are separated (ADR-0003): the
   bootstrap implementer performs implementer-level deterministic structural
   checks only and makes no independent-validation claim.
4. During the first implementation batch an early non-canonical structure was
   created. It was reconciled into the canonical architecture in Stage 1 and
   the remainder retired; see Change History.

## Current Status

- Repository host hxs-cp is provisioned and hosts this repository.
- HXS-1 through HXS-4 are declared members of the HX infrastructure scope.
  Their current HX-Ai-Platform deployment and configuration states are
  UNVERIFIED; no provisioning conclusion is made either way. Historical
  observations, including HXS-4 Ollama information, remain historical until
  live verification. Desired state has not yet been approved or applied
  through this repository. Unknown facts remain null, pending, or explicitly
  unverified. Deployment to HXS model servers has not begun.
- The repository foundation is CLOSED. The six-stage plan executed; the
  foundation was frozen, independently validated, and accepted by the owner on
  2026-08-20. The frozen baseline's identity is held exclusively in the external
  closure attestation; no repository file records it (contract 1.4.1).
- The repository has entered its population phase. Work now runs as bounded
  per-task cycles under `governance/policy/task-tiering.md` rather than as
  stages: read gate, plan with acceptance gates, implement, verify.
- Stage 5B (GitHub control-plane enforcement) is COMPLETE as of 2026-08-20.
  The three verified blockers are resolved: the repository is private (VB-1
  cleared, resolving the D-9 nonconformance); branch protection is applied and
  read back from GitHub, with `hx-aggregate-gate` a required status check under
  strict up-to-date enforcement (VB-2 superseded — protection was applied
  directly, no ruleset required); and the automation identity is now a GitHub
  App issuing one-hour installation tokens rather than a long-lived personal
  token (VB-3 resolved by replacement).
  CI executes and passes: four registered first-party checks, all green. Two
  latent defects were found the first time it ran and are recorded as CI-DEF-001
  (a shallow checkout that broke the receipts gate) and CI-DEF-002 (a secret
  scan invoked so that it could never import, and had therefore never executed
  once). Requirements depending on remote enforcement are MET. The hard guard is
  satisfied rather than waived: nothing was pushed while the repository was
  public.
- Superseded record, retained for provenance. Stage 5B was previously STOPPED —
  DEFERRED BY OWNER
  WITH VERIFIED BLOCKERS (VB-1 public visibility conflict; VB-2 ruleset
  20167729 does not exist; VB-3 token non-expiration, superseded by the
  owner's 30-day token-lifetime change). The Stage 5B deferred outcome — the
  safe-stop bundle, the deferred-checkpoint bundle, the D-9 registry
  correction, the backlog records, and report-index entries seven and
  eight — is committed at checkpoint commit
  `bb671470989452eca26920b831dd395ba0cea6af`, recorded here as the Stage 5B
  deferred-outcome record and the only authorized Stage 6 baseline (D-6,
  D-7). Requirements depending on remote enforcement — GitHub CI
  enforcement, CodeRabbit production activation, branch protection and
  required-check binding, and remote repository acceptance — are unmet; no
  repository artifact may claim otherwise. The hard guard stands: nothing
  may be pushed while Hana-X-AI/HX-Ai-Platform remains public.

## Stage Model

| Stage | Scope | Owner gate |
|-------|-------|------------|
| Stage 1 | Canonical structure, root controls, five-file reconciliation | Approved 2026-08-18; execution report pending review |
| Stage 2 | Governance, permanent agent contracts, and host boundaries | Accepted for progression. Its content forms part of the frozen baseline that Tessa validated at Stage 6; no separate per-stage verdict was issued, and none is claimed. |
| Stage 3 | Governed local-library population | Owner-accepted for progression; corrective amendment accepted at `5d16c0885300b28d0272310b5e605d43ddc9eea5`; Tessa validation pending |
| Stage 4 | Reporting, evidence, receipts, and specification templates | Executed and committed (attempt 20260818T171623Z-stage4-reporting-evidence-templates, contract 1.2.0); Tessa independent validation pending |
| Stage 5 | Deterministic repository validator | Stage 5A executed and committed (attempt 20260818T220522Z-stage5a-cicd-implementation, contract 1.1.0); Stage 5B STOPPED — DEFERRED BY OWNER WITH VERIFIED BLOCKERS (attempt 20260819T005412Z-stage5b-github-control-plane); the deferred outcome is committed at checkpoint commit `bb671470989452eca26920b831dd395ba0cea6af` (D-6, D-7); requirements depending on remote enforcement are unmet |
| Stage 6 | Bootstrap report and independent-validation handoff | **CLOSED.** Executed under contract 1.4.1 against the Stage 5B deferred-outcome checkpoint baseline. Independently validated by Tessa on a native Anthropic Opus 5 route in an entirely new session (D-11): verdict `VALIDATED_WITH_FINDINGS`, 22 of 22 acceptance checks passed, 7 of 7 reproductions matched, 13 of 13 negative tests detected, 12 findings, 0 blocking. **Owner-accepted 2026-08-20.** F-01 and F-03 accepted as nonblocking governance-design findings, to be addressed prospectively through ADRs during population, with no modification or revalidation of the frozen target. |

**The stage model is complete.** Work after Stage 6 is not staged. It runs as
bounded per-task cycles under `governance/policy/task-tiering.md`, where the
governance a change attracts is set by its consequence rather than its size.

## Acceptance Criteria

- AC-01: the fifteen approved Stage 1 checks pass (top-level set; prohibited
  top-levels; relocation integrity; reference integrity; identity; registry
  JSON; specification; decision records; LICENSE; specs README; root
  controls; README content; secrets; git boundary; determinism).
- AC-02: every permanent agent contract carries the four mandated frontmatter
  fields, the exact Library Read Gate and Report-Out Contract sections, and
  explicit BLOCKED behavior; enforced by a dynamic scan (Stage 5).
- AC-03: library completeness — eight populated libraries with manifests,
  source locks, citations, catalog, and receipt schema; enforced by the
  validator (Stages 3 and 5).
- AC-04: reporting plane complete — index contract, five permanent agent
  directories, temporary identity directory; attempt records complete
  (Stages 4 and 6).
- AC-05: the validator exits 0 and prints exactly
  "HX-Ai-Platform repository validation: PASS" (Stage 5).
- AC-06: bootstrap attempt records complete; the report records the
  BOOTSTRAP EXCEPTION and states that independent acceptance remains pending
  (Stage 6).
- AC-07: zero occurrences of the former repository identity string anywhere
  in the repository (all stages).
- AC-08: no fabricated host state, as-built records, or execution evidence
  anywhere (all stages).
- AC-09: independent acceptance remains pending until performed by Tessa
  under her methodology (Stage 6 handoff).

## Out of Scope

- Contacting, configuring, deploying to, or discovering HXS-1 through HXS-4.
- Executing the HXS-4 audit charter (future mission; not authorized).
- Installing software or downloading model weights.
- Committing, pushing, merging, or altering remotes.
- Tessa's independent validation performed by the bootstrap implementer.
- Ansible content in any plane.
- Acquiring non-documentation sources outside the Stage 3 acquisition
  controls.

## Authority

- Implemented by the temporary repository-bootstrap implementer
  (hx-bootstrap-implementer, DeepSeek provider, substituting during the Kimi
  upstream service incident), operating as hxsa on hxs-cp.
- Latest explicit owner direction governs; this specification restates it for
  traceability.
- hx-bootstrap-implementer is a temporary execution identity: it produces a
  Library Read Receipt, an attempt report, and an evidence manifest only. It
  has no permanent contract and no catalog entry (ADR-0004).

## References

- governance/policy/repository-identity.md (present)
- governance/policy/agent-operating-model.md (present)
- governance/decisions/repository-foundation-decisions.md (present)
- governance/registries/agent-operating-model.json (present)
- specs/README.md (present)
- AGENTS.md, CLAUDE.md, .claude/AGENTS.md, .claude/agents/*.md (present)
- .github/copilot-instructions.md, .github/pull_request_template.md (present)
- .specify/memory/constitution.md (present)
- governance/AGENTS.md, governance/backlog.md, governance/directives/ (present)
- governance/policy/agent-execution-and-reporting.md (present)
- governance/policy/tessa-independent-validation-methodology.md (present)
- governance/operations/ollama/hxs-4-audit-charter.md (present)
- governance/provenance/source-register.yaml (present)
- governance/registries/agent-catalog.yaml (present)
- knowledge/instructions.md (present)
- platform/*, servers/* (present)
- library/* (Stage 3)
- governance/reports/agent-runs/*, evidence/*, specs/_template/* (Stage 4)
- tests/README.md, tests/repository/validate.sh (Stage 5)
- governance/reports/agent-runs/hx-bootstrap-implementer/* and
  evidence/hxs-cp/repository-foundation/* (Stage 6)

## Change History

| Date | Version | Change |
|------|---------|--------|
| 2026-08-18 | 1.0.0 | Initial draft created during the first implementation batch; its early structure was later reconciled (superseded). |
| 2026-08-18 | 1.1.0 | Owner addendum: Craig Ollama capability and HXS-4 audit charter (future mission, not authorized for execution). |
| 2026-08-18 | 1.2.0 | Owner clarification: universal Library Read Gate with bootstrap exception. |
| 2026-08-18 | 1.3.0 | Owner clarification: governed local-library population and acquisition controls. |
| 2026-08-18 | 1.4.0 | Owner addendum: mandatory report-out and report/evidence boundary. |
| 2026-08-18 | 1.5.0 | Owner review: canonical top-level structure; five-file reconciliation; six-stage model; temporary identity rules. |
| 2026-08-18 | 1.6.0 | Owner review: plane semantics; shared bash distinction; standing directives; LICENSE placeholder; TESSA methodology; second provenance artifact; Stage 6 report completeness. |
| 2026-08-18 | 1.7.0 | Owner approved the final Stage 1 execution contract; Stage 1 executed. Owner review of the Stage 1 execution report is pending. |
| 2026-08-18 | 1.8.0 | Stage 2 executed per the owner-approved execution contract; owner review pending. |
| 2026-08-18 | 1.9.0 | Stage 2 implementer verification: PASS; Stage 2 accepted for progression by the owner; independent Kimi/Tessa validation pending; Stage 3 not authorized. |
| 2026-08-18 | 1.10.0 | Stage 4 executed under contract 1.2.0: Stage 3 acceptance, erratum 2.1.2, and the schema-generalization corrective amendment recorded; Stage 4 attempts r2 and r3 recorded as BLOCKED with zero repository mutation; Tessa independent validation pending. |
| 2026-08-18 | 1.11.0 | Stage 5A specification amendment: the authoritative tree admits the approved Stage 5 CI/CD implementation paths, classified as Foundation Stage 5 CI/CD implementation paths, with no new top-level directory (D-1; manifest subordinate to this specification). The adopted standard HX-SD-CI-001 v2.4 is recorded with SHA-256 `512238163a1a3b2fa2d403dc187c303d294b993615424fe30f7e7a0c8811d67e`. Owner decisions D-1 through D-5 are incorporated: sequenced sub-phase 5A.0 gating 5A.1 (D-1); Internal/Private profile with Public/OSS NOT APPLICABLE on purpose grounds and fail-closed 5B visibility verification (D-2); 5A independent of `gh` with 5B authorization-blocked (D-3); Tessa validation after Stage 6 only (D-4); four registered first-party check names with only `hx-aggregate-gate` proposed as required (D-5). |
| 2026-08-20 | 1.13.0 | Population-phase amendment (work package P-0, tier T2). The authoritative tree admits the P-0 paths with no new top-level directory: the task-workflow skills under `.claude/skills/` (hx-gate, hx-plan, hx-execute, hx-verify, hx-handoff), the task-tiering policy at `governance/policy/task-tiering.md`, and the acceptance-gate checker at `tests/repository/gate-check.py` with its helper directory. Current Status and the Stage Model are corrected: the foundation is CLOSED — frozen, independently validated `VALIDATED_WITH_FINDINGS`, and owner-accepted on 2026-08-20 — and the repository has entered its population phase. Stage 5B is recorded COMPLETE with its three verified blockers resolved (private repository, branch protection applied and read back with `hx-aggregate-gate` required, and a GitHub App replacing the long-lived personal token); requirements depending on remote enforcement are MET; the prior deferred record is retained for provenance rather than deleted. Owner decision 2026-08-20: three tiers, with T1 requiring no independent validation because the deterministic checks are authored separately from any task; a tier may be raised by an implementer and never lowered. The frozen baseline's identity remains outside this repository under contract 1.4.1 and is deliberately not recorded here. |
| 2026-08-19 | 1.12.0 | Stage 6 specification amendment under contract 1.3.0: the authoritative tree admits the Foundation Stage 6 closure paths declared in the path manifest — the document registry (D-10), the Ghost Protocol operational-exception record with the new `governance/operations/exceptions/` plane (D-8), the Autonomous Execution Standard, the imported external-evidence paths including the findings import beneath the originating attempt's evidence directory, and this attempt's report and evidence paths — with no new top-level directory. The stale status frontmatter and Stage Model are corrected: Stage 4 and Stage 5A are executed and committed; Stage 5B is recorded STOPPED — DEFERRED BY OWNER WITH VERIFIED BLOCKERS; requirements depending on remote enforcement are recorded unmet; checkpoint commit `bb671470989452eca26920b831dd395ba0cea6af` is recorded as the Stage 5B deferred-outcome record. Owner decisions D-6 through D-11 are incorporated: a separate Stage 5B deferred-outcome checkpoint commit preceding Stage 6, with the frozen Stage 6 commit validated by Tessa and the two commits never combined (D-6); the checkpoint commit as the only authorized Stage 6 baseline (D-7); the Ghost Protocol definition supplied verbatim by the owner (D-8); the desired Internal/Private profile with the observed public state recorded VERIFIED NONCONFORMING and publication_permitted false (D-9); the document registry retained in Stage 6 scope (D-10); the Stage 6 implementation route Kimi K3 and the Tessa route native Anthropic Opus 5 with 1M context in an entirely new session validating only the frozen Stage 6 commit (D-11). |
