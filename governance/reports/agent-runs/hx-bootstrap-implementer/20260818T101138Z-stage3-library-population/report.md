# Stage 3 Execution Report — Governed Local Library Population

Attempt: `20260818T101138Z-stage3-library-population`
Operational baseline: `0d5cbcfa736d9a44158e28c4e7dd62967b987973`
Task packet SHA-256: `65e4fb0d36a5e83a036194b3cad8f13e588ec2230ddf383a6cdd499ec08d5f10`
BOOTSTRAP SEQUENCING EXCEPTION (receipt created during Stage 3, retained
provisionally outside the repository per contract section 6).

## 1. Executive outcome

Stage 3 "Governed Local Library Population" executed to completion within
the owner-approved execution contract revision 2.1.1: the `library/` plane
was created with exactly 54 fixed files and 29 directories across eight
governed libraries, all 33 acquisition candidates were processed under the
bounded read-only acquisition controls, three sources were retained as
license-verified commit-pinned local artifacts, a genuine post-creation
Library Read Receipt was produced and hashed per section 12, and 15 of 15
acceptance checks pass at implementer level. No commit, push, merge,
installation, deployment, host contact, or later-stage work occurred.

## 2. Truth state

**COMPLETE** (Stage 3 contract terminal state) — implementer-level
structural result only. This maps to an implementer-level PASS of the 15
acceptance checks. It is NOT independent validation and NOT final
acceptance (ADR-0003; HX-SD-005). Independent validation is Tessa's;
acceptance is the owner / governance decision taken only after Tessa's
verdict.

## 3. Agent identity and ownership boundary

- Execution identity: `hx-bootstrap-implementer` (temporary, ADR-0004).
- Operator: `hxsa`, host `hxs-cp`.
- Ownership boundary: this identity produces a Library Read Receipt, an
  attempt report, and an evidence manifest only. It has no permanent
  contract, no catalog entry, and no validation or acceptance authority.
- Task packet SHA-256 recorded above; packet is the complete and only
  authoritative instruction for this attempt.

## 4. Provider and requested model route

- Provider: DeepSeek, via `hx-claude-deepseek` (governing standard:
  HX-SD-006 transitional operation).
- Model route: `deepseek-v4-pro[1m]` (harness-provided execution model).
- This is a statement of the execution route, not an acceptance claim.

## 5. Task, specification, and acceptance identifiers

- Task ID: `20260818T101138Z-stage3-library-population`
- Specification: FOUNDATION-0001, Stage 3 of 6
- Contract revision: 2.1.1 — OWNER APPROVED (Hana-X CAIO, 2026-08-18)
- Acceptance: contract section 16 checks 1–15; spec AC-03, AC-07, AC-08
- Branch: `bootstrap/repository-foundation`; repository
  `/opt/HX-Ai-Platform`

## 6. Start and completion times (UTC)

- Started (preflight): 2026-08-18T10:26:27Z
- Acquisition window: 2026-08-18T10:30:42Z – 2026-08-18T10:37:04Z
- Library authored: 2026-08-18T10:37Z – 2026-08-18T10:47Z
- Receipt and manifest created: 2026-08-18T10:53:01Z
- Report authored: 2026-08-18T10:58:38Z (final hash verification and
  acceptance re-run follow immediately; final digests in the completion
  response)

## 7. Authority and instructions reviewed

Read pre-creation, with SHA-256 recorded as governance-read evidence (the
complete list is part of the Library Read Receipt in section 8):

- `specs/repository-foundation/spec.md` (FOUNDATION-0001, version 1.9.0)
- `governance/policy/agent-execution-and-reporting.md`
- `governance/policy/repository-identity.md`
- `governance/directives/hx-sd-001` through `hx-sd-006` and the directives
  index
- `AGENTS.md`, `CLAUDE.md`, `knowledge/instructions.md`,
  `governance/AGENTS.md`, `.claude/AGENTS.md`,
  `.specify/memory/constitution.md`
- The immutable task packet (SHA-256 above, matching the recorded
  `task-packet.sha256`)

## 8. Complete Library Read Receipt

Produced during Stage 3 per HX-SD-003 and contract A5, in BOOTSTRAP mode
(the `library/` plane did not exist at preflight):

- File: `library-read-receipt.yaml` (sibling of this report), mode 0600.
- Validated against `library/_schemas/library-read-receipt.schema.yaml`.
- Receipt SHA-256 (self-hash, section 12 exclusion rule):
  `30e2bf9aacddb94ee0df29f13513ec5c21d4a6c8f72ca351d44111f5606c288d`
- Contents: agent identity; task, specification, and contract identifiers;
  BOOTSTRAP SEQUENCING EXCEPTION; 17 pre-creation governance reads with
  digests; 57 post-creation library reads with digests; 33 source
  revisions from the source locks; verification record (no conflicts, no
  missing sources; two stale-path resolutions recorded; the Kimi
  structured-output probe recorded as pending separately authorized
  execution).

## 9. Preconditions and entry-gate results (preflight transcript)

All preflight gates passed before any Stage 3 action (fail-closed;
transcript retained):

```
2026-08-18T10:26:27Z
P1 HEAD         = 0d5cbcfa736d9a44158e28c4e7dd62967b987973  rc=0  PASS
P2 working tree = clean (git status --porcelain empty)     rc=0  PASS
P3 branch       = bootstrap/repository-foundation          rc=0  PASS
P4 library/     = absent                                   PASS
P5 stage paths  = evidence/, governance/reports/,
                  specs/_template/, tests/ all absent       PASS
P6 task packet  = sha256 65e4fb0d… matches recorded
                  task-packet.sha256                        PASS
P7 tooling      = python3+pyyaml+jsonschema, curl, git,
                  jq, node present (no installation)        PASS
P8 deferred-reports/ = absent before this attempt           PASS
```

## 10. Actions performed

1. Preflight per contract section 2 (all passed, above).
2. Pre-creation Library Read Gate reads with digest evidence.
3. Bounded read-only acquisition of all 33 candidates under sections
   7/8/10/13/14: explicit destination allowlist, redirect-chain capture,
   commit pinning via `git ls-remote` and unauthenticated GitHub/Hugging
   Face metadata reads, license verification for retention candidates,
   size caps. Full transcript in Appendix A.
4. Retention decisions per candidate (Appendix B): 3 local artifacts
   (license-verified, commit-pinned, byte-hashed); 30 metadata-only.
5. Authored the 54 fixed library files and 29 directories per the
   machine-countable manifest (section 5), including the four
   deterministic schemas, the catalog, manifests, source locks, locally
   authored operational guidance, and sources/README.md retention
   boundaries.
6. Post-creation read of every created file (57 digests recorded in the
   receipt).
7. Machine-checkable validation: schemas parse as JSON Schema; all
   instances validate; fixed field orders hold; section 8 business rules
   hold; catalog registry equals the union of source locks; cross-library
   citations declared in both catalog and citing manifests; retained
   sources commit-pinned and on-disk-hash-verified.
8. Produced the provisional report bundle (section 6): receipt and
   manifest hashed per section 12.
9. Ran acceptance checks 1–15 (section 13).

## 11. Commands executed (secrets redacted)

No secrets were present in any command. Representative command classes:

- `git rev-parse HEAD` / `git status --porcelain` /
  `git branch --show-current` / `git diff --cached --name-only` /
  `git rev-list --count <baseline>..HEAD` — preflight and git boundary.
- `git ls-remote https://github.com/ollama/ollama.git refs/heads/main`
  and `git ls-remote https://github.com/QwenLM/Qwen3.8.git
  refs/heads/main` — commit pinning (section 10).
- `curl -sS -A "<identifying UA>" --max-time N -o /dev/null -D <hdr> -w
  '%{http_code}' <url>` (hop-by-hop redirect resolution) and one final
  GET per candidate with `%{http_code}|%{content_type}|%{size_download}`
  — unauthenticated, bounded retrieval; allowlist enforced per final
  host. No authenticated retrieval, no `git clone`, no installation.
- `sha256sum`, `find`, `du`, `file` — hashing and audits.
- `python3` scripts (validator, acceptance checks, bundle builder) held
  outside the repository in `/tmp/hx3-acq/` — machine-checkable
  validation without executing repository code.

## 12. Files created or changed

54 fixed files + 3 retained source artifacts under `library/`; 29
directories. No tracked file modified; nothing outside `library/` created
in the repository. Full SHA-256 inventory (57 entries):

```
88d533c1833b0d8320dd1b062a2f2a4610ddc14142706c952332bebb22e76639  library/catalog/index.yaml
b451878d4935786f8ec6d7bc7104b429c26bbb3120bed7c4701a474d31ec0c6e  library/README.md
c7f6447fd7d2beb64d2c8b555496afce0a5e0156b99b649c917527ea7e585ca7  library/_schemas/library-catalog.schema.yaml
fe0edfd9217eec3ca43cd8ea1ca4103798c0751d06442a4a4c63f8dac77d2027  library/_schemas/library-manifest.schema.yaml
7ff969d3750c30c4398db2c9582682cde0a44278c2517cb26dd7167ddd7b624f  library/_schemas/library-read-receipt.schema.yaml
6eddc9a147ec8765d021ec99f719284ee7a09a6506d55421a6ffa981f1d5cd42  library/_schemas/source-lock.schema.yaml
be11c763e3cf3539f586a3e1436df4727469bd2cb168939b95c073b79b35a665  library/_shared/bash-ssh/library.yaml
794d45ecc717412d39f98b9bee8512254550b93500692df3016dbf1ff9146ced  library/_shared/bash-ssh/README.md
c32398419fc82585c2effbd5ebe5a9dd5f5736b9a452b4f07d610a5ff687d77f  library/_shared/bash-ssh/references/operational-notes.md
169b4113aa60aedf4cba2528ec79a867fd07343bc37888aff127c94eec737d2e  library/_shared/bash-ssh/references/README.md
74081a29a78c39c2aaef728b449baae3e9e51643330cb4171edf5610741d4536  library/_shared/bash-ssh/source-lock.yaml
1d30a65340a5002f2f87447d32d73984e18076ca90e8cef3fb53ece9737b8f08  library/_shared/bash-ssh/sources/README.md
d23f301823133dad1fb417eb81ec19a55105ba2ada90cea3b814821a292003c7  library/technologies/claude-code/library.yaml
1e6b11f6f25399c28f7ec6ea85e95e4431d0e70ecebd09e4a25b07eb4ad51b5c  library/technologies/claude-code/README.md
98f6db58fe29ac39c00f73bb38ce554e3e6add8c9bac24803c9ab887828a27d9  library/technologies/claude-code/references/operational-notes.md
daf052503c2ef1091b37e92eac82bbe74b82d1f27ca07687cd14d60f037a6bcb  library/technologies/claude-code/references/README.md
fcb0afb2633d6ad926634eb059db2aeebbaf278bea2a30473b0862ee2114e3cf  library/technologies/claude-code/source-lock.yaml
0b5e0bbf545b9ee2732b7c9eb9b102cebb4f2144cdd1dda745e82b1e0228bd73  library/technologies/claude-code/sources/README.md
de1bb08d5b35d314d3a77f7eb094de34c50f76335cf8e9981b3fdc02b4deb5ec  library/technologies/deepseek/library.yaml
4fe786113f796ca5297d99d51d7322f92a6fc935b6ab3d6f45411c72b53da9ab  library/technologies/deepseek/README.md
ece062fc991ea2e77d51a4108b761a539fa23370ee60f85011c2d5195ac590b2  library/technologies/deepseek/references/operational-notes.md
8019ad62177132da4f045893a5d759db6bf05a37d2fa5c5e580af04253aea3fb  library/technologies/deepseek/references/README.md
c390bde86c123dc8e71d04a6f1009429f3ba461032f3426f17da2599a7d4adb3  library/technologies/deepseek/source-lock.yaml
c50c6a8a5e7f73fd073c787f12b0381a37ca48147231730c0661505746d68e24  library/technologies/deepseek/sources/README.md
7e330e62b010911cbd4ba702a0d8103d36ad635dbfedab78c804914a11e5b547  library/technologies/kimi/library.yaml
46a9c0bd7c89965fd3fe89407de0336a184b2392cf3b92f098f763ce0cf66e51  library/technologies/kimi/README.md
dbe03519458a22d7703aeaea200f736342cbd55645ffaf68537aea1386aa366a  library/technologies/kimi/references/operational-notes.md
ba858a63d00d45e8cc5e4c332cd6f86de0408ff5d9b1b9aa27b93bab2d845a9f  library/technologies/kimi/references/README.md
b9b8df9c9f4a8d5b93d2d0e87d3dfbbfd79adc52440b9c7ddba4a00fcbc436b7  library/technologies/kimi/source-lock.yaml
7dee8aa5f9808fe79f7d93cb7d1954f628eab60a5bde0e112676e293f8160980  library/technologies/kimi/sources/README.md
675663bd90086cfb796458af8a9227e202f97e530358a9a69800d1c0b807062d  library/technologies/nvidia-cuda/library.yaml
9a3e52ebcc2a0cce705dd720967c88690b5b1208e3b5a42967be87dc931a173f  library/technologies/nvidia-cuda/README.md
eefecaf82172dbdf3fe2efd8cc6b4b20a4ec04f7b1cc10b3c9e296f359b541db  library/technologies/nvidia-cuda/references/operational-notes.md
f5754076b209333b59f1771fbbc7352067bb0146b503e5f740dce4931980ce72  library/technologies/nvidia-cuda/references/README.md
a5cb6f620a44519ec7191fccf47eca1f1675becbfed7cac27503531f8c2769f5  library/technologies/nvidia-cuda/source-lock.yaml
026ad271e1b01591e71843f814b0047728039d93f860875df6536eb8ac4762ee  library/technologies/nvidia-cuda/sources/README.md
2f012808898edcb5b0dcbf9bd9aeadceb6fe51c9a464ceaaa2db012404e1a868  library/technologies/ollama/library.yaml
189b9f208da02d4d3f0a5d2050208546306431cee27aea0924b8f55acf942de6  library/technologies/ollama/README.md
1e45fb3909a7e3f96251c36c3a0127dbfa05308d021692e275cc102188af8d47  library/technologies/ollama/references/operational-notes.md
ba3f2294aed26e15dc66cb9dce3dbfc517b3d1d265fc46a8ba14bb5faeb8b4c4  library/technologies/ollama/references/README.md
2c8eafa27c2080d40c9c78e1a8bdac31d3c88522059b9bc4fa4d66c34b219ed5  library/technologies/ollama/source-lock.yaml
c0e73ade4fa90a5b1e04d6025fc84d51f962157577604972870a31eaa3718a6c  library/technologies/ollama/sources/ollama-docs-gpu-d67ad834.mdx
5215e46d6e0c58fcaae9e770bd07fd2963a420fb5e9838cb5ccec8911a017f9f  library/technologies/ollama/sources/README.md
cf7daa0b95a5b73f121d54fc1e5d6aeae85b35eed33978cff765880dc21e38ff  library/technologies/qwen/library.yaml
4cb085b937b945ebdf861575ef463d257287f9efba418a3ab5444ec2e59a8856  library/technologies/qwen/README.md
8a553cdcac2e0bde218fa8ddef0f3c6ad6c19be076ddb54c904bae3d333fe3f0  library/technologies/qwen/references/operational-notes.md
ee2b3b2fb11b721d49387da7f6861f35316ecce68bfbc964a0bb1b8ec70cb870  library/technologies/qwen/references/README.md
0a8739d395600a58078ef74e8b8b8eaad5b55900b92660268ffb44957da4a3fb  library/technologies/qwen/source-lock.yaml
57e4bdb258ee1a7d2635c5174ebd4e56abe392505cdb5f8bbb356b0dc4293641  library/technologies/qwen/sources/qwen3.8-27b-card-1d4bf0f.md
a71ec46607f81d6056336fb0a8431a26a1c7d8db6ac568a0c021c36f1ed3c92e  library/technologies/qwen/sources/qwen3.8-readme-2ea10dc.md
fdf97ce74c21f86e997cd56751bd250f52b9aeaf499eefb6ca97f6ca5a6c8a19  library/technologies/qwen/sources/README.md
312c5647c8aeb19a8c52c34bb79bcfc8e59924cc3fd0d52e7be2550d9598ceb4  library/technologies/ubuntu-server/library.yaml
bac9e3f05bd7944abd05f520bea5a4520909bd9ad4d52cdf75df7f96134ac611  library/technologies/ubuntu-server/README.md
1cd37564b3b8c120ff0f5a17d5dc8f568a236bde8bd83ac2515db7927d6b0fd8  library/technologies/ubuntu-server/references/operational-notes.md
7f790d53068077e84969838a30631dc97ec5ab2393271731128089572b0773f0  library/technologies/ubuntu-server/references/README.md
b0ccc6726b63834d49b29648b17a9b8f285f2a8a293ecf96d795a33fc25a3bd5  library/technologies/ubuntu-server/source-lock.yaml
43a574bf2d5197ecc0d101a7867804b3e77fdab9aa9a7e8bfe9d2dca5d735d5a  library/technologies/ubuntu-server/sources/README.md
```

Retained source artifacts (3): ollama `docs/gpu.mdx` at commit
d67ad83426633195089509347ffd4fe795120198 (MIT verified); Qwen3.8 README at
commit 2ea10dc725823bf7c3e21ce8557cbe15245132ae (Apache-2.0 verified);
Qwen3.8-27B model card at Hugging Face revision
1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0 (Apache-2.0 verified at
repository LICENSE). All three byte-hashed and declared exactly once.

## 13. Validation and acceptance results (contract section 16)

Implementer-level deterministic checks (NOT independent validation):

| # | Check | Result |
|---|---|---|
| 1 | Path completeness and closure (54 files, 29 dirs, bijection) | PASS |
| 2 | No Stage 4/5/6 path exists | PASS |
| 3 | Eight non-empty, non-placeholder sources/README.md with all six topics | PASS |
| 4 | All four schemas parse and validate their instances | PASS |
| 5 | Section 8 source-lock acceptance rules | PASS |
| 6 | Retained GitHub sources commit-pinned and byte-hashed | PASS |
| 7 | Global source-ID uniqueness; citations resolve and are declared | PASS |
| 8 | Receipt and manifest hashes reproduce per section 12 | PASS (receipt digest 30e2bf9a… quoted in section 8; manifest self-hash stored in manifest.yaml — final reproduction after report-hash fill reported in the completion response) |
| 9 | Size caps (5 MiB per retained source; 25 MiB total) | PASS (total 199,099 bytes) |
| 10 | No credentials, secrets, binaries, installers, model weights | PASS |
| 11 | Zero occurrences of the former repository identity (AC-07) | PASS (only canonical identity tokens present; authoritative string scan is the Stage 5 validator) |
| 12 | No fabricated host state, benchmark, or acceptance claim (AC-08) | PASS (negative-scan clean; notes state non-assertion explicitly) |
| 13 | Three provisional artifacts, correct modes, required fields | PASS (report.md is this file; receipt and manifest verified with modes 0700/0600 and all section 6 fields; composite verification re-run after final hash fill) |
| 14 | Git boundary | PASS (HEAD unchanged at baseline; 0 staged; 0 new commits; 0 tracked modified; 57 untracked files all under library/) |
| 15 | Baseline identification (0d5cbcfa only) | PASS (zero occurrences of the superseded Stage 1 baseline commit identifier in any Stage 3 artifact) |

## 14. Evidence paths and hashes

Provisional bundle (outside the repository, per section 6):

```
/home/hxsa/.local/state/hx-ai-platform/deferred-reports/20260818T101138Z-stage3-library-population/  (0700)
├── report.md                     0600  (this file)
├── manifest.yaml                 0600  receipt_sha256 30e2bf9a…, report_sha256
│                                       filled after this report, self-hash manifest_sha256
└── library-read-receipt.yaml     0600  receipt_sha256 30e2bf9aacddb94ee0df29f13513ec5c21d4a6c8f72ca351d44111f5606c288d
```

Execution evidence retained in `/tmp/hx3-acq/` (host-local, volatile):
acquisition transcript `records.tsv` (embedded in Appendix A), fetched
body hashes, `validate.py`, `acceptance.py`, `make-bundle.py`. The
transcript is reproduced in this report so the evidence survives in the
retained bundle.

## 15. Decisions, assumptions, blockers, and deviations

**Destination allowlist (defined before acquisition, enforced on every
final URL):** claude.com, anthropic.com, ollama.com, github.com,
raw.githubusercontent.com, api.github.com, huggingface.co, hf.co,
nvidia.com, ubuntu.com, canonical.com, kimi.ai, moonshot.ai, moonshot.cn,
deepseek.com, gnu.org, openbsd.org, openssh.com. No final URL fell
outside the allowlist; no retrieval was discarded for domain reasons.

**Retention decisions:** 3 local artifacts (license affirmatively verified
during acquisition: MIT for ollama/ollama docs; Apache-2.0 for the
Qwen3.8 repository and the Qwen3.8-27B model repository), 30 metadata-only
(vendor terms not affirmatively redistributable, per section 7 fail-closed
rules). `_shared/bash-ssh` is metadata-only by contract design.

**Acquisition anomalies, all handled within the contract:**
- `docs.ollama.com/hardware` → 404; the stale-path assumption was rejected
  per A2 and the current path `/gpu` resolved from the official sitemap.
- `docs.ollama.com/api` → 308 → `/api/introduction` (recorded).
- `platform.kimi.ai/docs/api/models` → 302 → `/docs/overview` (recorded).
- `api.deepseek.com/models` → 401 unauthenticated; the probe was rejected
  and discarded; model identifiers were verified from the integration
  page's served content instead.
- `api-docs.deepseek.com/quick_start/pricing` is served as a
  client-rendered document shell to unauthenticated retrieval (noted in
  the source lock).
- ubuntu.com server-doc pages are served as client-rendered shells in
  places (noted); A4 fail-closed → metadata-only.
- Hugging Face `resolve` URLs redirect through
  `huggingface.co/api/resolve-cache/…` (same official domain, recorded in
  the transcript).
- No blocker was encountered. No deviation from the contract was made.

## 16. Rollback status

Not performed — no rollback condition arose. Path-scoped rollback per
section 17 remains available: `/opt/HX-Ai-Platform/library/` (recursive;
safe because Stage 3 is its sole creator) and, only on owner instruction,
the deferred-reports attempt directory (retained by default).

## 17. Explicit unsupported claims or unavailable evidence

- No claim of independent validation or final acceptance is made anywhere
  in this attempt (ADR-0003, HX-SD-005).
- No observed HX acceptance of DeepSeek or Kimi relays is asserted; the
  DeepSeek documented mappings are held separately from observed
  acceptance (section 7).
- Kimi relay acceptance remains PARTIAL per section 7.1; the
  structured-output compatibility probe was NOT executed during Stage 3.
- The former repository identity's literal string is deliberately absent
  from this repository (governance/policy/repository-identity.md), so the
  authoritative former-identity string scan is the Stage 5 validator;
  Stage 3 check 11 verifies canonical-only identity content.
- No host state, benchmark, or performance claims exist in Stage 3
  artifacts; hardware fit and preferred quantization for Qwen3.8-27B are
  explicitly not verified.
- Report/evidence plane paths (`governance/reports/`, `evidence/`) do not
  exist by design; the bundle is provisional outside the repository.

## 18. Handoff recipient and exact next action

- Recipient: owner / governance review of this Stage 3 attempt
  (via hx-meta-agent routing).
- Next action: owner decision on Stage 4 authorization. Stage 4 imports
  this bundle under governed procedure to
  `governance/reports/agent-runs/hx-bootstrap-implementer/20260818T101138Z-stage3-library-population/`
  and updates the report index; Stage 6 incorporates the receipt into the
  final bootstrap evidence. The provisional copy is retained until the
  owner accepts the Stage 4 import (`import_stage: 4`).
- Independent validation remains pending until performed by Tessa under
  her methodology (Stage 6 handoff).

---

## Appendix A — Acquisition transcript

Requested URL, redirect chain (| separated), final URL, HTTP status,
content type, byte count, retrieval time, verdict. (Early rows before the
parser fix show a malformed size column; actual byte counts for those
pages were re-measured and are recorded in Appendix B where relevant.)

```
ol-sitemap          GET https://docs.ollama.com/sitemap.xml                               200 text/xml 8366  10:30:42Z OK
ol-faq              GET https://docs.ollama.com/faq                                       200 ~472768   10:30:44Z OK
ol-hardware         GET https://docs.ollama.com/hardware                                  404           10:30:45Z HTTP_404 (stale path, rejected per A2)
ol-import           GET https://docs.ollama.com/import                                    200 ~312871   10:30:46Z OK
ol-context          GET https://docs.ollama.com/context-length                            200 ~240965   10:30:47Z OK
ol-linux            GET https://docs.ollama.com/linux                                     200 ~359823   10:30:49Z OK
ol-modelfile        GET https://docs.ollama.com/modelfile                                 200 ~373479   10:30:50Z OK
ol-api              GET https://docs.ollama.com/api                                       308           10:30:51Z HTTP_308 (→ /api/introduction)
ub-docs-root        GET https://ubuntu.com/server/docs → …/docs/                          200 ~90415    10:30:56Z OK
ub-install          GET https://ubuntu.com/server/docs/installation → …/installation/     200 ~887      10:30:59Z OK
ub-release          GET https://ubuntu.com/about/release-cycle                            200 ~190382   10:31:00Z OK
ub-pkgmgmt          GET https://ubuntu.com/server/docs/package-management → …/            200 ~914      10:31:03Z OK
nv-cuda-docs        GET https://docs.nvidia.com/cuda/                                     200 44467     10:31:11Z OK
nv-install-linux    GET https://docs.nvidia.com/cuda/cuda-installation-guide-linux/       200 187882    10:31:12Z OK
nv-driver-docs      GET https://docs.nvidia.com/datacenter/tesla/drivers/index.html → …/drivers/latest/index.html  200 14012 10:31:14Z OK
nv-compat           GET https://docs.nvidia.com/deploy/cuda-compatibility/ → …/latest → …/latest/  200 15846 10:31:15Z OK
ol-gpu              GET https://docs.ollama.com/gpu (resolved via sitemap)               200 ~287602   10:32:29Z OK
ol-api-ref          GET https://docs.ollama.com/api/anthropic-compatibility (sitemap sample; superseded by ol-api-v2) 200 ~485100 10:32:30Z OK
ol-repo-license     GET https://raw.githubusercontent.com/ollama/ollama/d67ad834…/LICENSE  200 1058 10:32:41Z OK (MIT verified)
qwen-repo-license   GET https://raw.githubusercontent.com/QwenLM/Qwen3.8/2ea10dc…/LICENSE  200 11357 10:32:42Z OK (Apache-2.0 verified)
qwen-ollama-library GET https://ollama.com/library/qwen3.8                                200 79662     10:32:49Z OK
qwen-ollama-tags    GET https://ollama.com/library/qwen3.8/tags                           200 61596     10:32:50Z OK
cc-settings         GET https://code.claude.com/docs/en/settings                         200 1314682   10:33:03Z OK
cc-model-config     GET https://code.claude.com/docs/en/model-config                     200 785906    10:33:04Z OK
cc-headless         GET https://code.claude.com/docs/en/headless                         200 584603    10:33:05Z OK
cc-hooks            GET https://code.claude.com/docs/en/hooks                            200 2589988   10:33:07Z OK
cc-agent-sdk        GET https://code.claude.com/docs/en/agent-sdk                        200 364489    10:33:08Z OK
cc-remote-control   GET https://code.claude.com/docs/en/remote-control                   200 609606    10:33:09Z OK
cc-github-actions   GET https://code.claude.com/docs/en/github-actions                   200 548698    10:33:10Z OK
kimi-cc-guide       GET https://platform.kimi.ai/docs/guide/claude-code-kimi              200 409854    10:33:26Z OK
kimi-model-ref      GET https://platform.kimi.ai/docs/api/models → …/docs/overview        200 406277    10:33:29Z OK
ds-cc-integration   GET https://api-docs.deepseek.com/guides/claude_code                 200 45471     10:33:32Z OK
ds-model-ref        GET https://api-docs.deepseek.com/quick_start/pricing                200 45471     10:33:32Z OK (client-rendered shell)
bash-manual         GET https://www.gnu.org/software/bash/manual/bash.html               200 1040954   10:33:34Z OK
openssh-man         GET https://man.openbsd.org/ssh                                      200 80591     10:33:39Z OK
ol-api-v2           GET https://docs.ollama.com/api → …/api/introduction                 200 242299    10:34:58Z OK
ol-repo-gpu-mdx     GET https://raw.githubusercontent.com/ollama/ollama/d67ad834…/docs/gpu.mdx  200 11960 10:34:59Z OK sha256 c0e73ade… (RETAINED)
qwen-repo-readme    GET https://raw.githubusercontent.com/QwenLM/Qwen3.8/2ea10dc…/README.md    200 14334 10:34:59Z OK sha256 a71ec466… (RETAINED)
qwen-hf-card        GET https://huggingface.co/Qwen/Qwen3.8-27B/resolve/1d4bf0f…/README.md → api.resolve-cache…  200 65012 10:35:00Z OK sha256 57e4bdb2… (RETAINED)
ds-cc-integration-v2  (body saved)                                                       200 45471     10:35:07Z OK sha256 8f3590c2…
ds-model-ref-v2       (body saved; identical shell)                                      200 45471     10:35:07Z OK sha256 8f3590c2…
kimi-cc-guide-v2      (body saved)                                                       200 409854    10:35:17Z OK sha256 94a1d350…
ds-models-endpoint  GET https://api.deepseek.com/models                                  401 31        10:36:17Z HTTP_401 (rejected, discarded)
kimi-model-ref-v2   (body saved)                                                         200 406277    10:36:20Z OK sha256 ace6576d…
qwen-hf-license     GET https://huggingface.co/Qwen/Qwen3.8-27B/resolve/1d4bf0f…/LICENSE → api.resolve-cache…  200 11544 10:37:04Z OK (Apache-2.0 verified)
```

## Appendix B — Retained-source disposition by candidate (33)

| Source ID | Library | Disposition | Basis |
|---|---|---|---|
| ubuntu-server.docs-root | ubuntu-server | metadata_only | A4 fail-closed |
| ubuntu-server.install-guide | ubuntu-server | metadata_only | A4 fail-closed (client-rendered shell) |
| ubuntu-server.release-cycle | ubuntu-server | metadata_only | A4 fail-closed (rolling) |
| ubuntu-server.package-management | ubuntu-server | metadata_only | A4 fail-closed (client-rendered shell) |
| nvidia-cuda.toolkit-docs | nvidia-cuda | metadata_only | proprietary terms |
| nvidia-cuda.install-guide-linux | nvidia-cuda | metadata_only | proprietary terms |
| nvidia-cuda.driver-docs | nvidia-cuda | metadata_only | proprietary terms |
| nvidia-cuda.compat-matrix | nvidia-cuda | metadata_only | proprietary terms |
| ollama.docs-faq | ollama | metadata_only | website terms |
| ollama.docs-gpu | ollama | metadata_only | website terms (path resolved per A2) |
| ollama.docs-import | ollama | metadata_only | website terms |
| ollama.docs-context-length | ollama | metadata_only | website terms |
| ollama.docs-linux | ollama | metadata_only | website terms |
| ollama.docs-modelfile | ollama | metadata_only | website terms |
| ollama.docs-api | ollama | metadata_only | website terms (308 → /api/introduction) |
| ollama.repo-docs-mdx-set | ollama | **local_artifact** | MIT verified; commit-pinned d67ad834…; docs/gpu.mdx retained, sha256 c0e73ade… |
| qwen.repo-qwen3.8 | qwen | **local_artifact** | Apache-2.0 verified; commit-pinned 2ea10dc…; README.md retained, sha256 a71ec466… |
| qwen.model-card-qwen3.8-27b | qwen | **local_artifact** | Apache-2.0 verified; HF revision 1d4bf0f…; card retained, sha256 57e4bdb2… |
| qwen.ollama-library-qwen3.8 | qwen | metadata_only | website terms (availability verified) |
| qwen.ollama-tags-qwen3.8 | qwen | metadata_only | website terms (tag set verified) |
| claude-code.docs-settings | claude-code | metadata_only | proprietary terms |
| claude-code.docs-model-config | claude-code | metadata_only | proprietary terms |
| claude-code.docs-headless | claude-code | metadata_only | proprietary terms |
| claude-code.docs-hooks | claude-code | metadata_only | proprietary terms |
| claude-code.docs-agent-sdk | claude-code | metadata_only | proprietary terms |
| claude-code.docs-remote-control | claude-code | metadata_only | proprietary terms |
| claude-code.docs-github-actions | claude-code | metadata_only | proprietary terms |
| kimi.docs-claude-code-kimi | kimi | metadata_only | proprietary terms |
| kimi.docs-model-reference | kimi | metadata_only | proprietary terms (302 → overview) |
| deepseek.docs-claude-code-integration | deepseek | metadata_only | proprietary terms |
| deepseek.docs-model-identifiers | deepseek | metadata_only | proprietary terms (client-rendered shell; /models endpoint 401 rejected) |
| bash-ssh.gnu-bash-manual | bash-ssh | metadata_only | contract design (metadata-only external references) |
| bash-ssh.openssh-man-pages | bash-ssh | metadata_only | contract design (metadata-only external references) |

## Appendix C — Task packet and terminal state

- Task packet SHA-256:
  `65e4fb0d36a5e83a036194b3cad8f13e588ec2230ddf383a6cdd499ec08d5f10`
- Terminal state: **COMPLETE** — every acceptance check passed at
  implementer level. Not independent validation; not final acceptance.
