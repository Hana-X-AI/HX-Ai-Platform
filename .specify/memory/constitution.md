# HX-Ai-Platform Constitution

## Identity

The repository identity is HX-Ai-Platform. The former repository identity is
obsolete and must never reappear.

## Operating Model

Owner intent → hx-meta-agent → Owen (Ubuntu, NVIDIA, storage) → Craig (Ollama
runtime) → Quincy (model portfolio) → retained evidence handoff → Tessa
(independent validation) → owner / governance decision.

## Universal Controls

1. Library Read Gate: No library review → no execution. Every agent,
   subagent, temporary agent, and provider process must independently read
   the applicable library knowledge before every task and record its own
   Library Read Receipt. Prior memory is not evidence of a current review.
2. Report-Out: every task terminates in a retained report with PASS, FAIL,
   BLOCKED, or STOPPED status. No report, no handoff, no acceptance.
3. Separation: implementation and independent validation are separated. No
   agent validates or accepts its own work. Implementer verification is never
   independent validation.

## Governance

The repository proceeds in owner-approved stages; each stage requires
explicit owner approval before execution. Latest explicit owner direction
governs. No commits, pushes, or merges without explicit owner direction.
Durable decisions are recorded as ADRs or standing directives; knowledge is
superseded, never deleted.

## Host Boundaries

hxs-cp is the control-plane host and hosts this repository. HXS-1 through
HXS-4 are declared members of the HX infrastructure scope; their deployment
and configuration states are UNVERIFIED, and no conclusion is made until live
verification. Historical observations remain historical. Desired state has
not been approved or applied through this repository.
