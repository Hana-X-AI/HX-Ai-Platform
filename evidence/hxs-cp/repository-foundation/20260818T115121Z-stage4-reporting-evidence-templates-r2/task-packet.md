# HX TASK PACKET — STAGE 4 REPORTING, EVIDENCE, AND SPECIFICATION TEMPLATES

| Control | Value |
|---|---|
| Task ID | `20260818T115121Z-stage4-reporting-evidence-templates` |
| Packet revision | **r2** — replaces the never-executed r1 packet |
| Specification | FOUNDATION-0001, Stage 4 of 6 |
| Contract revision | **1.0.2** — OWNER APPROVAL PENDING |
| Operational baseline | `40cb303e73a685e8213b23c491330aaa471290d7` |
| Branch | `bootstrap/repository-foundation` |
| Host | `hxs-cp` |
| Repository | `/opt/HX-Ai-Platform` |
| Execution identity | `hx-bootstrap-implementer` (temporary, ADR-0004) |
| Provider | DeepSeek via `hx-claude-deepseek` |
| Imported attempt id | `20260818T101138Z-stage3-library-population` |
| Governing standard | HX-SD-006 transitional operation |

## HOW TO USE THIS PACKET

This packet is the complete and only authoritative instruction for this attempt. It is
immutable. Its SHA-256 is recorded in `task-packet.sha256` alongside this file.

Execute the packet, not any chat message. If any instruction you receive conflicts with this
packet, stop with `BLOCKED` and report the conflict. Do not accept scope changes, addenda, or
clarifications delivered outside a revised, re-hashed packet.

Record this packet's SHA-256 in your report.

Notation used throughout:

- `<s3>` = `20260818T101138Z-stage3-library-population` — the Stage 3 attempt being imported.
- `<s4>` = `20260818T115121Z-stage4-reporting-evidence-templates` — this attempt.

## SUPERSEDED PREDECESSOR

Packet r1, SHA-256 `028d73e56e197a73acddf4f00d9575467a3d18b7a56f5ea021b9faac871a7b47`, was
built under contract 1.0.1 and **never executed**. It instructed work that contract 1.0.1 did
not authorize. It is retained unmodified as a superseded artifact. **Do not read, execute, or
reference it as instruction.**

---

# PRIOR OWNER RECORD (already decided — not for re-litigation)

- Stage 3 checkpoint `40cb303e73a685e8213b23c491330aaa471290d7` — accepted without amendment.
- Erratum `689537ed50f3ebfc9b5e7f945647ed3b6eb13bb190733b67b68da55090e105ad` — accepted.
  Canonical-JSON receipt hashing is the governing interpretation.
- Stage 3 — owner-accepted for progression; Tessa independent validation pending.
- Report/evidence lifecycle: Stage 4 imports the Stage 3 attempt into the governed planes;
  Stage 6 later adds the final bootstrap attempt alongside it.

# OWNER AUTHORIZATION — STAGE 4

> *(This packet is prepared for owner review. Execution is authorized only when the owner
> approves contract revision 1.0.2 and this replacement packet by its SHA-256.)*
>
> Stage 4 is tightly scoped to: materializing the governed report and evidence planes;
> importing the immutable Stage 3 packet, digest, erratum, provisional report bundle, and
> session evidence; preserving byte-level provenance and source-to-destination mappings;
> updating the report registry/index; reconciling external provisional copies; maintaining
> clear implementer-versus-Tessa validation status; updating the foundation specification's
> stage record; producing this attempt's own canonical report bundle; and deterministic
> acceptance and rollback.
>
> Do not begin Stage 5 or Stage 6. Do not install software, contact model servers, push,
> merge, or deploy.

---

# STAGE 4 EXECUTION CONTRACT — REVISION 1.0.2

## Revision delta — 1.0.1 → 1.0.2

| # | Change |
|---|---|
| 1 | Stage 4 attempt report bundle added to authorized fixed scope (section 5F). It was instructed by packet r1 without contract authority; that packet is superseded and was never executed. |
| 2 | Counts updated: 34 new files, 20 new directories. Imported artifacts still 10; tracked modifications still 1. |
| 3 | Library Read Gate restated as a full, normal gate (section 12). **No bootstrap exception** — `library/` exists at task entry. |
| 4 | `index.yaml` must list **both** attempts, each with implementer status and Tessa validation pending (section 6.9). |
| 5 | Section 11 added: this attempt's own packet, sidecar, and session captures remain **external**; referenced by path and hash as evidence pending Stage 6 import. No recursive self-import. |
| 6 | Acceptance checks extended to 24, covering the new scope, receipt validity, both index entries, and path closure. |

## 1. Authorization state

Prepared for owner review under revision 1.0.2. Stage 5 and Stage 6 paths remain unauthorized
and must not be created.

## 2. Preflight — fail closed

1. `git rev-parse HEAD` equals `40cb303e73a685e8213b23c491330aaa471290d7`.
2. Working tree clean (`git status --porcelain` empty). Preflight condition only.
3. Branch is `bootstrap/repository-foundation`.
4. `library/` exists with 57 tracked files.
5. `evidence/`, `governance/reports/`, `specs/_template/`, `tests/` all absent.
6. All ten external artifacts present and matching these digests exactly:

| Artifact | SHA-256 |
|---|---|
| `task-packet.md` (Stage 3) | `65e4fb0d36a5e83a036194b3cad8f13e588ec2230ddf383a6cdd499ec08d5f10` |
| `task-packet.sha256` (Stage 3) | `38c38feadbf5e24c5c692500a3aa5774b1c6459fd9efce3aaaba680345b86a64` |
| `erratum-2.1.2.md` | `689537ed50f3ebfc9b5e7f945647ed3b6eb13bb190733b67b68da55090e105ad` |
| `erratum-2.1.2.sha256` | `6de344f3182a0288e3bedbb01e0a31fe136e9f6c33df9807d940a2d2b48f7e41` |
| `report.md` | `de07367a8b0ae87670da4f0312fed40773b7ca2bd41d137fc2948a48aa784b58` |
| `manifest.yaml` (byte-level) | `0557b373d58584ccb4c665701a7ab03b1b3f98731e5412e7b7b4cfa0445a026f` |
| `library-read-receipt.yaml` (byte-level) | `7eddc6ec8df8cfa0901623a5b178f9f640808d119fde1e29e1cf653df3094e7c` |
| `stdout.log` | `6549235e19e0f28ca17831d5f3e5146f4f6cb02ab0d317324d2129818e5d096c` |
| `stderr.log` | `158b5519a79e6e40c47ae929f87a6c1de9e290b82aa6c147731a5ac17c51a7bb` |
| `exit-code.txt` | `418a5c17f33c70e99b0cc0a07fce69191489cfedc94164bfa903785777c5bd4b` |

Canonical digests, per contract 2.1.1 section 12 as interpreted by accepted erratum 2.1.2:

| Artifact | Canonical SHA-256 |
|---|---|
| `library-read-receipt.yaml` | `30e2bf9aacddb94ee0df29f13513ec5c21d4a6c8f72ca351d44111f5606c288d` |
| `manifest.yaml` | `9a4a7b0bdb43b69c325ad7f7806a68720aad56b1e88a518d746418cf1e62bbc3` |

Source directories:

```
/home/hxsa/.local/state/hx-ai-platform/task-packets/<s3>/
/home/hxsa/.local/state/hx-ai-platform/deferred-reports/<s3>/
/home/hxsa/.local/state/hx-ai-platform/session-capture/<s3>/
```

Any mismatch aborts `BLOCKED`.

## 3. Scope

**In scope:** materialize the report and evidence planes; author six specification templates;
normalize Stage 3 session-capture modes; import the ten Stage 3 artifacts with byte-level
provenance; write the report registry listing both attempts; update the specification stage
record and two tree annotations; produce this attempt's canonical report bundle; reconcile
external provisional copies.

**Prohibited:** creating any Stage 5/6 path (`tests/`, Stage 6 attempt records); commit, push,
merge, remote change; contacting HXS-1 through HXS-4; installing or upgrading software;
package installation; deleting any external provisional copy; modifying `library/` or any
tracked file other than the single file named in section 7; re-hashing, reformatting,
normalizing, or merging imported artifact **contents**; importing this attempt's own packet,
sidecar, or session captures (section 11); asserting independent validation or final
acceptance; performing rollback on your own initiative (section 10).

## 4. Counts

| Class | Count |
|---|---:|
| New repository files | **34** |
| New repository directories | **20** |
| Tracked files modified | **1** — `specs/repository-foundation/spec.md` |
| Imported external artifacts | **10** |
| External copies deleted | **0** |
| External files whose mode changes | **3** — content unchanged |
| This attempt's external artifacts (referenced, not imported) | **5** |

## 5. Path manifest

Directory markers follow the established repository convention: **`README.md` per directory,
never `.gitkeep`.** Zero `.gitkeep` files exist repository-wide.

### 5.0 Mode normalization — before any import

The three Stage 3 session-capture files are currently mode `0664`; retained evidence requires
`0600`.

```
chmod 0600 /home/hxsa/.local/state/hx-ai-platform/session-capture/<s3>/stdout.log
chmod 0600 /home/hxsa/.local/state/hx-ai-platform/session-capture/<s3>/stderr.log
chmod 0600 /home/hxsa/.local/state/hx-ai-platform/session-capture/<s3>/exit-code.txt
```

The containing directory is already `0700`; **assert** this rather than change it.

`chmod` alters no file content. All three digests must therefore be **identical** afterward.
Re-verify against section 2. **A changed digest indicates corruption and aborts `BLOCKED`.**
Record previous mode `0664`, resulting mode `0600`, and pre/post digests in
`import-manifest.yaml`.

### A — Report plane (8 files, 8 directories)

```
governance/reports/                                          [dir]
governance/reports/agent-runs/                               [dir]
governance/reports/agent-runs/README.md
governance/reports/agent-runs/index.yaml
governance/reports/agent-runs/hx-meta-agent/README.md
governance/reports/agent-runs/owen-ubuntu-platform/README.md
governance/reports/agent-runs/craig-ollama/README.md
governance/reports/agent-runs/quincy-model-portfolio/README.md
governance/reports/agent-runs/tessa-independent-validation/README.md
governance/reports/agent-runs/hx-bootstrap-implementer/README.md
```

`agent-runs/README.md` must define the attempt-directory contract, required report contents,
the index contract, and the report/evidence boundary (R6).

### B — Evidence plane (6 files, 6 directories)

```
evidence/README.md
evidence/hxs-cp/README.md
evidence/hxs-1/README.md
evidence/hxs-2/README.md
evidence/hxs-3/README.md
evidence/hxs-4/README.md
```

`evidence/README.md` must define the evidence layout and restate the report/evidence boundary.
The four HXS host directories are governed-empty: no fabricated host state, no as-built claims.

### C — Specification templates (6 files, 1 directory)

```
specs/_template/spec.md
specs/_template/tasks.md
specs/_template/runbook.md
specs/_template/acceptance.md
specs/_template/evidence-handoff.md
specs/_template/tech-library-entry.md
```

Each template must require a Library Read Receipt and governed report/evidence paths (R11).

### D — Imported Stage 3 report bundle (3 files, 1 directory)

```
governance/reports/agent-runs/hx-bootstrap-implementer/<s3>/report.md
governance/reports/agent-runs/hx-bootstrap-implementer/<s3>/manifest.yaml
governance/reports/agent-runs/hx-bootstrap-implementer/<s3>/library-read-receipt.yaml
```

### E — Imported Stage 3 evidence (8 files, 3 directories)

```
evidence/hxs-cp/repository-foundation/<s3>/task-packet.md
evidence/hxs-cp/repository-foundation/<s3>/task-packet.sha256
evidence/hxs-cp/repository-foundation/<s3>/erratum-2.1.2.md
evidence/hxs-cp/repository-foundation/<s3>/erratum-2.1.2.sha256
evidence/hxs-cp/repository-foundation/<s3>/import-manifest.yaml
evidence/hxs-cp/repository-foundation/<s3>/session/stdout.log
evidence/hxs-cp/repository-foundation/<s3>/session/stderr.log
evidence/hxs-cp/repository-foundation/<s3>/session/exit-code.txt
```

### F — This attempt's canonical report bundle (3 files, 1 directory)

```
governance/reports/agent-runs/hx-bootstrap-implementer/<s4>/report.md
governance/reports/agent-runs/hx-bootstrap-implementer/<s4>/manifest.yaml
governance/reports/agent-runs/hx-bootstrap-implementer/<s4>/library-read-receipt.yaml
```

This is the **canonical** location for this attempt's bundle. Stage 4 materializes the report
plane, so unlike Stage 3 there is no provisional external bundle and **no bootstrap sequencing
exception applies**. `manifest.yaml` must be hashed per erratum 2.1.2 (canonical JSON,
`manifest_sha256` excluded), and must reference this attempt's external evidence per section 11.

Arithmetic: files 8 + 6 + 6 + 3 + 8 + 3 = **34**. Directories 8 + 6 + 1 + 1 + 3 + 1 = **20**.

## 6. Import rules — byte-level provenance and post-import canonical state

1. **Copy, never regenerate.** Every imported file is byte-identical to source, verified by full
   SHA-256 comparison against section 2. Any difference aborts `BLOCKED`.
2. **No content normalization.** No reformatting, no line-ending conversion, no YAML
   re-serialization, no digest recomputation written into any artifact.
3. **The imported Stage 3 `manifest.yaml` is preserved verbatim, including
   `canonical_report_plane: false`.** That field records execution-time state on 2026-08-18 and
   was true when written. It is **immutable historical evidence** and must not be edited,
   annotated, or contradicted in place.
4. **Post-import canonical state is established externally**, never by rewriting history. Both
   `index.yaml` and `import-manifest.yaml` must record, for the Stage 3 attempt:
   - `canonical_retained_copy: governance/reports/agent-runs/hx-bootstrap-implementer/<s3>/`
   - `embedded_manifest_state: historical`
   - `external_provisional_copy: retained`
   - `supersession: none`

   These do not conflict: one describes where the bundle lived during Stage 3, the other where
   it lives after Stage 4.
5. **`import-manifest.yaml`** records, for each of the 10 imported artifacts: absolute source
   path, repository destination path, full 64-character byte-level SHA-256, full canonical
   SHA-256 where the artifact carries a self-hash field, byte count, pre/post mode, and import
   timestamp.
6. **Receipt verification uses erratum 2.1.2.** Governing receipt digest is
   `30e2bf9aacddb94ee0df29f13513ec5c21d4a6c8f72ca351d44111f5606c288d`. The byte-level value
   `7eddc6ec8df8cfa0901623a5b178f9f640808d119fde1e29e1cf653df3094e7c` is recorded for
   completeness and is **not** authoritative.
7. **Packet and erratum import as a linked pair**, each with its integrity sidecar. Neither may
   be imported without the other; `import-manifest.yaml` must state the linkage.
8. **Stage 3 stderr is preserved verbatim**, both `unrecognized_model` lines intact. You may
   record that the same warning class appeared under DeepSeek and Kimi. **You must not assert a
   root cause** — that requires a separately authorized controlled test.
9. **`index.yaml` must list both attempts:**

   | Field | Stage 3 entry | Stage 4 entry |
   |---|---|---|
   | attempt id | `<s3>` | `<s4>` |
   | agent | `hx-bootstrap-implementer` | `hx-bootstrap-implementer` |
   | stage | 3 | 4 |
   | contract revision | 2.1.1 | 1.0.2 |
   | packet SHA-256 | `65e4fb0d36a5e83a036194b3cad8f13e588ec2230ddf383a6cdd499ec08d5f10` | this packet's digest, computed at runtime |
   | erratum SHA-256 | `689537ed50f3ebfc9b5e7f945647ed3b6eb13bb190733b67b68da55090e105ad` | none |
   | bundle location | `…/hx-bootstrap-implementer/<s3>/` | `…/hx-bootstrap-implementer/<s4>/` |
   | implementer status | pass | pass, blocked, or stopped as actually determined |
   | validation status | `Tessa independent validation pending` | `Tessa independent validation pending` |

   Neither entry may claim independent validation or final acceptance.

## 7. Specification update — six exact semantic anchors

`specs/repository-foundation/spec.md` is the **only** tracked file you may modify.

Each anchor below occurs exactly once. Before writing anything, assert a match count of
**exactly 1** for every anchor. **Any anchor matching zero or more than once aborts `BLOCKED`
with no file written.** Do not use line numbers.

| # | Anchor (exact string to locate) | Replacement intent |
|---|---|---|
| A1 | `status: In Progress — Stage 2 of 6; accepted for progression` | Stage 4 of 6, in execution under contract 1.0.2 |
| A2 | `\| Stage 3 \| Governed local-library population \| Requires separate owner approval \|` | Owner-accepted for progression at `40cb303e73a685e8213b23c491330aaa471290d7`; Tessa validation pending |
| A3 | `\| Stage 4 \| Reporting, evidence, receipts, and specification templates \| Requires separate owner approval \|` | In execution under this contract |
| A4 | `\| 2026-08-18 \| 1.9.0 \| Stage 2 implementer verification: PASS` | Append a new row 1.10.0 recording Stage 3 acceptance, erratum 2.1.2 acceptance, and Stage 4 execution |
| A5 | `└── hx-bootstrap-implementer/          [S4 dir; populated S6]` | `[S4 dir; Stage 3 attempt imported S4; Stage 4 attempt S4; bootstrap attempt S6]` |
| A6 | `├── hxs-cp/                                    [S4 governed-empty; bootstrap evidence S6]` | `[S4; Stage 3 evidence imported S4; bootstrap evidence S6]` |

`library/` is frozen. No other tracked file may be modified.

## 8. Owner decision — closed

Stage 4 imports the Stage 3 attempt into the governed planes and produces its own canonical
bundle; Stage 6 later adds the final bootstrap attempt alongside them.

## 9. Acceptance checks

1. Exactly **34** new files and **20** new directories exist; **no undeclared path** under
   `evidence/`, `governance/reports/`, or `specs/_template/`. Every file present must match one
   of the 34 declared paths; every declared path must exist.
2. No Stage 5/6 path exists — `tests/` absent.
3. All 10 imported artifacts byte-identical to source, verified against the full 64-character
   digests in section 2.
4. Stage 3 session-capture files are mode `0600`, directory `0700`; pre/post modes and digests
   recorded; all three digests unchanged by the mode change.
5. `import-manifest.yaml` maps all 10 artifacts with full digests, both forms where applicable;
   every mapping resolves in both directions.
6. Imported receipt canonical digest reproduces as
   `30e2bf9aacddb94ee0df29f13513ec5c21d4a6c8f72ca351d44111f5606c288d`.
7. Imported manifest canonical digest reproduces as
   `9a4a7b0bdb43b69c325ad7f7806a68720aad56b1e88a518d746418cf1e62bbc3`.
8. Imported Stage 3 `manifest.yaml` is byte-identical to source and still contains
   `canonical_report_plane: false` unaltered.
9. `index.yaml` and `import-manifest.yaml` both carry the four post-import state fields of
   section 6.4; neither contradicts nor rewrites embedded historical state.
10. **`index.yaml` contains exactly two attempt entries** — `<s3>` and `<s4>` — each with the
    fields of section 6.9, each showing implementer status and Tessa validation pending.
11. All six agent directories exist with `README.md`; the report/evidence boundary is stated in
    `governance/reports/agent-runs/README.md` and `evidence/README.md`.
12. All six templates require a Library Read Receipt and governed report/evidence paths (R11).
13. External Stage 3 provisional copies still exist and still hash-verify; nothing deleted.
14. `specs/repository-foundation/spec.md` is the only tracked file modified —
    `git diff --name-only` returns exactly that path — and all six anchors were replaced.
15. `library/` unmodified — `git diff --name-only library/` empty; 57 files still tracked.
16. No secrets, credentials, or binaries in any created path.
17. Git boundary: `HEAD` remains `40cb303e73a685e8213b23c491330aaa471290d7`; 0 staged;
    0 new commits; working-tree changes confined to the 34 new paths plus the single authorized
    modification.
18. No claim of independent validation or final acceptance in any created content.
19. **Stage 4 report completeness:** `<s4>/report.md` documents preflight evidence, created-file
    inventory, import reconciliation, mode normalization, anchor results, all acceptance-check
    results, exact Git status, external-copy reconciliation, exceptions, and the terminal state.
20. **Stage 4 receipt validity:** `<s4>/library-read-receipt.yaml` validates against
    `library/_schemas/library-read-receipt.schema.yaml`, is distinct from the Stage 3 receipt,
    and names this attempt id.
21. **Stage 4 receipt hash reproduces** under erratum 2.1.2 canonical-JSON procedure.
22. **Stage 4 manifest hash reproduces** under the same procedure with `manifest_sha256`
    excluded.
23. **Stage 4 manifest references this attempt's external evidence** per section 11 — packet
    path and digest, sidecar path and digest, session-capture paths — and marks them
    `pending Stage 6 bootstrap import`.
24. No recursive self-import occurred: this attempt's packet, sidecar, and session captures are
    **not** present anywhere under `evidence/` or `governance/reports/`.

## 10. Rollback — proposed recovery procedure only

The following is a **proposed recovery procedure**. It is **never automatic**, is not part of
execution, and **requires separate owner authorization** granted only after exact-path
verification of what would be removed:

```
rm -rf evidence/ governance/reports/ specs/_template/
git checkout -- specs/repository-foundation/spec.md
```

**You must not perform rollback.** Not on failure, not on abort, not on your own initiative. A
failed or blocked Stage 4 **halts in place and reports**; the owner decides what happens to the
partial state. If you believe recovery is warranted, enumerate the exact paths that would be
removed and report that enumeration — do not act on it.

## 11. This attempt's own evidence — external, referenced, not imported

This attempt's packet, sidecar, and session captures remain **external** for the duration of
Stage 4. **Do not import them.** Importing the execution evidence of the run that is creating
the evidence plane is recursive and is prohibited.

`<s4>/manifest.yaml` must reference them as external evidence pending the Stage 6 bootstrap
import:

```
/home/hxsa/.local/state/hx-ai-platform/task-packets/<s4>-r2/task-packet.md
/home/hxsa/.local/state/hx-ai-platform/task-packets/<s4>-r2/task-packet.sha256
/home/hxsa/.local/state/hx-ai-platform/session-capture/<s4>/stdout.log
/home/hxsa/.local/state/hx-ai-platform/session-capture/<s4>/stderr.log
/home/hxsa/.local/state/hx-ai-platform/session-capture/<s4>/exit-code.txt
```

Record for each: absolute path, and SHA-256 where computable at report time. **The packet and
its sidecar are stable and must be hashed.** Session captures are still being written while
this attempt runs; record their paths and mark digests `deferred to Stage 6 import` rather than
recording a digest that will not reproduce. State the reason explicitly.

Mark all five `retention: external; pending Stage 6 bootstrap import`.

## 12. Reconciliation of external Stage 3 copies

Stage 4 **retains** all external Stage 3 provisional copies. They are released only by a
separate owner acceptance of this import, recorded after Stage 4 review. Until then both copies
exist by design — the imported manifest's `retention` field requires exactly this, and
section 6.4 records the dual state without contradiction.

---

# MANDATORY LIBRARY READ GATE (HX-SD-003) — FULL GATE, NO EXCEPTION

`library/` exists at task entry with 57 tracked files. **The bootstrap sequencing exception
that applied to Stage 3 does not apply here.** This is a normal, full gate and must be
completed **before** any Stage 4 write.

1. **Read governance and agent instructions**, at minimum: `AGENTS.md`, `CLAUDE.md`,
   `.claude/AGENTS.md`, `knowledge/instructions.md`,
   `governance/policy/agent-execution-and-reporting.md`,
   `governance/policy/agent-operating-model.md`,
   `governance/policy/repository-identity.md`,
   `governance/directives/hx-sd-001` through `hx-sd-006`,
   `specs/repository-foundation/spec.md`.
2. **Select and read the governed library content relevant to this task** — reporting,
   evidence, and specification-template work. Read `library/README.md`,
   `library/catalog/index.yaml`, and for each library you select, its `library.yaml`,
   `source-lock.yaml`, and required references. Record your selection rationale, including why
   any library was judged not applicable.
3. **Verify provenance and hashes** where a library contract requires it.
4. **Produce a genuine Stage 4 Library Read Receipt** for attempt `<s4>`, validated against
   `library/_schemas/library-read-receipt.schema.yaml` and hashed per erratum 2.1.2.
   It must be **distinct** from the Stage 3 receipt; reusing or copying that receipt is a
   governance failure.
5. **Include the receipt in this attempt's canonical report bundle** at
   `governance/reports/agent-runs/hx-bootstrap-implementer/<s4>/library-read-receipt.yaml`.

If the receipt cannot be completed, stop with `BLOCKED`.

---

# COMPLETION RESPONSE — REQUIRED

At completion, STOP and return exactly the following:

1. Preflight evidence, including all ten digest verifications.
2. Exact created-file inventory: 34 files, 20 directories, enumerated.
3. Import reconciliation for all 10 artifacts: source, destination, both digest forms, byte
   count, pre/post mode.
4. Mode-normalization record with pre- and post-change digests.
5. Post-import canonical-state fields as written to `index.yaml` and `import-manifest.yaml`.
6. Specification anchor results: match count per anchor A1–A6 and replacement confirmation.
7. All 24 acceptance-check results.
8. Stage 4 Library Read Receipt: path, canonical digest, libraries selected, selection
   rationale.
9. Stage 4 report bundle: paths and canonical digests for report, manifest, receipt.
10. Both `index.yaml` entries as written.
11. This attempt's external evidence references, with digests or the stated deferral reason.
12. Exact Git status: HEAD, staged count, tracked modifications, untracked summary.
13. External Stage 3 provisional copies: existence and hash re-verification.
14. Exceptions, blocked items, and unresolved findings.
15. Explicit confirmation that no commit, push, merge, host contact, installation, deployment,
    rollback, recursive self-import, or Stage 5/6 work occurred.

Report the SHA-256 of this task packet alongside them.

# TERMINAL STATES

Return exactly one of `COMPLETE`, `BLOCKED`, or `STOPPED`.

- `COMPLETE` — every acceptance check passed. This is an implementer-level structural result
  only. It is **not** independent validation and **not** final acceptance (ADR-0003).
- `BLOCKED` — a required authority, path, artifact, digest, anchor, receipt, or check could not
  be satisfied. Report what is missing. Do not improvise around it. Do not roll back.
- `STOPPED` — an owner stop, safety boundary, secret-exposure risk, or unauthorized mutation
  condition ended the attempt.

A partial result reported as success is a governance failure. Provider failure must produce
`BLOCKED` or `STOPPED`, never a false `COMPLETE`.
