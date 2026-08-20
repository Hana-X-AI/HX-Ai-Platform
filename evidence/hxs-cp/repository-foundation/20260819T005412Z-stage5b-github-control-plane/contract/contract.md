# STAGE 5B EXECUTION CONTRACT — GITHUB CONTROL-PLANE ACTIVATION

| Control | Value |
|---|---|
| Contract revision | **1.3.0** — narrowly scoped authentication revision of 1.2.0 |
| Canonical attempt ID | `20260819T005412Z-stage5b-github-control-plane` |
| Operational baseline | `6bba6f2aab48aa6bd397a6d9f5ef9ef7c2bf3ad8` |
| Branch | `bootstrap/repository-foundation` |
| Governing standard | HX-SD-CI-001 v2.4, ADOPTED, `512238163a1a3b2fa2d403dc187c303d294b993615424fe30f7e7a0c8811d67e` |
| Status | **DRAFT — NOT AUTHORIZED FOR EXECUTION** |

Supersedes 1.2.0 and its packet `5de3d6f541db8c49d978f8829b0ca3e82a6cd48dd4f47768a4fd052ad442d305`, both **retained unmodified**. Invocation `…-i01` returned `BLOCKED` with zero mutation and its captures are preserved.

**Everything not named below is inherited unchanged from 1.2.0** — nine phases, RM1–RM8 with detect·compare·act·verify idempotency, the resumable INITIAL/RESUME model, execution-state control, the 2/3/5 owner-gate taxonomy, the corrected negative-test/ruleset/cleanup order, and every other prohibition.

## Why 1.3.0 exists

The deploy **public** key is registered and accepted by GitHub — `Server accepts key` is observed. The **private** key on `hxs-cp` is passphrase-protected and cannot be unlocked non-interactively, so SSH authentication fails at the signature step. Finding **F3 (revised)**. Rather than weaken key handling, the owner has directed a fine-grained, repository-scoped PAT for Stage 5B Git and API operations.

## 1. Reversed prohibitions — deliberate, scoped, recorded

Contract 1.2.0 **prohibited** all three of the following. Owner direction of 2026-08-19 reverses them **for this revision only**:

| Prohibition in 1.2.0 | Status in 1.3.0 |
|---|---|
| `gh auth setup-git` | **AUTHORIZED** — installs the gh credential helper only |
| rewriting `origin` | **AUTHORIZED** — SSH → HTTPS, former URL recorded |
| HTTPS token transport | **AUTHORIZED** — via credential helper, never an embedded token |

They remain prohibited outside a packet built from contract 1.3.0. This reversal is recorded, not silent.

## 2. Authentication — fine-grained repository-scoped PAT

**Token entry.** `gh auth login --with-token` with **hidden terminal input** — `read -rs` or equivalent, token piped on stdin.

**The token must never appear** in command arguments, URLs, logs, evidence, chat, shell history, Git configuration, remote URLs, or environment dumps. The implementer must not request, display, echo, log, or retain it.

**Git transport** becomes HTTPS through the gh credential helper. `gh auth setup-git` installs that helper; **it does not embed the token in Git configuration**, which is why item 3 and item 10 of the owner direction are compatible rather than contradictory.

**Local mutations — two, both reversible**

| ID | Action | Rollback |
|---|---|---|
| LM1 | `origin` → `https://github.com/Hana-X-AI/HX-Ai-Platform.git` | `git remote set-url origin git@github-hx-ai-platform:Hana-X-AI/HX-Ai-Platform.git` |
| LM2 | `gh auth setup-git` credential helper | remove the helper entry |

The former SSH URL is recorded for deterministic rollback. **The existing SSH alias and deploy key are left untouched** — not deleted, not modified.

**Verification required, without displaying credentials:** authenticated GitHub login · Hana-X-AI ownership of HX-Ai-Platform · repository-admin role · token expiration · effective permissions.

**Scope:** repository-scoped access to **HX-Ai-Platform only**. No organization-wide scope.

**Stop `BLOCKED` if:** the token is pending organization approval · any required permission is absent · the login is not an approved owner identity · the repository is not owned by Hana-X-AI · the role is not repository admin · the token is already expired.

**Token lifecycle:** retained only through Stage 6, Tessa validation, and merge. On completion, `gh auth logout` **and** revocation of the token at GitHub. Revocation is an owner action.

## 3. GATE-M1 redefined; GATE-M2 unchanged

**GATE-M1** is no longer a browser/device flow. The owner supplies the PAT via hidden terminal input. It remains a **mandatory owner gate** — the implementer stops `AWAITING_OWNER_ACTION` and never manufactures, simulates, or answers it.

**GATE-M2** is unchanged: CodeRabbit App installation remains a **separate browser owner gate**.

The taxonomy is unchanged: **2 mandatory · 3 conditional · 5 total**.

## 4. Evidence changes

`deploy-key-dryrun.txt` is removed — there is no deploy-key dry-run under this method. Three artifacts are added: `token-scope-verification.json`, `origin-rewrite-record.json`, and `git-credential-config-redacted.txt`. All counts derive solely from `path-manifest.yaml` `derived_counts`; this contract restates none of them.

## 5. Authorization boundary

**DRAFT — NOT AUTHORIZED FOR EXECUTION · PENDING OWNER REVIEW · PENDING OWNER COUNTERSIGNATURE.**

Do not request, display, or accept the token during drafting or review. Prohibitions inherited from 1.2.0 remain in force except the three reversed above, plus the new PAT-specific prohibitions in the manifest — including **clearing GATE-M1 under the superseded 1.2.0 packet**.

*"Ghost Protocol" is carried forward verbatim as a named prohibition. No definition was supplied and none is inferred.*
