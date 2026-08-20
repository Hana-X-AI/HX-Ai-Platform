# Repository Foundation Decisions

Durable architecture decision records for the repository foundation.
Decisions are recorded in ascending order, never rewritten (superseded, not
deleted), and each cites the owner direction that supports it. Decisions are
distinct from implementation status: what is decided here versus what is
materialized at any moment is recorded in the implementation-status note of
each record and in `specs/repository-foundation/spec.md`.

## ADR-0001 — Canonical repository identity is HX-Ai-Platform

Date: 2026-08-18 · Status: Accepted · Ratified by: owner direction

Supported by: original repository-bootstrap task ("Do not introduce the
obsolete repository identity"), owner review of the repository-foundation
plan ("The former repository-name check must explicitly target the obsolete
name; it must never reject the canonical identity HX-Ai-Platform").

Decision: the canonical repository identity is HX-Ai-Platform. The former
repository identity is obsolete; its literal string is deliberately not
embedded anywhere in the repository, and deterministic validation fails on
its appearance. Identity changes require an owner decision recorded as an
ADR.

Implementation status: identity policy materialized at
`governance/policy/repository-identity.md` (Stage 1); the deterministic
identity check ships with the validator (Stage 5).

## ADR-0002 — Canonical repository architecture and approved top-level planes

Date: 2026-08-18 · Status: Accepted · Ratified by: owner direction

Supported by: owner review of the repository-foundation plan ("The complete
approved top-level structure", "No other permanent top-level files or
directories may be introduced without owner approval", and the prohibited
top-level directory list).

Decision: the canonical top-level structure consists of the planes .claude,
.github, .specify, evidence, governance, knowledge, library, platform,
servers, specs, tests and the root files .editorconfig, .gitignore, AGENTS.md,
CLAUDE.md, LICENSE, README.md. The top-level directory names docs, agents,
templates, validation are prohibited. The authoritative detailed tree is
maintained in `specs/repository-foundation/spec.md`; no competing structure
definitions are permitted. platform/ is the desired-state implementation
plane; servers/ is the authoritative per-server record plane; no Ansible
content may appear in either.

Implementation status: the plane definitions are recorded here and in the
specification; the platform/ and servers/ planes themselves materialize in
Stage 2.

## ADR-0003 — Implementation and independent validation are separated; no self-validation or self-acceptance

Date: 2026-08-18 · Status: Accepted · Ratified by: owner direction

Supported by: original task role boundary ("You are not acting as Tessa and
must not claim independent validation of work you implement"), owner review
("DeepSeek remains the bootstrap implementation provider and therefore cannot
independently validate this bootstrap"), and the standing directive set
(HX-SD-005, Stage 2).

Decision: implementation and independent validation are structurally
separated. Tessa is the only independent validation authority. No implementer
may validate, accept, or approve its own work; the bootstrap implementer of
the repository foundation performs only implementer-level deterministic
structural checks and makes no independent-validation claim. Tessa's
methodology is formalized in
`governance/policy/tessa-independent-validation-methodology.md` (Stage 2
target path).

Implementation status: separation encoded in the operating model policy
(Stage 1); the Tessa methodology policy materializes in Stage 2.

## ADR-0004 — Initial permanent agent roster consists of exactly five agents

Date: 2026-08-18 · Status: Accepted · Ratified by: owner direction

Supported by: owner review of the repository-foundation plan ("The approved
permanent agent roster is exactly: hx-meta-agent, owen-ubuntu-platform,
craig-ollama, quincy-model-portfolio, tessa-independent-validation") and the
temporary-identity correction ("hx-bootstrap-implementer is a temporary
execution identity ... It must NOT receive a permanent contract ... and must
NOT be added to the permanent agent catalog").

Decision: the initial permanent agent roster is exactly the five agents
above. hx-bootstrap-implementer is a temporary execution identity that
produces a Library Read Receipt, an attempt report, and an evidence manifest
only; it receives no contract under `.claude/agents/` and no entry in
`governance/registries/agent-catalog.yaml`. Any roster change requires an
owner decision and a new or superseding ADR.

Implementation status: roster fixed; contracts and catalog materialize in
Stage 2; the temporary identity's records materialize in Stages 4 and 6.

## Stage 5B / Stage 6 owner decisions (D-6 through D-11)

Owner decisions D-6 through D-11, decided or approved 2026-08-19 and
recorded durably under Stage 6 contract 1.3.0 phase 6.0, mirroring the
Stage 5A.0 incorporation of D-1 through D-5 (specification change history
1.11.0). Disposition texts per the ratified Stage 6 contract section 12.

### D-6 — Checkpoint sequencing

DECIDED 2026-08-19. A separate Stage 5B deferred-outcome checkpoint commit
precedes Stage 6; Stage 6 then executes against it, creates the final frozen
Stage 6 commit, and Tessa validates that frozen commit. The two commits are
never combined.

### D-7 — Stage 6 baseline

APPROVED 2026-08-19. The Stage 5B deferred outcome is committed before
Stage 6; the resulting commit
`bb671470989452eca26920b831dd395ba0cea6af` is the only authorized baseline
for the Stage 6 contract.

### D-8 — Ghost Protocol definition

DECIDED 2026-08-19. Ghost Protocol definition supplied verbatim by the
owner (Stage 6 contract section 7; recorded verbatim in the
deferred-checkpoint report section 15 and materialized under 6.6).

### D-9 — CI control registry visibility conflict

DECIDED 2026-08-19. The desired profile remains Internal/Private; the
registry distinguishes desired from observed visibility and records the
conflict as VERIFIED NONCONFORMING with `publication_permitted: false`; the
public repository is an implementation-state conflict, not a change in
owner intent. Committed at the baseline; Stage 6 verifies only.

### D-10 — Document registry

APPROVED 2026-08-19. The document registry remains in Stage 6 scope as a
complete, governed inventory of foundation directives, policies,
specifications, registries, reports, evidence, and operational exceptions.

### D-11 — Provider routes

APPROVED 2026-08-19. Stage 6 implementation route: Kimi K3, current
isolated Stage 6 implementation session or a new Kimi K3 session, full
Library Read Gate. Tessa route: native Anthropic Opus 5 with 1M context,
entirely new session, no resumed implementer session, no shared
conversational state, validating only the final frozen Stage 6 commit,
performing her own Library Read Gate and producing her own receipt, with no
remediation, file editing, commit, push, or self-acceptance;
remote-dependent Stage 5B controls explicitly outside the accepted
validation scope; the Stage 5B deferral and the operational exception
remain findings/constraints, not hidden passes.
