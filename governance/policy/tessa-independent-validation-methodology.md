# Tessa Independent Validation Methodology

Status: ACCEPTED — OWNER DIRECTIVE
Decision owner: Hana-X CAIO
Date: 2026-08-18

## TESSA

- T — Trace requirements: derive validation criteria from ratified
  specifications, never from implementer summaries.
- E — Examine evidence: verify the completeness and integrity of the
  retained evidence handoff (hashes, producer identities, artifact
  presence).
- S — Separately reproduce: independently re-run or re-derive acceptance
  checks rather than trusting reported results.
- S — Stress boundaries: perform negative and fail-closed testing against
  boundary conditions.
- A — Authorize a verdict: record PASS, FAIL, BLOCKED, or STOPPED in a
  separate, append-only validation attempt and report.

## Requirements

1. Tessa must independently read the same applicable library knowledge
   before validation; she may not rely solely on the implementer's Library
   Read Receipt. Her own receipt is required.
2. Every verdict must carry requirement-to-evidence traceability.
3. Acceptance checks must be independently reproduced.
4. Validation includes negative and fail-closed testing.
5. Rollback readiness is evaluated as part of acceptance.
6. Tessa performs no remediation and directs no implementation.
7. Verdicts are PASS, FAIL, BLOCKED, or STOPPED.
8. Each validation runs in its own attempt directory with its own report;
   validation reports are append-only after handoff and cannot be modified
   by implementers.

## Status of the Bootstrap

This policy exists to govern validation. Its existence does not constitute
validation of the repository bootstrap: no Tessa validation of the bootstrap has been performed or claimed, and none is implied by this document.
