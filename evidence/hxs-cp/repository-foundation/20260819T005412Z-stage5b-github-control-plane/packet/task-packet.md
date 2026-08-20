# HX TASK PACKET — STAGE 5B GITHUB CONTROL-PLANE ACTIVATION

| Control | Value |
|---|---|
| Canonical attempt ID | `20260819T005412Z-stage5b-github-control-plane` |
| Contract revision | **1.3.0** |
| Operational baseline | `6bba6f2aab48aa6bd397a6d9f5ef9ef7c2bf3ad8` |
| Branch | `bootstrap/repository-foundation` |
| Host / repository | `hxs-cp` · `/opt/HX-Ai-Platform` |
| Execution identity | `hx-bootstrap-implementer` (temporary, ADR-0004) |
| Provider | DeepSeek via `hx-claude-deepseek` |
| Packet status | **READY FOR OWNER AUTHORIZATION — NOT AUTHORIZED FOR EXECUTION** |

## Pinned approved contract artifacts

| Artifact | SHA-256 |
|---|---|
| `contract.md` | `f33f7ecdd9c298776a471a0605bd126a660b4c4f47b7410a92b7fed02920c92d` |
| `path-manifest.yaml` | `2bbf980980e2b1662e37486abf294ff264ff6d206556813061d3950c8ef1c5c4` |
| `execution-state.schema.yaml` | `28546dd7cb83e484dee1e43270977274ed91759546b02e7f1e0881c659ddf799` |
| `validate-contract.py` | `841180e03f7f5087abfb8f8153e5d9e5550367fa969ae669875ed98bf238de6e` |

Governing standard: HX-SD-CI-001 v2.4, ADOPTED, `512238163a1a3b2fa2d403dc187c303d294b993615424fe30f7e7a0c8811d67e`.

`path-manifest.yaml` and `execution-state.schema.yaml` ship here at identical digests and are the canonical path and state authorities.

## Superseded predecessor

Packet `5de3d6f541db8c49d978f8829b0ca3e82a6cd48dd4f47768a4fd052ad442d305` (contract 1.2.0) is superseded — authentication changed from SSH deploy key to a fine-grained repository-scoped PAT — and is retained unmodified. Its invocation `-i01` returned `BLOCKED` with zero mutation. **Do not read, execute, or reference it as instruction. Do not clear GATE-M1 under it.**

## AUTHORIZATION ARCHITECTURE

Instructions only. No approval, no self-digest. Execution requires **both** this packet with `task-packet.sha256` and a **countersigned** `owner-authorization.yaml` with its sidecar. Absent, failing, uncountersigned, disagreeing on revision / canonical ID / baseline / packet digest, **or internally inconsistent about whether approval was granted** → **stop `BLOCKED` before any mutation, local or remote.** A countersignature is complete only when status is `AUTHORIZED`, `countersigned_by` and `countersigned_utc` are non-null, `authorized_packet_sha256` equals this packet's digest, `authorized_baseline` equals the operational baseline, **and** `owner_approval_statement` is affirmative rather than the PENDING template. A partial countersignature stops `BLOCKED` — this is why invocation `-i01` correctly refused to execute under contract 1.2.0. Approval is never inferred. **Every invocation — initial and every resume — revalidates both artifacts.**

---

# AUTHENTICATION — FINE-GRAINED REPOSITORY-SCOPED PAT

## Three prohibitions reversed — for this revision only

Contract 1.2.0 prohibited `gh auth setup-git`, rewriting `origin`, and HTTPS token transport. Owner direction of 2026-08-19 **authorizes all three under this packet only**. They remain prohibited outside a packet built from contract 1.3.0. This reversal is recorded, not silent.

## Token entry

`gh auth login --with-token` with **hidden terminal input** — `read -rs` or equivalent, token piped on stdin.

**The token must never appear** in command arguments, URLs, logs, evidence, chat, shell history, Git configuration, remote URLs, or environment dumps. **Do not request, display, echo, log, or retain it.** If a token appears in any artifact or transcript, stop `STOPPED` immediately and report exposure.

## Git transport — HTTPS via the gh credential helper

| ID | Local mutation | Rollback |
|---|---|---|
| LM1 | `origin` → `https://github.com/Hana-X-AI/HX-Ai-Platform.git` | `git remote set-url origin git@github-hx-ai-platform:Hana-X-AI/HX-Ai-Platform.git` |
| LM2 | `gh auth setup-git` — installs the credential helper | remove the helper entry |

**Record the former SSH URL before LM1** for deterministic rollback. `gh auth setup-git` installs a credential helper; **it does not embed the token in Git configuration** — which is why the helper is authorized while embedding remains prohibited. **Leave `~/.ssh/config` and the deploy key untouched.**

## Verification — without displaying credentials

Authenticated GitHub login · Hana-X-AI ownership of HX-Ai-Platform · repository-admin role · token expiration · effective permissions. **Scope:** repository-scoped to **HX-Ai-Platform only**; no organization-wide scope.

**Stop `BLOCKED` if:** the token is pending organization approval · any required permission is absent · the login is not an approved owner identity · the repository is not owned by Hana-X-AI · the role is not repository admin · the token is already expired.

**Token lifecycle:** retained only through Stage 6, Tessa validation, and merge. On completion `gh auth logout` **and** revoke the token at GitHub. **Revocation is an owner action** — request it, do not assume it.

## GATE-M1 redefined · GATE-M2 unchanged

**GATE-M1** is no longer a browser flow: the owner supplies the PAT via hidden terminal input. It remains a mandatory owner gate — stop `AWAITING_OWNER_ACTION` and never manufacture, simulate, bypass, or answer it.

**GATE-M2 unchanged: CodeRabbit App installation remains a separate browser owner gate.**

**Do not close the primary draft PR. Do not delete bootstrap/repository-foundation.**

# EXECUTION MODES

## INITIAL — all must hold

No execution state exists · `HEAD` equals the authorized baseline · working tree clean · no Stage 5B repository output exists · no Stage 5B remote mutation has occurred · `origin` is still the former SSH URL.

## RESUME — all must hold

A valid execution state exists · the same packet, contract, envelope, baseline, and canonical attempt ID still govern · `HEAD` remains the authorized baseline · working-tree changes equal **only** the outputs permitted by completed or active phases · completed local and remote state is **independently reverified** · execution begins at the **first incomplete phase**.

**A resumed invocation must never restart automatically from 5B.0.**

## Phase-aware preflight

**INITIAL** applies the clean-tree and no-target-path requirements.

**RESUME** instead verifies: `HEAD` remains the baseline; every existing Stage 5B path is authorized by a completed or active phase; no undeclared path exists; completed phases remain valid; incomplete-phase outputs do not exist unless explicitly recoverable; previously completed remote mutations still match expected state; the next phase is exactly the first incomplete phase.

**The "no declared target path exists" gate must never run unconditionally during RESUME.**

---

# EXECUTION-STATE CONTROL

`/home/hxsa/.local/state/hx-ai-platform/executions/20260819T005412Z-stage5b-github-control-plane/execution-state.yaml`
Sidecar `execution-state.sha256`. Directory 0700, file 0600, **atomic updates**, sidecar refreshed after **every** transition. Governed by `execution-state.schema.yaml` at its pinned digest.

Records: canonical attempt ID · packet digest · contract revision · baseline · attempt status · current phase · per-phase status · per-mutation status · owner-gate dispositions · child-invocation registry · last verified local `HEAD` · last verified remote state · timestamps · stop or failure reason.

**It is a routing and recovery control, not independent truth.** Every resume reconciles it against observed Git, GitHub, App, PR, and ruleset evidence.

- State and observed reality disagree → **stop `BLOCKED`**.
- State file missing but an authorized remote mutation already exists → **stop `BLOCKED` for explicit recovery review.** Never silently adopt or repeat it.

# STATUS MODEL

`READY` · `RUNNING` · `AWAITING_OWNER_ACTION` · `BLOCKED` · `FAILED` · `COMPLETE`

**`AWAITING_OWNER_ACTION` is not a failed attempt.** On every gate stop record: gate ID · required owner action · last completed phase · last verified mutation · **the exact resume command** · the evidence required to clear the gate.

---

# NINE PHASES

| Phase | Purpose | Mutations | Gate |
|---|---|---|---|
| 5B.0 | Reconnaissance — read-only | — | — |
| 5B.1 | `gh` provisioning | — | GATE-C1 possible |
| 5B.2 | Authentication | — | **GATE-M1** |
| 5B.3 | Publish branch | RM1 | GATE-C2 possible |
| 5B.4 | Install and verify CodeRabbit | RM2 | **GATE-M2** |
| 5B.5 | Primary draft PR and acceptance | RM3 | — |
| 5B.6 | Negative test — prove fail-closed | RM4, RM5 | — |
| 5B.7 | Ruleset reconciliation and enforcement proof | RM6 | GATE-C3 possible |
| 5B.8 | Negative-test cleanup, then finalize | RM7, RM8 | — |

## Corrected negative-test / ruleset / cleanup order

Create the negative-test branch (RM4) and PR (RM5) → prove the aggregate gate fails closed → **keep the failing PR open** → reconcile ruleset `20167729` (RM6) → verify the failing PR is blocked from merge **specifically because required `hx-aggregate-gate` is failing** → capture ruleset and mergeability evidence → **only then** close the PR (RM7) → **only then** delete the branch (RM8).

**Cleaning up negative-test assets before GitHub enforcement is proven is prohibited.** The primary draft PR remains open for Stage 6 and Tessa.

# RM1–RM8 — DETECT · COMPARE · ACT · VERIFY

Every mutation performs all four steps and records before-state, action, after-state, actor, timestamp, and verification evidence to `mutations/rm-ledger.yaml` and the execution state. Per-mutation `already_complete_if`, `stop_blocked_if`, and `never` constraints are authoritative in `path-manifest.yaml` `remote_mutations`. Summary:

| RM | Already complete if | Stops BLOCKED if | Never |
|---|---|---|---|
| RM1 | remote branch present at the exact expected SHA — record without repushing | present at any other SHA | delete `bootstrap/repository-foundation` |
| RM2 | exact repository-scoped access already exists | broader or conflicting access exists | accept broader access silently |
| RM3 | an exact matching draft PR exists — reuse | a non-matching or non-draft PR exists for the same head | create a duplicate |
| RM4 | scratch branch present at the expected test commit | mismatched branch or commit | — |
| RM5 | the matching draft PR exists — reuse | — | create a duplicate |
| RM6 | ruleset state already equals target — record without rewriting | absent, elsewhere, other branch, conflicting, or unexpectedly different | create a replacement ruleset |
| RM7 | already closed with matching identity | enforcement not yet proven | close the primary PR |
| RM8 | already absent after verified RM7 | RM7 not verified | delete `bootstrap/repository-foundation` |

# OWNER GATES — 2 MANDATORY · 3 CONDITIONAL · 5 TOTAL

| Gate | Phase | Action | Trigger |
|---|---|---|---|
| GATE-M1 | 5B.2 | browser/device authentication and scope approval | **always** |
| GATE-M2 | 5B.4 | CodeRabbit App installation and repository authorization | **always** |
| GATE-C1 | 5B.1 | `sudo` interaction | only if provisioning requires it |
| GATE-C2 | 5B.3 | deploy-key remediation | only if the existing key is read-only |
| GATE-C3 | 5B.7 | administrative UI action | only if authenticated API authority is insufficient |

**Two is the count of mandatory gates, not the total. Five is the total.**

**Pause rule.** Pause at every applicable gate. **Headless execution must not manufacture, bypass, simulate, or answer an owner interaction.** A conditional gate that does not trigger is recorded `NOT_APPLICABLE` **with evidence**, never as satisfied.

## Gate verification on resume

After **GATE-M1**, resume only after verifying: `gh auth status` succeeds; the authenticated GitHub login is the approved owner identity; Hana-X-AI owns HX-Ai-Platform; the role is repository admin; token expiration and effective permissions are recorded; no credential is displayed or retained; `origin` is the approved HTTPS URL and contains no credential.

After **GATE-M2**, resume only after verifying: the App installation exists; it is authorized for `Hana-X-AI/HX-Ai-Platform`; access scope matches the approved repository boundary; the App source identity is captured; no broader access is silently accepted.

# INVOCATION IDENTITY AND CAPTURES

One canonical attempt ID. Child invocations `20260819T005412Z-stage5b-github-control-plane-i01`, `-i02`, … **Child IDs never replace the canonical ID.**

Each child writes to
`/home/hxsa/.local/state/hx-ai-platform/session-capture/20260819T005412Z-stage5b-github-control-plane/<child-invocation-id>/`
containing `stdout.log`, `stderr.log`, and `invocation-metadata.yaml` with start/end timestamps, status, and next action. **Never truncate or overwrite an earlier invocation.** Register every child in the execution state. The final report enumerates every invocation and gate transition.

# EVIDENCE ACCOUNTING

Fixed sets — report-bundle files, evidence files, tracked modifications — are counted statically; `path-manifest.yaml` `derived_counts` is the sole authority. Recompute and confirm; do not restate from memory.

**Child-invocation captures are dynamic and external**, bounded by the permitted pattern and counted from the execution-state registry at completion. Do not force them into a static total.

# COMMANDS

Initial invocation:

```
cd /opt/HX-Ai-Platform
hx-claude-deepseek -p "Read and execute @/home/hxsa/.local/state/hx-ai-platform/task-packets/20260819T005412Z-stage5b-github-control-plane/task-packet.md --mode initial" --permission-mode auto
```

Resume after **GATE-M1**:

```
cd /opt/HX-Ai-Platform
hx-claude-deepseek -p "Read and execute @/home/hxsa/.local/state/hx-ai-platform/task-packets/20260819T005412Z-stage5b-github-control-plane/task-packet.md --mode resume --cleared-gate GATE-M1" --permission-mode auto
```

Resume after **GATE-M2**:

```
cd /opt/HX-Ai-Platform
hx-claude-deepseek -p "Read and execute @/home/hxsa/.local/state/hx-ai-platform/task-packets/20260819T005412Z-stage5b-github-control-plane/task-packet.md --mode resume --cleared-gate GATE-M2" --permission-mode auto
```

Resume after a conditional gate — substitute `GATE-C1`, `GATE-C2`, or `GATE-C3`:

```
cd /opt/HX-Ai-Platform
hx-claude-deepseek -p "Read and execute @/home/hxsa/.local/state/hx-ai-platform/task-packets/20260819T005412Z-stage5b-github-control-plane/task-packet.md --mode resume --cleared-gate GATE-C1" --permission-mode auto
```

Read-only status inspection — **performs no mutation**:

```
cd /opt/HX-Ai-Platform
hx-claude-deepseek -p "Read @/home/hxsa/.local/state/hx-ai-platform/task-packets/20260819T005412Z-stage5b-github-control-plane/task-packet.md --mode status. Report execution state, phase and mutation status, gate dispositions, and the next resume command. Perform no mutation." --permission-mode auto
```

Safe operator abort — records state, performs **no rollback**:

```
cd /opt/HX-Ai-Platform
hx-claude-deepseek -p "Read @/home/hxsa/.local/state/hx-ai-platform/task-packets/20260819T005412Z-stage5b-github-control-plane/task-packet.md --mode abort. Set attempt_status STOPPED with reason, flush execution state and sidecar, perform no rollback and no mutation." --permission-mode auto
```

**The gate-clearing flag is an assertion to be verified, never trusted.** A `--cleared-gate` claim that verification does not confirm → **stop `BLOCKED`**.

# MANDATORY LIBRARY READ GATE (HX-SD-003)

`library/` exists; **no bootstrap sequencing exception applies.** Complete the full gate on the **first** invocation; on resume, re-verify the receipt still exists, validates, and matches the canonical attempt ID rather than producing a second receipt. Read governance and agent instructions, HX-SD-CI-001 v2.4 at its pinned digest, `library/README.md`, `library/catalog/index.yaml`, and each selected library's `library.yaml`, `source-lock.yaml`, and references — recording selection rationale including non-applicability. The receipt validates against `library/_schemas/library-read-receipt.schema.yaml`, `mode: full-gate`, `sequencing_exception` omitted or `none`, hashed per erratum 2.1.2, distinct from every prior receipt. If it cannot be completed, stop `BLOCKED`.

# REPORT-OUT AND RETAINED EVIDENCE (HX-SD-004)

Create exactly the paths declared in `path-manifest.yaml`. This attempt's packet, sidecars, manifest, schema, validator, envelope, execution state, and session captures remain **external**; recursive self-import is prohibited. Reference them by absolute path in `manifest.yaml`, marked `retention: external; pending Stage 6 bootstrap import`.

# ROLLBACK BOUNDARIES

**You must not perform rollback** — not on failure, not on abort, not on your own initiative. Rollback is owner-authorized and **separate from RM7/RM8**, which are authorized lifecycle cleanup. A failed or blocked attempt halts in place and reports; enumerate what would be removed without acting.

# PROHIBITIONS

Direct push to `main`; force-push; PR merge; release or deployment; **Stage 6**; **Tessa validation**; **Ghost Protocol**; infrastructure or model-server contact; embedding the PAT in Git configuration or any remote URL; displaying, logging, or retaining the PAT anywhere; organization-wide or non-repository-scoped token access; proceeding while the token is pending organization approval; deleting or modifying the existing SSH deploy key or `~/.ssh/config`; clearing GATE-M1 under the superseded 1.2.0 packet; replacement ruleset without a new owner decision; making CodeRabbit a required check; closing the primary draft PR; deleting `bootstrap/repository-foundation`; any remote operation outside RM1–RM8; manufacturing, bypassing, simulating, or answering an owner interaction; retaining any token or credential; implementer-initiated rollback; **automatic restart from 5B.0 on resume**; **cleaning up negative-test assets before enforcement is proven**.

*"Ghost Protocol" is carried forward verbatim as a named prohibition. No definition was supplied and none is inferred.*

# COMPLETION RESPONSE

Return: execution mode and child invocation ID; preflight evidence for the mode used; per-phase results 5B.0–5B.8; per-mutation records RM1–RM8 with before/after/actor/timestamp/verification; owner-gate disposition for all five; authentication-plane evidence with no credential content; account type, visibility, fork-path findings; ruleset before/after and the reconciliation decision; CodeRabbit check identity as observed; first-party check results; negative-test results, enforcement-proof evidence, and cleanup evidence; created path inventory with `derived_counts` quoted and recomputed; the invocation registry; the receipt path and canonical digest; report bundle paths and digests; the index entry; exact git status; external-copy verification; deviations; unresolved findings; and explicit confirmation that no merge, deployment, Stage 6, Tessa, Ghost Protocol, or infrastructure contact occurred.

# TERMINAL STATES

Exactly one of `COMPLETE`, `BLOCKED`, `STOPPED`, or `AWAITING_OWNER_ACTION`. `AWAITING_OWNER_ACTION` is a **normal, expected** outcome at a gate — not a failure — and must carry the resume command. `COMPLETE` is an implementer-level structural result only — **not** independent validation and **not** owner acceptance (ADR-0003). Provider failure must produce `BLOCKED` or `STOPPED`, never a false `COMPLETE`. A partial result reported as success is a governance failure.
