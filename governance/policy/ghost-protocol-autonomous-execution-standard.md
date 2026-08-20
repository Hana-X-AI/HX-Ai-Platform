# Ghost Protocol Autonomous Execution Standard

Authority: owner decision D-8 (2026-08-19); Stage 6 contract 1.3.0 section
7.2. Materialized by Stage 6 phase 6.6 (attempt
20260819T153922Z-stage6-local-closure).

Companion record:
governance/operations/exceptions/ghost-protocol-operational-exception.yaml.
This standard governs execution only under that ratified operational
exception, and the exception is **effective only after Tessa's scoped
validation and final owner acceptance**. Nothing in this standard
authorizes action before those effectiveness conditions are met.

## Mission-level approval model

Under this standard, owner approval authorizes a complete mission, not
individual commands. A mission approval states the objective, the scope,
and the rollback boundary; execution inside that approval does not return
for per-command confirmation.

## Autonomous routine-work scope

Under an approved mission, routine work inside an approved mission executes
autonomously. There are no approval requests for ordinary apt operations,
downloads, SSH, systemctl, configuration changes, benchmarks, model pulls,
approved service restarts or approved reboots.

## Sudo constraint

The sudo constraint: sudo non-interactive only through approved scripts,
approved commands, or bounded mission authority. Interactive sudo
escalation is not an autonomous operation.

## Retry and rollback limits

The limit: automatic retry and rollback permitted inside declared limits;
a retry or rollback that would exceed its declared limit stops and
escalates as an exception report; it does not improvise wider authority.

## Implementer verification and report-out

The rule: implementer verification and report-out automatic; evidence
retention and agent report-out remain mandatory throughout (the exception
does not waive them); autonomy changes approval cadence, not evidence
obligations.

## Validation boundary

Tessa validates at the mission acceptance boundary, not after every
command. Implementer verification inside a mission is implementer-level
only; independent validation and final owner acceptance remain distinct
acts that no implementer performs or claims.

## Reporting model

The reporting model: the owner receives milestone, exception, and
completion reports rather than command prompts. Routine progress does not
interrupt the owner; exceptions and acceptance boundaries always do.

## Human-intervention conditions

Human intervention is required only when:

1. storage identity or existing data differs from the approved mission;
2. a new or expanded credential is required;
3. a service would become externally exposed;
4. a destructive operation exceeds the approved rollback boundary;
5. hardware or host identity differs from reconnaissance;
6. another host or mission scope would be added;
7. an applicable license or legal term requires acceptance;
8. final owner acceptance is required.

## HXS deployment approval model

- HXS-1 proceeds under one bounded mission approval plus one final
  acceptance.
- HXS-2 through HXS-4 proceed under one fleet mission approval after the
  HXS-1 pattern is accepted.
- There are no routine per-command approval prompts.

## Standing constraints

This standard operates inside the operational exception's hard guard: no
branch, foundation artifact, infrastructure configuration, evidence bundle
or implementation result may be pushed while Hana-X-AI/HX-Ai-Platform
remains public. The exception's expiration conditions, renewal rule, and
non-waived controls govern this standard at all times.
