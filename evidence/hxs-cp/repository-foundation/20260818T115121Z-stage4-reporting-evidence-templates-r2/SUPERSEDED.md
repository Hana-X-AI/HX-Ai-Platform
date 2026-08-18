# SUPERSEDED — EXECUTED ONCE, RETURNED BLOCKED

| Control | Value |
|---|---|
| Packet | `task-packet.md` |
| SHA-256 | `1f920f65fda9459450f18486d4ad57d4d5fb63a1b3ba1c8274d472a5608a31ce` |
| Contract revision | 1.0.2 |
| Executed | 2026-08-18, once, DeepSeek V4 Pro, `--permission-mode auto` |
| Terminal state | **`BLOCKED`** at Library Read Gate step 4 |
| Repository mutation | **none** — zero files created or modified |
| Superseded by | contract 1.0.3, packet `…-r3`, SHA-256 `3689cc08be3e026130ae695412890efebddd8ba601afbb3d784d74e33b7fb7c9` |

## Why it blocked

`library/_schemas/library-read-receipt.schema.yaml` pinned six Stage 3 values as JSON Schema
`const`, so a genuine Stage 4 receipt produced six Draft7 violations. A schema-valid receipt
would have had to claim the Stage 3 identity — the prohibited copy. `library/` was frozen by
the contract, so the defect could not be corrected within the attempt. The implementer halted
without improvising and performed no rollback.

## Retention

Retained unmodified as the record of an authorized attempt that correctly fail-closed. Its
session captures at
`/home/hxsa/.local/state/hx-ai-platform/session-capture/20260818T115121Z-stage4-reporting-evidence-templates/`
are preserved for later governed import. Neither this packet nor its sidecar has been edited;
this note is a sibling artifact.
