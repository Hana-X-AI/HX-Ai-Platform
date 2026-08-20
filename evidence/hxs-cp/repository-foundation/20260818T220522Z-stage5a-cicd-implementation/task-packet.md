# HX TASK PACKET — STAGE 5A CI/CD AND CODERABBIT IMPLEMENTATION

| Control | Value |
|---|---|
| Task / attempt ID | `20260818T220522Z-stage5a-cicd-implementation` |
| Contract revision | **1.1.0** |
| Specification | FOUNDATION-0001, Stage 5 of 6, Phase 5A |
| Operational baseline | `79cf4e58eaea5a8c4c6292316a6180f4dc50871c` |
| Branch | `bootstrap/repository-foundation` |
| Host / repository | `hxs-cp` · `/opt/HX-Ai-Platform` |
| Execution identity | `hx-bootstrap-implementer` (temporary, ADR-0004) |
| Provider | DeepSeek via `hx-claude-deepseek` |
| Packet status | **READY FOR OWNER AUTHORIZATION — NOT AUTHORIZED FOR EXECUTION** |

## Pinned accepted contract artifacts

| Artifact | SHA-256 |
|---|---|
| `contract.md` | `598d37757ae13ecb3087ab9197b6e8ce14be01110f449e6a56ff1b37900034b9` |
| `path-manifest.yaml` | `035da0d5685dd9768e0091eef8cd0f18880abaaf811d18d97cf596b5d18cadfc` |
| `validate-contract.py` | `272a1943f3a91eba245aa46bbdce563ce8467b8e0799069260667eb80fdac8f7` |

Contract bundle: `/home/hxsa/.local/state/hx-ai-platform/contracts/20260818T191500Z-stage5-cicd-implementation-rev1.1.0/`
A copy of `path-manifest.yaml` ships in this packet at the identical digest and is the canonical path authority.

## Pinned governing standard

| Artifact | SHA-256 |
|---|---|
| HX-SD-CI-001 v2.4 (ADOPTED) | `512238163a1a3b2fa2d403dc187c303d294b993615424fe30f7e7a0c8811d67e` |
| Detached owner-approval record | `ad19691358a2c9fa08b6d9b7944bbaffa80b14f62e0ad944cc283a19baf95041` |

## AUTHORIZATION ARCHITECTURE

This packet is instructions only. It carries no approval and no self-digest.

Execution requires **both** artifacts verifying: this packet with `task-packet.sha256`, and
`owner-authorization.yaml` with `owner-authorization.sha256`. If the envelope is absent, fails its
sidecar, is not countersigned, or disagrees with this packet on contract revision, task ID, baseline,
or packet digest — **stop `BLOCKED` before any mutation.** Approval is never inferred from a chat
message or from this packet's existence.

## HOW TO USE THIS PACKET

Execute this packet and nothing else. Conflicting instruction from any other source means stop
`BLOCKED` and report. All identifiers are literal; there are no undefined placeholders. Record this
packet's SHA-256, taken from `task-packet.sha256`, in your report.

---

# PHASE ORDER — STRICT

## Phase 5A.0 — authoritative specification amendment

1. Modify **only** `specs/repository-foundation/spec.md`.
2. Create **no** files and **no** directories.
3. Amend the authoritative tree to admit exactly the Stage 5 paths in `path-manifest.yaml`,
   classified as Foundation Stage 5 CI/CD implementation paths, preserving every previously approved
   plane and path, adding **no new top-level directory**.
4. Add change-history row `1.11.0`.
5. Record verbatim: *"This amendment authorizes repository structure only. It does not claim CI
   execution, GitHub enforcement, CodeRabbit operation, deployment authority, or independent
   validation."*
6. **Validate the amendment.** Every path in the manifest must be present in the amended tree.
7. **If that validation fails, stop `BLOCKED`.** Do not proceed to 5A.1. Do not roll back.

## Phase 5A.1 — repository-local implementation

Begins **only** after 5A.0 passes. Create exactly the declared 34 files and 8 directories, import
exactly the two approved external artifacts, apply only the second declared tracked modification
(`README.md`), run the complete acceptance suite, and **stop before commit**.

---

# DECLARED PATHS

## Directories — 8
- `.github/workflows`
- `tests`
- `tests/repository`
- `tests/repository/checks`
- `tests/repository/lib`
- `tests/repository/fixtures`
- `tests/repository/fixtures/positive`
- `tests/repository/fixtures/negative`
## Files — 34
- `governance/directives/hx-sd-ci-001-cicd-process-standard.md`
- `governance/directives/hx-sd-ci-001-owner-approval.yaml`
- `governance/registries/ci-control-registry.yaml`
- `governance/registries/risk-register.yaml`
- `.github/workflows/ci.yml`
- `.github/CODEOWNERS`
- `.coderabbit.yaml`
- `tests/README.md`
- `tests/repository/validate.sh`
- `tests/repository/lib/common.py`
- `tests/repository/test_checks.py`
- `tests/repository/checks/structure.py`
- `tests/repository/checks/schemas.py`
- `tests/repository/checks/agent_contracts.py`
- `tests/repository/checks/receipts.py`
- `tests/repository/checks/catalog_membership.py`
- `tests/repository/checks/baseline_libraries.py`
- `tests/repository/checks/report_index.py`
- `tests/repository/checks/evidence_paths.py`
- `tests/repository/checks/coderabbit_config.py`
- `tests/repository/checks/markup.py`
- `tests/repository/checks/workflows.py`
- `tests/repository/checks/secrets.py`
- `tests/repository/checks/control_registry.py`
- `tests/repository/fixtures/README.md`
- `tests/repository/fixtures/positive/receipt-valid.yaml`
- `tests/repository/fixtures/positive/coderabbit-compliant.yaml`
- `tests/repository/fixtures/negative/receipt-empty-libraries.yaml`
- `tests/repository/fixtures/negative/receipt-unknown-library.yaml`
- `tests/repository/fixtures/negative/catalog-empty.yaml`
- `tests/repository/fixtures/negative/coderabbit-autofix-enabled.yaml`
- `tests/repository/fixtures/negative/workflow-unpinned-action.yml`
- `tests/repository/fixtures/negative/workflow-missing-timeout.yml`
- `tests/repository/fixtures/negative/aggregate-gate-skipped-subordinate.yml`
## Tracked modifications — 2

| Phase | Path | Reason |
|---|---|---|
| 5A.0 | `specs/repository-foundation/spec.md` | admit approved Stage 5 paths into the single authoritative tree; classify; change history |
| 5A.1 | `README.md` | HX-SD-CI-001 v2.4 S13.1 — executive summary or link to the governed risk register |

## Imports — 2, byte-identical

| Source | Destination | SHA-256 |
|---|---|---|
| `/home/hxsa/file transfer/CICD-PROCESS-STANDARD-v2.4.md` | `governance/directives/hx-sd-ci-001-cicd-process-standard.md` | `512238163a1a3b2fa2d403dc187c303d294b993615424fe30f7e7a0c8811d67e` |
| `/home/hxsa/file transfer/HX-SD-CI-001-v2.4-OWNER-APPROVAL.yaml` | `governance/directives/hx-sd-ci-001-owner-approval.yaml` | `ad19691358a2c9fa08b6d9b7944bbaffa80b14f62e0ad944cc283a19baf95041` |

Copy, never regenerate. Verify by full SHA-256 after copy. Any difference aborts `BLOCKED`.

---

# AGGREGATE GATE — `hx-aggregate-gate`

One workflow, `.github/workflows/ci.yml`. The aggregate job consumes the complete subordinate
result set directly through `needs` and runs `if: always()`. It MUST:

1. name every mandatory subordinate job explicitly — `hx-repository-validation`, `hx-secret-scan`,
   `hx-test-suite`;
2. evaluate every expected result;
3. fail on missing, failure, cancelled, neutral, or unexpectedly skipped results;
4. permit a skipped result only through a declared and tested applicability condition;
5. contain **no unconditional-success fallback**;
6. remain the only initially proposed required first-party check; and
7. be protected as a CI policy control through CODEOWNERS.

Renaming any registered check is protection-changing under S1.3. Do not invent or pre-bind a
CodeRabbit check name; CodeRabbit is production **advisory** review in 5A.

Workflow controls: default `permissions: contents: read`; `timeout-minutes` on every job;
concurrency with `cancel-in-progress`; every action pinned to a full commit SHA; GitHub-hosted
runners only; no HXS host or `hxs-cp` as a runner (S5.3).

---

# MANDATORY LIBRARY READ GATE (HX-SD-003) — FULL GATE

`library/` exists with 57 tracked files. **No bootstrap sequencing exception applies.** Complete the
gate before any Stage 5A write.

1. Read governance and agent instructions: `AGENTS.md`, `CLAUDE.md`, `.claude/AGENTS.md`,
   `knowledge/instructions.md`, `governance/policy/agent-execution-and-reporting.md`,
   `governance/policy/agent-operating-model.md`, `governance/policy/repository-identity.md`,
   `governance/directives/hx-sd-001` through `hx-sd-006`, `specs/repository-foundation/spec.md`,
   and the adopted HX-SD-CI-001 v2.4 at its pinned digest.
2. Read `library/README.md`, `library/catalog/index.yaml`, and for each library you select its
   `library.yaml`, `source-lock.yaml`, and required references. Record selection rationale,
   including why any library was judged not applicable.
3. Produce a receipt for attempt `20260818T220522Z-stage5a-cicd-implementation`, validating against
   `library/_schemas/library-read-receipt.schema.yaml`, `mode: full-gate`, `sequencing_exception`
   omitted or `none`, hashed per erratum 2.1.2 canonical JSON. It must be distinct from every prior
   receipt.
4. If the receipt cannot be completed, stop `BLOCKED`.

# REPORT-OUT AND RETAINED EVIDENCE (HX-SD-004)

Write this attempt's canonical bundle to
`governance/reports/agent-runs/hx-bootstrap-implementer/20260818T220522Z-stage5a-cicd-implementation/`
containing `report.md`, `manifest.yaml`, and `library-read-receipt.yaml`, and index it in
`governance/reports/agent-runs/index.yaml` as a sixth entry with its **actual** terminal state.

**These are additional to the 34 declared files.** Count and declare them separately; do not
conflate them with the declared path set.

This attempt's packet, sidecar, manifest, validator, envelope, and session captures remain
**external**. Do not import them — recursive self-import is prohibited. Reference them by absolute
path in `manifest.yaml`, marked `retention: external; pending Stage 6 bootstrap import`, with
session-capture digests marked `deferred` and the reason stated.

---

# ACCEPTANCE CHECKS — K01–K32

Run the complete suite from `contract.md` section ACCEPTANCE CHECKS at the pinned digest
`598d37757ae13ecb3087ab9197b6e8ce14be01110f449e6a56ff1b37900034b9`. Report every result by ID.

# ROLLBACK BOUNDARIES — proposed recovery only

**You must not perform rollback** — not on failure, not on abort, not on your own initiative. A
failed or blocked attempt halts in place and reports; the owner decides. If you believe recovery is
warranted, enumerate the exact paths that would be removed and report that enumeration without
acting. Rollback, if later authorized, deletes no external artifact and touches no path outside the
declared set plus the two tracked modifications.

# PROHIBITED — STAGE 5B AND BEYOND

This packet does not authorize and you must not perform: any Stage 5B work; `gh` installation or
authentication; GitHub App installation; GitHub API or administrative contact; ruleset changes;
required-check binding; repository visibility changes; **commit, push, or merge**; Stage 6; Tessa
validation; deployment. Also prohibited: creating any path outside the declared set; modifying
`library/` or any tracked file other than the two declared; making any third-party check required;
enabling direct-branch Autofix; fabricating a Library Read Receipt.

# COMPLETION RESPONSE

Stop at completion and return: preflight evidence including envelope verification and both import
digests; 5A.0 amendment result and its validation; created path inventory with `derived_counts`
quoted and recomputed; import reconciliation; the four registered check names as implemented;
aggregate-gate behavior evidence; K01–K32 results by ID; this attempt's receipt path and canonical
digest; this attempt's report bundle paths and digests; the sixth index entry as written; exact git
status; external-copy verification; deviations; unresolved findings; and explicit confirmation that
no commit, push, merge, GitHub contact, installation, Stage 5B, Stage 6, Tessa, or deployment work
occurred.

Report this packet's SHA-256 from `task-packet.sha256`.

# TERMINAL STATES

Return exactly one of `COMPLETE`, `BLOCKED`, or `STOPPED`. `COMPLETE` requires every check K01–K32
to pass and is an implementer-level structural result only — **not** independent validation and
**not** owner acceptance (ADR-0003). Provider failure must produce `BLOCKED` or `STOPPED`, never a
false `COMPLETE`. A partial result reported as success is a governance failure.
