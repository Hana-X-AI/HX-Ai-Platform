# Repository Identity

## Canonical Identity

- Repository name: **HX-Ai-Platform**
- Identity family: Hana-X agentic AI engineering infrastructure
- Canonical clone target: Hana-X-AI/HX-Ai-Platform
- Control-plane host: `hxs-cp`
- Expected operator: `hxsa`

## Purpose

HX-Ai-Platform is the single source of truth for Hana-X: owner intent and
specifications, governance and decisions, agent contracts, the approved
technology library, host boundaries, knowledge routing, retained evidence,
and validation. It is specification-driven: implementation starts from
ratified specs and work orders, and evidence is retained for independent
validation.

## Identity Governance

1. The identity of this repository is fixed as **HX-Ai-Platform**.
2. The former repository identity is obsolete. Its literal string is
   deliberately not embedded anywhere in this repository — including this
   document — so it cannot be reintroduced by copy-paste. Deterministic
   validation fails if the former identity string appears in repository
   content.
3. Renaming or re-identifying this repository requires an owner decision
   recorded as an ADR, ratified before any change is applied.
4. Hosts, operators, and agent names referenced in governance documents must
   match this repository's records; mismatches are treated as identity drift
   and must be corrected before validation can pass.

## Permanent Agent Roster

The initial permanent agent roster consists of exactly five agents
(ADR-0004):

- hx-meta-agent
- owen-ubuntu-platform
- craig-ollama
- quincy-model-portfolio
- tessa-independent-validation

Contracts live under `.claude/agents/`; the catalog lives at
`governance/registries/agent-catalog.yaml` (Stage 2).

## Canonical Architecture

The approved top-level planes are fixed by ADR-0002; the authoritative
detailed tree is maintained in `specs/repository-foundation/spec.md`.
Top-level directory names that must never exist: docs, agents, templates,
validation.

## Current Identity State

| Property | Value | Status |
|----------|-------|--------|
| Repository identity | HX-Ai-Platform | Canonical |
| Host | hxs-cp | Verified at bootstrap |
| Operator | hxsa | Verified at bootstrap |
| Foundation status | Stage 1 of 6 in progress | Per specs/repository-foundation/spec.md |
