# STAGE 5A POST-EXECUTION ERRATUM — BOUNDARY-1

| Control | Value |
|---|---|
| Erratum ID | `stage5a-erratum-boundary-1` |
| Applies to | Stage 5A task packet `05f418d1468ad889348aa1c9261e9dfa4fc6563c14ee400653b7a883d8873eae` |
| Attempt | `20260818T220522Z-stage5a-cicd-implementation` |
| Contract | 1.1.0 |
| Baseline | `79cf4e58eaea5a8c4c6292316a6180f4dc50871c` |
| Issued | 2026-08-18, post-execution |
| Authority | Hana-X CAIO |
| Status | RECORDED |

## Standing

The executed packet, its sidecar, its shipped `path-manifest.yaml`, and the accepted contract
bundle (1.1.0) are **immutable and unmodified**. This erratum is a separate additive artifact. It
does not amend, replace, or reissue any of them, and it does not retroactively change what was
authorized or executed.

## The defect

Packet section REPORT-OUT AND RETAINED EVIDENCE required indexing this attempt in
`governance/reports/agent-runs/index.yaml`. That file is tracked and was committed in Stage 4.
Modifying it is a tracked modification. The canonical path manifest and the authorization envelope
both declared `tracked_modifications: 2` — `specs/repository-foundation/spec.md` and `README.md`.

The packet therefore mandated an action that necessarily exceeded its own declared boundary. Any
faithful execution produces three tracked modifications.

## Owner disposition

The boundary is amended to **three** tracked modifications for this attempt:

1. `specs/repository-foundation/spec.md` — Phase 5A.0 authoritative-tree amendment
2. `README.md` — HX-SD-CI-001 v2.4 S13.1 risk-register summary
3. `governance/reports/agent-runs/index.yaml` — governed report indexing

The third is recognised as inherent to report-out, not as scope creep.

## Effect and limits

This erratum:

1. does **not** retroactively change the authorization granted;
2. does **not** change the executed scope or any Stage 5A result other than acceptance check K31,
   which is corrected from PASS to FAIL in the retained report;
3. creates no new authority and authorizes no action;
4. does **not** excuse deviation D-B, which was unrequested and has been reverted.

## Forward correction

Any future contract whose packet requires governed report indexing MUST declare
`governance/reports/agent-runs/index.yaml` as a tracked modification in its canonical path manifest
and authorization envelope. The Stage 5 deterministic validator SHOULD assert that the count of
modified tracked files equals the declared count, so this class of defect fails closed rather than
being resolved by implementer judgement.

## Stage 6 obligation

Preserve this erratum and the executed packet as a linked pair. Neither may be rewritten, merged,
or normalised into the other.
