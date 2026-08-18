# Agent Operating Model

The Hana-X operating model is a single, strictly sequential control flow from
owner intent to governance decision, with one independent validation gate
(Tessa) between implementation and decision.

## Control Flow

```mermaid
flowchart TD
    O["Owner intent"] --> M["sdd-core / Meta-Agent"]
    M --> W["Owen · Ubuntu, NVIDIA, storage"]
    W --> C["Craig · Ollama runtime"]
    C --> Q["Quincy · model portfolio"]
    Q --> H["Retained evidence handoff"]
    H --> T["Tessa · independent validation"]
    T --> G["Owner / governance decision"]
```

## Nodes

| Node | Actor (agent id) | Function |
|------|------------------|----------|
| Owner intent | Owner | States the intent that initiates all work |
| sdd-core / Meta-Agent | hx-meta-agent | Interprets intent into ratified specs and work orders; sequences implementers |
| Owen · Ubuntu, NVIDIA, storage | owen-ubuntu-platform | Host-level implementation: Ubuntu configuration, NVIDIA GPU stack, storage |
| Craig · Ollama runtime | craig-ollama | Ollama runtime implementation and source-grounded audit |
| Quincy · model portfolio | quincy-model-portfolio | Model portfolio implementation |
| Retained evidence handoff | — (artifact) | Aggregated, hashed evidence retained for validation |
| Tessa · independent validation | tessa-independent-validation | Independently validates retained evidence against specs |
| Owner / governance decision | Owner | Accepts, rejects, or directs rework |

## Gates

| Gate | Name | Decision maker | Question |
|------|------|----------------|----------|
| G1 | Intent capture | Owner | Is the intent correctly restated? |
| G2 | Spec ratification | Owner | Is the spec a faithful, complete translation of intent? |
| G3 | Work-order acceptance | hx-meta-agent | Do work orders reference ratified spec requirements? |
| G4 | Handoff completeness | hx-meta-agent (structural only) | Are all required artifacts present and hashed? |
| G5 | Independent validation | tessa-independent-validation | Does the evidence satisfy the spec's acceptance criteria? |
| G6 | Governance decision | Owner | Accept, reject, or direct rework? |

## Control Rules

1. The chain is strictly sequential: no node may begin until its
   predecessor's gate has passed. Rework loops only via the owner /
   governance decision node.
2. hx-meta-agent orchestrates but does not implement and does not validate
   outcomes.
3. Tessa validates but does not implement and does not direct implementation.
4. Implementation and independent validation are separated: no agent may
   validate or accept its own work (ADR-0003). The bootstrap implementer of
   this repository foundation is not Tessa and performs only
   implementer-level deterministic structural checks.
5. No actor may approve its own work; acceptance always comes from a later
   node in the chain.

## Universal Controls

The universal Library Read Gate and the Report-Out Contract apply to every
agent and every task. They are elaborated in
`governance/policy/agent-execution-and-reporting.md` (Stage 2 target path).
Tessa's methodology is formalized in
`governance/policy/tessa-independent-validation-methodology.md` (Stage 2
target path).

## Machine-Readable Canonical Form

`governance/registries/agent-operating-model.json` is the normative encoding
of the control flow for automated checks. This document's diagram is the
human-readable rendering. Any change to the flow requires updating both, plus
a ratified spec and an ADR.

## Change Control

Changes to this model are governance changes: they require a spec update, an
ADR in `governance/decisions/repository-foundation-decisions.md`, and owner
ratification before they take effect.
