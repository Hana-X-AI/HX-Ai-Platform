# <SPEC-ID> — Evidence Handoff

> Template. Handoff manifest contract for `<SPEC-ID>`. Summaries are not
> evidence.

## Handoff structure

A handoff manifest lists, for every retained artifact:

- absolute source path;
- repository destination under `evidence/<host>/<mission-id>/<attempt-id>/`;
- kind;
- full byte-level SHA-256;
- canonical SHA-256 where the artifact carries a self-hash field (erratum
  2.1.2 procedure: canonical JSON, self-hash key excluded);
- byte count;
- modes (pre/post where normalized; `chmod` alters no bytes).

## Mandatory gates before handoff

- **Library Read Gate** completed for the handing-off agent, with its receipt
  at `governance/reports/agent-runs/<agent-id>/<attempt-id>/library-read-receipt.yaml`.
- Retained report with explicit status at
  `governance/reports/agent-runs/<agent-id>/<attempt-id>/`.
- `governance/reports/agent-runs/index.yaml` entry present.

## Handoff recipient

<Recipient and exact next action, e.g. Tessa independent validation attempt.>

## Prohibited in handoffs

Secrets, credentials, or secret-bearing environment output; fabricated
evidence; edited historical artifacts (imported content is preserved
verbatim; post-import state is recorded additively).
