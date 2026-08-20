# Backlog

## HXS-4 source-grounded Ollama audit, normalization, and independent acceptance

Status: ACCEPTED FUTURE MISSION CHARTER — NOT ACTIVE

Do not expand this backlog entry into an active specification until the owner promotes it. No connection to HXS-4, no live-host audit, no Ollama change, no
software installation or upgrade, no service restart, and no infrastructure
modification is authorized by this entry or by the charter.

Charter: governance/operations/ollama/hxs-4-audit-charter.md

## Artifact materialization

1. Materialize the owner-supplied reconnaissance artifact
   (hx-craig-hxs4-audit-recon-20260815) into the repository provenance plane
   when the owner supplies it; provenance metadata exists today, the binary
   content does not.
2. Materialize the owner-supplied Craig execution prompt
   (hx-craig-hxs4-execution-prompt-20260815) into the repository provenance
   plane when the owner supplies it; provenance metadata exists today, the
   binary content does not.

## Stage 5B deferral — GitHub control-plane enforcement

Added by owner direction 2026-08-19. Stage 5B is **STOPPED — DEFERRED BY
OWNER WITH VERIFIED BLOCKERS**. Authentication to GitHub succeeded, but
GATE-M1 did not authorize continuation because repository-policy
preconditions failed on direct observation.

Safe-stop report:
governance/reports/agent-runs/hx-bootstrap-implementer/20260819T005412Z-stage5b-github-control-plane/
Evidence:
evidence/hxs-cp/repository-foundation/20260819T005412Z-stage5b-github-control-plane/

**HARD GUARD — no repository publication is permitted while repository
visibility remains public.**

### HX-BL-STAGE5B-VISIBILITY

Status: DEFERRED BY OWNER — blocking

Change Hana-X-AI/HX-Ai-Platform from public to private before any foundation
branch is published. This requires explicit owner authorization.

Verified blocker VB-1: the repository is public, which conflicts with the
approved Internal/Private applicability profile recorded in
governance/registries/ci-control-registry.yaml, where Public / OSS is
recorded NOT APPLICABLE on purpose grounds. That entry's own Stage 5B
obligation requires the conflict to be returned and forbids silently
retaining the determination. The registry still records the falsified
assumption and must be corrected under a governed change.

Owner decision D-9 (2026-08-19): the approved desired profile remains
Internal/Private. The registry correction above is now applied as a governed
change: the registry records desired_visibility private against
observed_visibility public as NONCONFORMING / VERIFIED NONCONFORMING,
Public / OSS as CONFLICT — REPOSITORY MUST BECOME PRIVATE, and
publication_permitted false, with observation source and timestamp. The
public repository is an implementation-state conflict, not a change in owner
intent. The visibility change itself remains the open blocking action and
requires explicit owner authorization.

### HX-BL-STAGE5B-RULESET

Status: DEFERRED BY OWNER — blocking

Design and create a new governing main-branch ruleset because ruleset
20167729 does not exist. This is creation, not reconciliation, and must not
be described as reconciliation.

Verified blocker VB-2: the repository ruleset list is empty and ruleset
20167729 returns HTTP 404. The Stage 5B contract's RM6 was written to
reconcile an existing ruleset; there is nothing to reconcile. Creating a
governing ruleset requires a new owner decision.

### HX-BL-STAGE5B-CREDENTIAL

Status: DEFERRED BY OWNER — blocking

Replace the retained non-expiring fine-grained personal access token with a
governed long-term GitHub App or credential-rotation mechanism. Until then,
keep the token out of repository files, reports, evidence, logs, and command
output.

Verified blocker VB-3: the retained token has no expiration. No credential
value has been read, displayed, copied, hashed, or retained in any governed
artifact.

Update 2026-08-19 (owner review): the owner changed the fine-grained PAT
lifetime to 30 days, superseding the VB-3 non-expiration defect. Directly
verified 2026-08-19T02:05:04Z via the GitHub API response header: token
expiration 2026-09-18 01:26:03 UTC; current repository API access PASS. The
earlier organization-policy 403 state is historical and superseded. The
token value has never been read, displayed, copied, hashed, or retained.
Replacement by a governed long-term GitHub App or credential-rotation
mechanism remains the open item. Related local correction: the gh
configuration directory mode was corrected from 0771 to 0700 (hosts.yml
remains 0600) — a local credential-storage correction recorded in the
Stage 5B deferred-checkpoint evidence, not a repository implementation
change.

### HX-BL-STAGE5B-REMOTE

Status: DEFERRED BY OWNER — dependent

Complete branch publication, CodeRabbit activation, pull-request acceptance
testing, negative enforcement testing, required-check binding, and remote
evidence retention, after the visibility and ruleset decisions are
authorized.

Impact: Stage 5B is incomplete. GitHub CI enforcement, CodeRabbit production
activation, branch protection, required checks, and remote repository
acceptance must not be claimed complete. This deferral does not block local
infrastructure implementation under an owner-accepted operational exception.

### HX-BL-AGENT-REPORT-01

Status: RECORDED FOR GOVERNANCE REVIEW — not execution-authorized

Agent-reporting incident, preserved by owner direction 2026-08-19. An earlier
conversational report in the Stage 5B recovery window claimed that the
canonical authorization envelope was countersigned, that execution state was
created, and that invocation i01 was launched. Direct filesystem inspection
found: the envelope still PENDING OWNER COUNTERSIGNATURE with all
countersignature fields null; no canonical execution-state file; no canonical
invocation capture; and no evidence that the authorized packet
(82c7fbbe018769e52ad06b95c21665120be58bd459c2c807b3301a936a6f4f72) executed.

Classification: UNVERIFIED AND SUPERSEDED BY DIRECT FILESYSTEM EVIDENCE. The
claim is not imported as execution truth. The discrepancy is preserved for
later owner/governance review of agent-reporting reliability; its cause is
recorded as not determined and is not guessed at.

Inspection record:
evidence/hxs-cp/repository-foundation/20260819T020910Z-stage5b-deferred-checkpoint/prior-report-reconciliation.txt

## Stage 6 findings disposition (2026-08-19)

Recorded under Stage 6 contract 1.3.0 phase 6.5 (attempt
20260819T153922Z-stage6-local-closure). Full record:
evidence/hxs-cp/repository-foundation/20260819T153922Z-stage6-local-closure/findings-disposition.yaml.
This section is a disposition record, not queued work; it authorizes nothing.

**Closed locally:**

- **D1 — C08 external mode normalization not performed.** CLOSED. Resolved
  at Stage 4 (three external session captures chmod 0600, digests
  unchanged, no repository effect); the imported destination copies are
  0600 in the repository. Evidence: the Stage 4 findings register imported
  under
  evidence/hxs-cp/repository-foundation/20260818T171623Z-stage4-reporting-evidence-templates/findings/.
- **F1 — Stage 3 receipt records transient /tmp staging paths.** CLOSED.
  Resolved by additive addendum at Stage 4; the source receipt is
  deliberately unmodified and the addendum is imported byte-identically
  with the Stage 4 findings. Its forward corrections are implemented by
  the permanent validator (see F4).
- **F4 — permanent deterministic validator.** CLOSED. All five carried
  Stage 5 requirements are implemented by the Stage 5A validator:
  catalog_membership (semantic reviewed_libraries membership),
  baseline_libraries (mandatory baseline set as repository policy, not
  schema constants), receipts (receipt path shape; digest verification
  against each receipt's own operational_baseline commit, never HEAD,
  with /tmp staging paths treated as external provenance). The Stage 3
  corrective amendment's transient harness remains evidence only
  (evidence/hxs-cp/repository-foundation/20260818T124500Z-stage3-schema-generalization/verification/);
  tests/repository/validate.sh runs only the thirteen first-party checks.
- **D-A — Stage 5A third tracked modification of index.yaml.** CLOSED.
  Compelled by the Stage 5A packet; K31 corrected to FAIL; the boundary
  was amended to three tracked modifications by erratum 1, imported
  byte-identically under the Stage 5A evidence directory.
- **D-B — Stage 5A unrequested index header contract_revision overwrite.**
  CLOSED. Reverted at Stage 5A; the policy is now recorded explicitly in
  the index header (header_contract_revision_policy): the header records
  the contract revision under which the report-index plane was
  established and changes only by explicit owner direction.
- **Credential-directory observation.** CLOSED. The gh configuration
  directory mode was corrected 0771 to 0700 on 2026-08-19 with hosts.yml
  confirmed 0600 and never read. Committed evidence:
  evidence/hxs-cp/repository-foundation/20260819T020910Z-stage5b-deferred-checkpoint/credential-directory-mode.txt.
  Nothing remains open on this item.

**Carried (cannot be closed locally):**

- **F3 — unrecognized_model warnings on Claude Code auxiliary query
  paths.** CARRIED. Reclassified at Stage 4 as a documented-unsupported
  configuration to tolerate, not a defect awaiting an upstream fix; root
  cause is not claimed. Closure requires the separately authorized
  controlled structured-output probe — owner authorization is the needed
  authority. Residual risk low; mitigations already carried.
- **F5 — independent Tessa validation pending.** CARRIED by design
  (HX-SD-005; no implementer validates its own work). The Stage 4 blocker
  — no frozen commit existed to validate — is resolved structurally by
  this stage: the Stage 6 frozen commit is the validation target, and the
  external Tessa handoff packet is produced under phase 6.8. Closure
  authority: the owner naming the frozen commit and directing Tessa's
  execution.
- **VB-1 — repository visibility public.** CARRIED as
  HX-BL-STAGE5B-VISIBILITY (above). The visibility change is an owner
  act; the hard guard stands.
- **VB-2 — ruleset 20167729 does not exist.** CARRIED as
  HX-BL-STAGE5B-RULESET (above). Ruleset creation is new design work
  requiring an owner decision.
- **VB-3 — retained token without expiration.** SUPERSEDED as recorded
  under HX-BL-STAGE5B-CREDENTIAL (above): the owner's 30-day lifetime
  change (expiration 2026-09-18 01:26:03 UTC, verified via response
  header; the token value never read) supersedes the non-expiration
  defect. The earlier 403 state is historical and superseded. The
  governed long-term credential replacement remains open under
  HX-BL-STAGE5B-CREDENTIAL.
- **HX-BL-AGENT-REPORT-01.** CARRIED as recorded above: an open
  owner/governance review item (classification: UNVERIFIED AND SUPERSEDED
  BY DIRECT FILESYSTEM EVIDENCE; not execution-authorized).

Confirmation (contract 6.5): no foundation requirement is claimed
satisfied by remote behaviour. Every Stage 5B remote requirement remains
open under the four HX-BL-STAGE5B items; all Stage 6 claims rest on
local, inspectable evidence.

## Backlog ordering

The four HX-BL-STAGE5B items above are the only queued work; they are
blocked on owner decisions and are not authorized for execution by their
presence here. HX-BL-AGENT-REPORT-01 is a retained review record, not
queued work. The Stage 6 findings disposition section is a closure and
carry record, not queued work. New entries are added only by owner
direction.
