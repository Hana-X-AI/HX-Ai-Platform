# STAGE 3 POST-EXECUTION ERRATUM — 2.1.2

| Control | Value |
|---|---|
| Erratum ID | `stage3-erratum-2.1.2` |
| Applies to | FINAL STAGE 3 EXECUTION CONTRACT revision 2.1.1 |
| Referenced packet | `task-packet.md` |
| Referenced packet SHA-256 | `65e4fb0d36a5e83a036194b3cad8f13e588ec2230ddf383a6cdd499ec08d5f10` |
| Task ID | `20260818T101138Z-stage3-library-population` |
| Operational baseline | `0d5cbcfa736d9a44158e28c4e7dd62967b987973` |
| Issued | 2026-08-18, post-execution |
| Status | RECORDED — pending owner acceptance |
| Authority | Hana-X CAIO |

## 1. Standing of this erratum

Contract revision 2.1.1 and its executed task packet are **immutable and unmodified**.
The packet retains SHA-256 `65e4fb0d36a5e83a036194b3cad8f13e588ec2230ddf383a6cdd499ec08d5f10`,
re-verified at closeout.

This erratum is a **separate, separately hashed artifact**. It does not amend, replace,
supersede, or reissue 2.1.1. It records an interpretation of one clause that was
ambiguous as written, so that Stage 4 and any later validator apply the same reading the
implementer applied.

## 2. The ambiguity

Contract 2.1.1 section 12 states:

> `report_sha256` and `receipt_sha256` as recorded INSIDE the manifest are ordinary
> byte-level SHA-256 of those sibling files — no exclusion applies, since neither file
> contains its own digest.

The stated premise is false for the receipt. Section 12 separately requires every receipt
instance to carry a `receipt_sha256` field. The receipt therefore **does** contain its own
digest, and the "no exclusion applies" reasoning cannot hold for it.

The clause consequently admits two incompatible readings for the manifest's
`receipt_sha256` value:

| Reading | Value | Consequence |
|---|---|---|
| A — literal byte-level SHA-256 of the receipt file | `7eddc6ec…` | Differs from the digest the receipt itself carries; two different numbers describe the same object |
| B — canonical-JSON digest, self-hash key excluded | `30e2bf9a…` | Single consistent digest for the receipt everywhere it is referenced |

The implementer applied reading **B**.

## 3. Accepted interpretation

**Reading B is the accepted interpretation.**

Wherever a receipt digest is recorded — inside the receipt, inside the manifest, or in any
Stage 4 index or validator — it is the **canonical-JSON digest computed by the section 12
procedure**: parse the YAML, remove the self-hash key (`receipt_sha256`), serialize to JSON
with lexicographically sorted keys, no insignificant whitespace, UTF-8; SHA-256 the
resulting bytes.

Rationale: reading B yields one digest per object rather than two, and it is
independently reproducible from the artifact alone. Reading A would require every consumer
to know which of two digests a given field meant.

`report_sha256` is unaffected. `report.md` contains no self-digest, so its recorded value
remains an ordinary byte-level SHA-256, and it verified as such at closeout.

## 4. Verified values

| Artifact | Digest | Method | Result |
|---|---|---|---|
| `report.md` | `de07367a8b0ae87670da4f0312fed40773b7ca2bd41d137fc2948a48aa784b58` | byte-level `sha256sum` | reproduces |
| `library-read-receipt.yaml` | `30e2bf9aacddb94ee0df29f13513ec5c21d4a6c8f72ca351d44111f5606c288d` | section 12 canonical-JSON | reproduces |
| `manifest.yaml` | `9a4a7b0bdb43b69c325ad7f7806a68720aad56b1e88a518d746418cf1e62bbc3` | section 12 canonical-JSON, `manifest_sha256` excluded | reproduces |

Byte-level SHA-256 of `library-read-receipt.yaml` is `7eddc6ec…`. It is recorded here for
completeness and is **not** the governing value under the accepted interpretation.

## 5. Limits of this erratum

This erratum:

1. does **not** retroactively change the authorization granted for Stage 3;
2. does **not** change the execution scope defined by packet `65e4fb0d…`;
3. does **not** change, revalidate, or re-grade any Stage 3 result;
4. does **not** alter the Stage 3 acceptance verdict, which remains an implementer-level
   result pending independent Tessa validation;
5. creates no new authority and authorizes no action.

Its sole effect is interpretive: it fixes which of two readings of one clause governs.

## 6. Stage 4 obligations

Stage 4 import shall:

1. preserve the original task packet **and** its `task-packet.sha256` byte-for-byte;
2. preserve this erratum **and** its `erratum-2.1.2.sha256` byte-for-byte;
3. import both into the governed report plane as a linked pair — the erratum is
   meaningless detached from the packet it interprets, and the packet is incomplete
   without the interpretation actually applied at execution;
4. apply reading B when verifying any receipt digest;
5. record both digests in the report index.

Neither artifact may be rewritten, normalized, reformatted, or merged into the other.

## 7. Forward correction

Any future Stage 3-class contract shall state the receipt-digest rule unambiguously in a
single clause, for example: *a digest recorded for an artifact that carries its own
self-hash field is always the canonical-JSON digest with that field excluded; a digest
recorded for an artifact carrying no self-hash field is the byte-level digest.* This
erratum exists because 2.1.1 asserted a premise about its own artifacts that was untrue.
