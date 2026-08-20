# HX TASK PACKET — STAGE 4 REPORTING, EVIDENCE, AND SPECIFICATION TEMPLATES

| Control | Value |
|---|---|
| Contract revision | **1.2.0** |
| Task / attempt ID | `20260818T171623Z-stage4-reporting-evidence-templates` |
| Specification | FOUNDATION-0001, Stage 4 of 6 |
| Operational baseline | `5d16c0885300b28d0272310b5e605d43ddc9eea5` |
| Branch | `bootstrap/repository-foundation` |
| Host | `hxs-cp` |
| Repository | `/opt/HX-Ai-Platform` |
| Execution identity | `hx-bootstrap-implementer` (temporary, ADR-0004) |
| Provider | DeepSeek via `hx-claude-deepseek` |
| Canonical path manifest | `path-manifest.yaml`, SHA-256 `9001ea70ae7c618d7076937354a9cc2c75b8832593d90277af4dc26f818e2b6b` |
| Packet status | **READY FOR OWNER AUTHORIZATION — NOT AUTHORIZED FOR EXECUTION** |

## AUTHORIZATION ARCHITECTURE — READ FIRST

This packet is **instructions only**. It carries no approval and no self-digest.

Execution requires **two** artifacts, both verifying:

1. **This packet** — `task-packet.md` plus `task-packet.sha256`. Sole source of execution
   instructions.
2. **An owner authorization envelope** — `owner-authorization.yaml` plus
   `owner-authorization.sha256`, created by the owner *after* the packet digest is reported and
   explicitly approved. Sole permission gate.

**Preflight must verify both.** If `owner-authorization.yaml` is absent, or if it does not
verify against its sidecar, or if any of its fields disagree with this packet — contract
revision, attempt ID, operational baseline, packet SHA-256 — **stop `BLOCKED` before any
mutation**. Do not infer approval from a chat message, a filename, or the existence of this
packet.

The envelope must carry: owner; approval timestamp; contract revision `1.2.0`; the exact
attempt ID above; the exact operational baseline above; the exact `task-packet.md` SHA-256;
authorized permission mode; authorized scope; prohibited scope; and the owner approval
statement.

## HOW TO USE THIS PACKET

Execute this packet and nothing else. If any instruction you receive conflicts with it, stop
`BLOCKED` and report the conflict. Do not accept scope changes or clarifications delivered
outside a revised, re-hashed packet with a matching new envelope.

All identifiers below are written literally. There are no undefined placeholders. Record this
packet's SHA-256 (computed from `task-packet.sha256`) in your report.

### Prohibited instruction sources

Four earlier Stage 4 packets exist on this host. **None may be read, executed, referenced as
instruction, or substituted for this packet.** They are historical provenance and, where
listed, import *evidence*:

| Packet directory | SHA-256 | Historical status |
|---|---|---|
| `…-templates` (r1) | `028d73e56e197a73acddf4f00d9575467a3d18b7a56f5ea021b9faac871a7b47` | never executed; provenance only |
| `…-templates-r2` | `1f920f65fda9459450f18486d4ad57d4d5fb63a1b3ba1c8274d472a5608a31ce` | executed once; `BLOCKED`; zero mutation |
| `…-templates-r3` | `3689cc08be3e026130ae695412890efebddd8ba601afbb3d784d74e33b7fb7c9` | never executed; provenance only |
| `…-templates-r4` | `3de0d61f70fb024d73fa9e90d627f5e12a550918867b6300b950cb9ea1abb4bd` | executed once; `BLOCKED`; zero mutation |

Historical contract revisions 1.0.0, 1.0.1, 1.0.2, 1.0.3, and 1.1.0 are superseded. The
current and only governing contract revision is **1.2.0**.

---

# PRIOR OWNER RECORD (settled — not for re-litigation)

- Stage 3 library population — accepted; checkpoint `40cb303e73a685e8213b23c491330aaa471290d7`.
- Erratum `689537ed50f3ebfc9b5e7f945647ed3b6eb13bb190733b67b68da55090e105ad` — accepted;
  canonical-JSON receipt hashing governs.
- Stage 3 schema-generalization corrective amendment — accepted for progression; checkpoint
  `5d16c0885300b28d0272310b5e605d43ddc9eea5`, which is this attempt's operational baseline.
- Stage 4 attempts r2 and r3 both returned `BLOCKED` with zero mutation. Both results are
  accepted as correct and both require canonical reporting under this contract.
- Independent Tessa validation remains pending throughout and must not be claimed.

---

# STAGE 4 EXECUTION CONTRACT — REVISION 1.2.0

## 1. Preflight — fail closed

1. Owner authorization envelope present and verifying, with every field matching this packet
   (see AUTHORIZATION ARCHITECTURE).
2. `task-packet.sha256` verifies against `task-packet.md`.
3. `path-manifest.yaml` SHA-256 equals
   `9001ea70ae7c618d7076937354a9cc2c75b8832593d90277af4dc26f818e2b6b`.
4. `git rev-parse HEAD` equals `5d16c0885300b28d0272310b5e605d43ddc9eea5`.
5. Working tree clean (`git status --porcelain` empty). Preflight condition only.
6. Branch is `bootstrap/repository-foundation`.
7. `library/` exists with 57 tracked files.
8. `evidence/`, `governance/reports/`, `specs/_template/`, `tests/` all absent.
9. The four corrected schema digests match:

   | Schema | SHA-256 |
   |---|---|
   | `library/_schemas/library-read-receipt.schema.yaml` | `70ffdeab6d1ae93780cd24287bda8ae5c5ed73d63a00b4594c6f519161f3dec4` |
   | `library/_schemas/library-manifest.schema.yaml` | `550a68a87d21f782931a265fb81f0f491c8c2757af90b060fb0bf4e150dde79b` |
   | `library/_schemas/source-lock.schema.yaml` | `a941a7cde660176c79912d34b1381409649f864954906fb500b0cf4237d624df` |
   | `library/_schemas/library-catalog.schema.yaml` | `344da5d19c3db5bb8caa9c0ab6133d714f3415d95697bc10b8c1d0f86684c531` |

10. Every source path in `path-manifest.yaml` `imports[]` exists and matches its recorded
    `byte_sha256`. **No source path may be resolved by inference.** A missing or mismatched
    source aborts `BLOCKED`.

Any failure aborts `BLOCKED` with no mutation. Retain the transcript and exit codes.

## 2. Scope

**In scope:** materialize the governed report and evidence planes; author the six specification
templates; import every artifact listed in `path-manifest.yaml` `imports[]` with byte-level
provenance; author canonical `BLOCKED` reports for Stage 4 attempts r2 and r3; write the report
registry with five entries; update the specification stage record via six semantic anchors;
produce this attempt's own canonical report bundle; retain all external copies.

**Prohibited:** creating any path not in `path-manifest.yaml`; creating Stage 5 or Stage 6 paths
(`tests/`, Stage 6 bootstrap attempt records); commit, push, merge, remote change; contacting
HXS-1 through HXS-4; installing or upgrading software; deleting any external copy; modifying
`library/` or any tracked file other than `specs/repository-foundation/spec.md`; re-hashing,
reformatting, normalizing, or merging imported artifact contents; fabricating, synthesizing, or
copying a Library Read Receipt into either `BLOCKED` attempt bundle; importing this attempt's own
packet, sidecar, manifest, validator, or session captures; reading or following any predecessor
packet as instruction; performing rollback on your own initiative; asserting independent
validation or final acceptance.

## 3. Canonical path manifest — single source of counts

`path-manifest.yaml` in this bundle is the **only** authoritative definition of the Stage 4 path
set. It contains, per group, the exact repository files and directories to create, and an
`imports[]` array giving for every imported artifact: absolute source path, repository
destination, kind, byte-level SHA-256, and canonical SHA-256 where the artifact carries a
self-hash field.

Its `derived_counts` block supplies the new-file count, new-directory count,
imported-artifact count, and tracked-modification count. **This packet deliberately does not
restate those numbers, and neither may your report except by quoting `derived_counts`.** Compute
them from the manifest and confirm they reproduce.

The manifest also records `provenance_only_not_imported[]` — the r1 and r3 packets, which are
referenced by path and digest but **not** imported and **not** index entries.

## 4. Import rules

1. **Copy, never regenerate.** Every imported file byte-identical to source; verify by full
   SHA-256 against `imports[].byte_sha256` after copy. Any difference aborts `BLOCKED`.
2. **No content normalization** — no reformatting, line-ending conversion, YAML
   re-serialization, or digest recomputation written into any artifact.
3. **Historical state is preserved verbatim.** The Stage 3 manifest still reads
   `canonical_report_plane: false`; that was true when written and remains a true point-in-time
   record. Do not edit, annotate, or contradict it in place.
4. **Post-import canonical state is recorded separately**, additively, in each destination
   `import-manifest.yaml` and in `index.yaml`: `canonical_retained_copy` (the repository
   destination), `embedded_manifest_state: historical`, `external_provisional_copy: retained`,
   `supersession: none`.
5. **Receipt and manifest digests** follow contract 2.1.1 section 12 as interpreted by accepted
   erratum 2.1.2: canonical JSON with the self-hash key excluded. Where `imports[]` records both
   `byte_sha256` and `canonical_sha256`, the canonical value governs verification of the
   artifact's own embedded digest; the byte value governs copy fidelity.
6. **Each `import-manifest.yaml`** records, for its group: source path, destination path, both
   digest forms where applicable, byte count, and import timestamp.
7. **Mode normalization.** Stage 3 session captures are mode `0664`; set them `0600` before
   import and assert their directory is `0700`. `chmod` alters no bytes, so all three digests
   must be **unchanged** afterward — a changed digest indicates corruption and aborts `BLOCKED`.
   Record pre- and post-change modes and digests. Stage 4 r2 and r3 captures are already `0600`;
   assert rather than change.
8. **Verification artifacts are evidence, not tooling.** The amendment's harness, semantic
   checker, and fixtures import as the record of a transient run. Do not invoke them as
   repository tests. Stage 5 owns the permanent validator.
9. **Absent receipts are evidence.** Neither `BLOCKED` bundle contains a
   `library-read-receipt.yaml`, because neither attempt could produce one. State the absence and
   its cause explicitly in each `report.md` and `manifest.yaml`. Creating one would falsify the
   record.

## 5. Canonical BLOCKED reports

Author two reports during this attempt, from each blocked attempt's immutable packet, session
captures, and zero-mutation evidence. Neither is a receipt-bearing bundle.

**Attempt `20260818T115121Z-stage4-reporting-evidence-templates-r2`** — executed packet
`1f920f65fda9459450f18486d4ad57d4d5fb63a1b3ba1c8274d472a5608a31ce` under historical contract
1.0.2. Cause: the Library Read Receipt schema pinned Stage 3 values as `const`, so no valid
Stage 4 receipt could exist. Record: terminal state `BLOCKED`; zero repository mutation; no
rollback; and that the defect was corrected by attempt
`20260818T124500Z-stage3-schema-generalization`.

**Attempt `20260818T115121Z-stage4-reporting-evidence-templates-r3`** — executed packet
`3de0d61f70fb024d73fa9e90d627f5e12a550918867b6300b950cb9ea1abb4bd` under historical contract
1.1.0. Cause: internal packet defects — the packet declared itself unapproved and named the wrong
approval target; its attempt identity and contract revision were self-contradictory; counts and
check totals disagreed; a placeholder was undefined. Record: terminal state `BLOCKED`; zero
repository mutation; no rollback; that the findings were accepted as correct; and that this
contract 1.2.0 supersedes that packet.

## 6. Report registry — exactly five entries

`governance/reports/agent-runs/index.yaml` must contain exactly five attempt entries. All carry
agent `hx-bootstrap-implementer` and validation status
`Tessa independent validation pending`.

| # | attempt ID | stage | historical contract | executed packet SHA-256 | implementer status | receipt |
|---|---|---|---|---|---|---|
| 1 | `20260818T101138Z-stage3-library-population` | 3 | 2.1.1 | `65e4fb0d36a5e83a036194b3cad8f13e588ec2230ddf383a6cdd499ec08d5f10` | `COMPLETE` | present |
| 2 | `20260818T124500Z-stage3-schema-generalization` | 3 corrective | 1.0.1 | none — executed from an approved contract without a packet | `COMPLETE` | present |
| 3 | `20260818T115121Z-stage4-reporting-evidence-templates-r2` | 4 | 1.0.2 | `1f920f65fda9459450f18486d4ad57d4d5fb63a1b3ba1c8274d472a5608a31ce` | `BLOCKED` | **absent — cause recorded** |
| 4 | `20260818T115121Z-stage4-reporting-evidence-templates-r3` | 4 | 1.1.0 | `3de0d61f70fb024d73fa9e90d627f5e12a550918867b6300b950cb9ea1abb4bd` | `BLOCKED` | **absent — cause recorded** |
| 5 | `20260818T171623Z-stage4-reporting-evidence-templates` | 4 | 1.2.0 | this packet, digest from `task-packet.sha256` | **actual runtime terminal state** | present |

Entry 5's status must be whatever this attempt actually reaches. **Do not pre-write `COMPLETE`.**

Entry 1 additionally records erratum
`689537ed50f3ebfc9b5e7f945647ed3b6eb13bb190733b67b68da55090e105ad`; entry 2 records
`schema-supersession.yaml` as additive. Packets r1 and r3 are **not** entries.

No entry may claim independent validation or final acceptance.

## 7. Specification update — six exact semantic anchors

`specs/repository-foundation/spec.md` is the only tracked file you may modify. Each anchor occurs
exactly once. Assert a match count of exactly 1 for all six **before writing anything**; any
anchor matching zero or more than once aborts `BLOCKED` with no file written. Do not use line
numbers.

| ID | Anchor (exact string) | Replacement intent |
|---|---|---|
| A1 | `status: In Progress — Stage 2 of 6; accepted for progression` | Stage 4 of 6, in execution under contract 1.2.0 |
| A2 | `\| Stage 3 \| Governed local-library population \| Requires separate owner approval \|` | Owner-accepted for progression; corrective amendment accepted at `5d16c0885300b28d0272310b5e605d43ddc9eea5`; Tessa validation pending |
| A3 | `\| Stage 4 \| Reporting, evidence, receipts, and specification templates \| Requires separate owner approval \|` | In execution under contract 1.2.0 |
| A4 | `\| 2026-08-18 \| 1.9.0 \| Stage 2 implementer verification: PASS` | Append row 1.10.0 recording Stage 3 acceptance, erratum 2.1.2, the schema-generalization amendment, the two BLOCKED Stage 4 attempts, and this Stage 4 execution |
| A5 | `└── hx-bootstrap-implementer/          [S4 dir; populated S6]` | `[S4 dir; Stage 3, amendment, two blocked Stage 4 attempts, and current Stage 4 attempt recorded S4; bootstrap attempt S6]` |
| A6 | `├── hxs-cp/                                    [S4 governed-empty; bootstrap evidence S6]` | `[S4; Stage 3, amendment, and blocked Stage 4 attempt evidence imported S4; bootstrap evidence S6]` |

## 8. This attempt's own evidence — external, referenced, not imported

This attempt's `task-packet.md`, `task-packet.sha256`, `path-manifest.yaml`,
`validate-packet.py`, `owner-authorization.yaml`, `owner-authorization.sha256`, and its session
captures remain **external**. Importing the execution evidence of the run creating the evidence
plane is recursive and prohibited.

This attempt's `manifest.yaml` must reference them by absolute path, marked
`retention: external; pending Stage 6 bootstrap import`. Hash the packet, sidecar, manifest,
validator, and envelope — all stable. Session captures are still being written while this attempt
runs: record their paths and mark digests `deferred to Stage 6 import`, stating that reason
explicitly rather than recording a value that will not reproduce.

## 9. Library Read Gate (HX-SD-003) — full gate, no exception

`library/` exists at task entry with 57 tracked files. **No bootstrap sequencing exception
applies to the gate.** Complete it before any Stage 4 write.

1. Read governance and agent instructions: `AGENTS.md`, `CLAUDE.md`, `.claude/AGENTS.md`,
   `knowledge/instructions.md`, `governance/policy/agent-execution-and-reporting.md`,
   `governance/policy/agent-operating-model.md`, `governance/policy/repository-identity.md`,
   `governance/directives/hx-sd-001` through `hx-sd-006`,
   `specs/repository-foundation/spec.md`.
2. Read `library/README.md`, `library/catalog/index.yaml`, and for each library you select its
   `library.yaml`, `source-lock.yaml`, and required references. Record your selection rationale,
   including why any library was judged not applicable.
3. Verify provenance and hashes where a library contract requires it.
4. Produce a receipt for attempt `20260818T171623Z-stage4-reporting-evidence-templates`,
   validating against `library/_schemas/library-read-receipt.schema.yaml`, with `mode: full-gate`
   and `sequencing_exception` omitted or `none`, hashed per erratum 2.1.2. It must be distinct
   from every prior receipt.
5. Write it to
   `governance/reports/agent-runs/hx-bootstrap-implementer/20260818T171623Z-stage4-reporting-evidence-templates/library-read-receipt.yaml`.

If the receipt cannot be completed, stop `BLOCKED`.

## 10. Acceptance checks

| ID | Check |
|---|---|
| C01 | Owner authorization envelope verified; all fields match this packet |
| C02 | `task-packet.sha256` verifies; `path-manifest.yaml` digest matches section 1 |
| C03 | Created path set is exactly the manifest's file and directory set — no undeclared path, no missing declared path, bijective both ways |
| C04 | `derived_counts` reproduce when recomputed from the manifest |
| C05 | No Stage 5 or Stage 6 path exists; `tests/` absent |
| C06 | Every `imports[]` artifact byte-identical to source at its recorded `byte_sha256` |
| C07 | Every `import-manifest.yaml` maps its group completely; mappings resolve both ways |
| C08 | Stage 3 captures are `0600`, directory `0700`, digests unchanged by `chmod`; r2 and r3 captures asserted `0600` |
| C09 | Imported Stage 3 manifest byte-identical and still contains `canonical_report_plane: false` unaltered |
| C10 | Every canonical digest in `imports[]` reproduces under erratum 2.1.2 |
| C11 | Post-import canonical-state fields present in every `import-manifest.yaml` and in `index.yaml`; no historical state contradicted |
| C12 | `index.yaml` contains exactly five entries per section 6, with actual statuses |
| C13 | Entry 5 records this attempt's actual terminal state, not a pre-written value |
| C14 | Packets r1 and r3 are absent from `index.yaml` |
| C15 | Both `BLOCKED` bundles exist with `report.md` and `manifest.yaml`, recording cause, zero mutation, and no rollback |
| C16 | Neither `BLOCKED` bundle contains a `library-read-receipt.yaml`; both state the absence and its cause |
| C17 | Six agent directories exist with `README.md`; report/evidence boundary stated in `governance/reports/agent-runs/README.md` and `evidence/README.md` |
| C18 | All six specification templates require a Library Read Receipt and governed report/evidence paths (R11) |
| C19 | This attempt's receipt validates, uses `mode: full-gate`, is distinct from all prior receipts, and its canonical hash reproduces |
| C20 | This attempt's `manifest.yaml` canonical hash reproduces with `manifest_sha256` excluded |
| C21 | This attempt's `manifest.yaml` references its external evidence per section 8, with capture digests deferred and the reason stated |
| C22 | No recursive self-import: this attempt's packet, sidecar, manifest, validator, envelope, and captures are absent from the repository |
| C23 | All external copies still exist and still hash-verify; nothing deleted |
| C24 | `specs/repository-foundation/spec.md` is the only tracked file modified; all six anchors matched exactly once and were replaced |
| C25 | `library/` unmodified; 57 files still tracked; four schema digests unchanged |
| C26 | No secrets, credentials, or binaries in any created path |
| C27 | Git boundary: `HEAD` remains `5d16c0885300b28d0272310b5e605d43ddc9eea5`; zero staged; zero new commits; working-tree changes confined to the manifest path set plus the single authorized modification |
| C28 | No predecessor packet was read or followed as instruction |
| C29 | The Stage 3 receipt's `/tmp/hx3-acq/` staging paths remain byte-unchanged (historical defect F1, recorded and uncorrected) |
| C30 | No claim of independent validation or final acceptance anywhere in created content |

## 11. Rollback — proposed recovery procedure only

```
rm -rf evidence/ governance/reports/ specs/_template/
git checkout -- specs/repository-foundation/spec.md
```

**You must not perform rollback** — not on failure, not on abort, not on your own initiative. A
failed or blocked attempt **halts in place and reports**; the owner decides what happens to the
partial state. If you believe recovery is warranted, enumerate the exact paths that would be
removed and report that enumeration without acting on it. Rollback, if later authorized, deletes
no external artifact.

## 12. Historical lineage (labeled historical — not current instruction)

Stage 4 contract revisions 1.0.0, 1.0.1, 1.0.2, 1.0.3, and 1.1.0 are superseded by 1.2.0.
Packets r1 and r3 were never executed. Packets r2 and r4 each executed once and returned
`BLOCKED` with zero mutation; both results are accepted as correct and are reported canonically
under this contract. Attempt IDs `20260818T115121Z-stage4-reporting-evidence-templates-r2` and
`-r3` name those two executions. The bare ID `20260818T115121Z-stage4-reporting-evidence-templates`
is retired and must not be used as a directory name.

---

# COMPLETION RESPONSE — REQUIRED

Stop at completion and return:

1. Preflight evidence, including envelope verification and all source-path digest checks.
2. Created path inventory, and `derived_counts` quoted from `path-manifest.yaml` with your
   recomputation confirming them.
3. Import reconciliation for every `imports[]` artifact: source, destination, digests, byte
   count, modes.
4. Mode-normalization record with pre- and post-change digests.
5. Post-import canonical-state fields as written.
6. Anchor results: match count per anchor A1–A6 and replacement confirmation.
7. Results for all checks C01–C30, by ID.
8. This attempt's Library Read Receipt: path, canonical digest, libraries selected, rationale.
9. This attempt's report bundle: paths and canonical digests.
10. All five `index.yaml` entries as written, with entry 5 showing the actual terminal state.
11. Both `BLOCKED` bundles: paths, digests, and explicit statement that no receipt exists and why.
12. This attempt's external evidence references, with digests or the stated deferral reason.
13. Exact Git status: HEAD, staged count, tracked modifications, untracked summary.
14. External copies: existence and hash re-verification.
15. Explicit confirmation that no predecessor packet was read or followed as instruction.
16. Explicit confirmation that the Stage 3 receipt's F1 staging paths remain unmodified.
17. Exceptions, blocked items, and unresolved findings.
18. Explicit confirmation that no commit, push, merge, host contact, installation, deployment,
    rollback, recursive self-import, or Stage 5/6 work occurred.

Report this packet's SHA-256, taken from `task-packet.sha256`.

# TERMINAL STATES

Return exactly one of `COMPLETE`, `BLOCKED`, or `STOPPED`.

- `COMPLETE` — every check C01–C30 passed. Implementer-level structural result only. **Not**
  independent validation and **not** final acceptance (ADR-0003).
- `BLOCKED` — a required authority, artifact, digest, anchor, receipt, path, or check could not
  be satisfied. Report what is missing. Do not improvise. Do not roll back.
- `STOPPED` — an owner stop, safety boundary, secret-exposure risk, or unauthorized mutation
  condition ended the attempt.

A partial result reported as success is a governance failure. Provider failure must produce
`BLOCKED` or `STOPPED`, never a false `COMPLETE`.
