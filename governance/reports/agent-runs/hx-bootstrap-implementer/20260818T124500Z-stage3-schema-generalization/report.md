# STAGE 3 SCHEMA GENERALIZATION CORRECTIVE AMENDMENT — EXECUTION REPORT

| Control | Value |
|---|---|
| Attempt ID | `20260818T124500Z-stage3-schema-generalization` |
| Classification | Stage 3 corrective maintenance — not Stage 4 advancement |
| Contract revision | 1.0.1 (owner conditions incorporated) |
| Operational baseline | `40cb303e73a685e8213b23c491330aaa471290d7` |
| Branch | `bootstrap/repository-foundation` |
| Executed by | `hx-bootstrap-implementer` on `hxs-cp` |
| Terminal state | `COMPLETE` — implementer level only |
| Independent validation | **PENDING — not claimed** |

## 1. Sequencing exceptions — two, distinct

**REPORT-PLANE SEQUENCING EXCEPTION.** The canonical report plane
(`governance/reports/agent-runs/`) does not exist; it is Stage 4 scope and Stage 4 is
blocked. This bundle is therefore retained provisionally outside the repository, pending
governed import. This exception concerns the *report destination only*.

**No Library Read Gate exception.** `library/` existed at task entry with 57 tracked
files, so the gate ran normally. The receipt records `mode: full-gate`. The absent report
plane does not weaken, excuse, or reclassify the Library Read Gate.

## 2. Trigger

Stage 4 returned `BLOCKED` at the Library Read Gate: a genuine Stage 4 receipt produced six
Draft7 violations because `library-read-receipt.schema.yaml` pinned Stage 3 values as
`const`. Audit found the defect systemic across all four schemas — they described the
Stage 3 snapshot rather than governing an artifact class.

## 3. Remaining-constraint audit (condition 5)

Every `const`, `minItems`, `maxItems`, fixed enum, and exact count across all four schemas
was inventoried before mutation. Retained constraints and their justification as true
artifact-class invariants:

| Constraint | Where | Why retained |
|---|---|---|
| `const` schema identity (`*@1`) | all four, plus manifest `schema_version` | Version identity of the artifact class itself |
| `enum [technology, shared]` | manifest `kind`, catalog `kind` | Closed plane taxonomy |
| `const source-lock.yaml` / `references` / `sources` | manifest `governance` | Structural invariant of every governed library's layout |
| `enum` retention_mode / verification_status / temporal_status | source-lock | Closed taxonomies fixed by contract 2.1.1 section 8 |
| `pattern ^(technologies\|_shared)/…` | catalog `dir` | Structural plane invariant |
| `minItems: 1` sources / libraries / source_registry / reviewed_libraries | all | A lock, catalog, or receipt with zero entries is meaningless; an empty catalog must not validate |
| `minimum 100 / maximum 599` | source-lock `http_status` | HTTP protocol invariant |
| `minimum 0` byte_count, `minLength` fields | source-lock, manifest, catalog | Content-quality floors, stage-independent |
| `const completed` | receipt `verification.status` | A receipt is issued only when the gate completes; an incomplete gate yields BLOCKED with no receipt |
| `additionalProperties: false` | all four | Retained everywhere previously applicable (test H) |

**No unexplained snapshot pin remains.**

Constraints removed as snapshot values: receipt `agent_id`, `task_id`, `specification_id`,
`contract_revision`, `mode`, `sequencing_exception`, `operational_baseline`,
`reviewed_libraries` (8/8 + fixed enum); manifest `ownership`, `lifecycle_stage`;
source-lock `baseline`, `library` enum, `owning_library` enum; catalog `baseline`,
libraries 8/8, source_registry 33/33, `owning_library` enum x2, `citing_library` enum.

**Two pins found beyond the owner brief and also generalized:** the source-lock and catalog
eight-library enums on `library`, `owning_library`, and `citing_library` (five occurrences).
Left in place they would have failed test E independently of the counts.

## 4. Manifest field constraints (condition 4) — exact

| Field | Replacement |
|---|---|
| `library.ownership` | `pattern: '^[a-z0-9][a-z0-9-]*$'` |
| `library.lifecycle_stage` | `pattern: '^stage-[1-9][0-9]*-[a-z0-9][a-z0-9-]*$'` |

`stage-3-bootstrap` matches; future governed stages match; malformed identifiers
(`whenever`, `Some Agent`) are rejected — proven by test F.

Documented identifier patterns: **library identifier** `^[a-z0-9][a-z0-9-]*$`;
**source identifier** `^[a-z0-9][a-z0-9._-]*$` (unchanged, source IDs carry dots).

## 5. Conditional sequencing_exception

`sequencing_exception` was removed from `receipt.required` and made conditional:

- `mode: bootstrap-sequencing-exception` -> required, `const BOOTSTRAP SEQUENCING EXCEPTION`
- otherwise -> optional, and if present must be `none`

Both directions proven: the Stage 3 receipt validates under `then` (test A); a full-gate
receipt falsely claiming the exception is rejected, as is an exception-mode receipt omitting
it (test F).

## 6. Catalog cardinality (condition 3)

`libraries` and `source_registry` both: `minItems: 1`, `uniqueItems: true`, no maximum,
no exact count. Uniqueness and required fields retained. Empty collections rejected
(test F). Mandatory baseline-library membership moved to deterministic repository policy
validation, per the corrected schema description.

## 7. Test matrix — 43 cases, 0 failures

| Test | Cases | Result |
|---|---:|---|
| A — existing Stage 3 instances validate byte-unchanged | 18 | PASS |
| B — genuine Stage 4 receipt validates | 1 | PASS |
| C — Stage 5 agent receipt validates | 1 | PASS |
| D — Tessa independent-validation receipt validates | 1 | PASS |
| E — catalog with 9th library and 34th source validates | 1 | PASS |
| F — malformed inputs rejected | 15 | PASS |
| G — semantic validator rejects uncatalogued library | 2 | PASS |
| H — additionalProperties:false still enforced | 4 | PASS |

**One correction during execution, recorded rather than hidden:** the first run showed B, C,
D failing. The cause was defective *fixtures* — lowercase `t`/`z` in test timestamps where
real attempt IDs use uppercase `T`/`Z`. The schema had correctly rejected malformed task
IDs. Fixtures were corrected; the schema was not weakened to accommodate them.

**Stronger than the fixtures:** this amendment's own receipt — `mode: full-gate`, two
reviewed libraries, baseline `40cb303e…` — validates against the corrected schema and
passes the semantic catalog check. The generalization is proven on a real artifact.

## 8. Repository mutation set

Exactly four files modified. No file created, deleted, or renamed. `library/` remains 57
tracked files. No Stage 4, 5, or 6 path created.

| Path | Previous SHA-256 | Current SHA-256 |
|---|---|---|
| `library/_schemas/library-read-receipt.schema.yaml` | `7ff969d3750c30c4398db2c9582682cde0a44278c2517cb26dd7167ddd7b624f` | `70ffdeab6d1ae93780cd24287bda8ae5c5ed73d63a00b4594c6f519161f3dec4` |
| `library/_schemas/library-manifest.schema.yaml` | `fe0edfd9217eec3ca43cd8ea1ca4103798c0751d06442a4a4c63f8dac77d2027` | `550a68a87d21f782931a265fb81f0f491c8c2757af90b060fb0bf4e150dde79b` |
| `library/_schemas/source-lock.schema.yaml` | `6eddc9a147ec8765d021ec99f719284ee7a09a6506d55421a6ffa981f1d5cd42` | `a941a7cde660176c79912d34b1381409649f864954906fb500b0cf4237d624df` |
| `library/_schemas/library-catalog.schema.yaml` | `c7f6447fd7d2beb64d2c8b555496afce0a5e0156b99b649c917527ea7e585ca7` | `344da5d19c3db5bb8caa9c0ab6133d714f3415d95697bc10b8c1d0f86684c531` |

Schema `description` blocks were also corrected where they asserted "eight governed
libraries" / "the eight-library registry" — stale snapshot language that contradicted the
generalized constraints.

## 9. Integrity dependency closure

The four previous digests are recorded in exactly two artifacts, both external, both
accepted, both **byte-unchanged**: the Stage 3 `library-read-receipt.yaml`
(`post_creation_reads`) and the Stage 3 `report.md` (section 12 inventory). Zero digest
references exist inside `library/`; no `$ref` cross-references exist between schemas.
Supersession is recorded additively in `schema-supersession.yaml`. The prior digests remain
true point-in-time facts about Stage 3 execution.

## 10. F1 — recorded, deliberately uncorrected

All 57 `post_creation_reads` entries in the Stage 3 receipt record paths of the form
`../../tmp/hx3-acq/library/…` — a relative path into a volatile `/tmp` staging tree rather
than canonical repository paths. Content provenance is nonetheless intact: all 57 digests
were re-verified against the repository files, 57 matched, 0 absent, 0 mismatched. Per owner
instruction the Stage 3 receipt was not modified. Carried to Tessa.

## 11. Boundary confirmations

No source acquisition. No new library content. No Stage 4/5/6 implementation or path. No
host contact, installation, deployment, push, or merge. No Stage 3 instance modified to make
it pass. The permanent repository validator was not created; the semantic checker here is
transient amendment evidence and Stage 5 retains responsibility for installing the permanent
validator.

## 12. Carried forward

- Stage 5 must install the permanent deterministic validator, including semantic
  catalog-membership checking and the mandatory baseline-library set.
- Blocked Stage 4 attempt and captures preserved for later governed import.
- Blocked Stage 4 packet `1f920f65…` not reused; replacement built against the new baseline.
- F1 path-provenance defect carried to Tessa.
- Independent Tessa validation remains pending and is not claimed.
