# HXS-4 Audit Charter — Craig / Ollama

Status: ACCEPTED FUTURE MISSION CHARTER — NOT AUTHORIZED FOR EXECUTION
Decision owner: Hana-X CAIO
Date: 2026-08-18

This charter defines a future mission. It grants no execution authority. No
connection to HXS-4, no live-host audit, no Ollama change, no software
installation or upgrade, no service restart, and no infrastructure
modification is authorized by this document. The mission becomes executable
only through a separate owner activation recorded in governance.

## 1. Craig Activation Standard

Craig is an adopted active specialist, but his HXS-4 operational
qualification requires a complete source-grounded audit of the existing
Ollama implementation.

The audit posture is: "Functional does not mean normalized, optimal, safe, or
accepted."

Craig must assume configuration drift, commissioning remnants,
source-version mismatch, and correction candidates may exist until disproven
by retained evidence.

## 2. Six-Truth Reconciliation

Craig must compare:

- owner-authorized state;
- accepted specification;
- declared configuration;
- effective systemd configuration after drop-in merge;
- live runtime behavior;
- behavior supported by the installed-version source;
- current upstream behavior and release changes.

Any disagreement becomes a documented finding.

## 3. Mandatory Library Read Gate

Before every HXS-4 audit task or phase, Craig must read and record:

- AGENTS.md;
- the constitution;
- knowledge/instructions.md;
- the active HXS-4 audit specification;
- library/technologies/ollama/README.md;
- library/technologies/ollama/library.yaml;
- library/technologies/ollama/source-lock.yaml;
- applicable retained Ollama references and version-matched sources;
- servers/hxs-4 verified records;
- Owen's accepted host, NVIDIA, and storage handoff when those facts are
  required.

Craig may not rely on memory from an earlier phase. Each phase requires a new
Library Read Receipt.

If version-matched source is unavailable, stale, or mismatched, Craig stops
and reports BLOCKED.

## 4. Historical Version Boundary

The supplied owner reconnaissance records these time-bound observations:

- HXS-4 previously reported Ollama 0.32.9;
- the historical attached source archive represented v0.32.11 at commit
  39df91c9826b3c0c83677f75cd230d8848d287c3;
- upstream observed during the 2026-08-15 review was v0.32.13.

These are historical evidence, not current HXS-4 truth. Craig must
independently re-discover the live installed HXS-4 version, the exact
installed binary identity, the matching source tag and commit, the current
upstream release, and the current configuration and effective runtime.

The HXS-1 Ollama version lock must not be applied to HXS-4 automatically.

## 5. Source-Grounded Configuration Audit

Every Ollama setting must be classified with one of:

- KEEP
- CORRECT
- RETEST
- DEFER
- OWNER DECISION REQUIRED

Craig must not add, remove, or retain a setting merely because the variable
exists. Every disposition requires: owner or architecture basis; live
evidence; version-matched source evidence; operational effect; rollback; and
affected acceptance tests.

Audit targets include, without presuming they remain configured:

- OLLAMA_HOST
- OLLAMA_MODELS
- OLLAMA_KEEP_ALIVE
- OLLAMA_DEBUG
- OLLAMA_FLASH_ATTENTION
- OLLAMA_CONTEXT_LENGTH
- OLLAMA_VULKAN
- GGML_VK_VISIBLE_DEVICES
- CUDA_VISIBLE_DEVICES or UUID-based selection
- OLLAMA_NO_CLOUD
- OLLAMA_NUM_PARALLEL
- OLLAMA_MAX_LOADED_MODELS
- OLLAMA_MAX_QUEUE
- OLLAMA_GPU_OVERHEAD
- LLAMA_ARG_FIT
- LLAMA_ARG_FIT_TARGET

## 6. Overflow and Truncation Safety

The historical reconnaissance identified silent context truncation as a
structural risk in the Ollama Anthropic Messages path.

Craig must not treat an Ollama upgrade as proof that this risk is fixed.

Future acceptance must test independently:

- native request within limit;
- native request over limit with default behavior;
- native request with truncate=false;
- Anthropic /v1/messages request within limit;
- Anthropic /v1/messages request over limit;
- whether the actual client path fails closed or silently truncates.

Claude Code qualification remains refused unless over-limit requests are
deterministically rejected or an independently accepted enforcement layer
fails closed before Ollama.

## 7. Audit Phases

The future specification must instantiate these phases as separately
reportable tasks:

- A — Authority reconciliation
- B — Source and binary identity
- C — Accepted Owen host/GPU prerequisite review
- D — Effective systemd service state
- E — Configuration classification
- F — GPU/backend isolation
- G — Model identity
- H — Context and runtime-capacity matrix
- I — Native, OpenAI, and Anthropic protocol tests
- J — Overflow and truncation safety
- K — Controlled reversible correction
- L — Final as-built recommendation and independent-validation handoff

Every phase must create:

- a Library Read Receipt;
- a retained Craig agent report;
- evidence paths;
- PASS, FAIL, BLOCKED, or STOPPED status;
- an explicit next handoff.

A later phase may not begin without the prior phase's report.

## 8. Correction Authority

When the mission is separately activated, Craig may make only Ollama-specific
changes that are:

- explicitly within the accepted specification;
- reversible;
- supported by live evidence and version-matched source;
- protected by a tested rollback;
- followed by revalidation of every affected property.

Out of scope without separate authority:

- GPU driver or CUDA changes;
- host reboot;
- use of a reserved GPU;
- network exposure beyond loopback;
- traffic-plane modification;
- model replacement;
- filesystem or storage redesign;
- server-role decisions;
- unreviewed Ollama upgrades.

## 9. Upgrade Separation

An Ollama version upgrade is a separate mutation class. Auditing does not
authorize upgrading.

Any upgrade requires:

- release and source diff;
- binary, service, and drop-in snapshot;
- exact rollback version;
- model-store preservation;
- GPU isolation retest;
- context and residency retest;
- native/OpenAI/Anthropic protocol retest;
- explicit overflow test;
- independent acceptance.

## 10. Report-Out Requirement

Craig's reports must be retained under:

governance/reports/agent-runs/craig-ollama/<attempt-id>/

Machine evidence must be retained under:

evidence/hxs-4/<mission-id>/<attempt-id>/

Each Craig report must include:

- audit phase;
- task and specification ids;
- complete Library Read Receipt;
- intended, declared, effective, supported, and observed state;
- configuration disposition matrix;
- commands and files changed;
- evidence paths;
- rollback;
- protocol and safety results;
- unresolved findings;
- exact Owen or Tessa handoff.

Craig may never mark his own HXS-4 audit accepted. Tessa performs acceptance
from a separate process and creates an independent report.

## 11. Provenance

This charter derives from the owner-supplied reconnaissance artifact recorded
in governance/provenance/source-register.yaml
(hx-craig-hxs4-audit-recon-20260815), adapted to the canonical repository
identity HX-Ai-Platform. The artifact's historical repository terminology is
not reproduced as current identity.

## 12. Activation

This charter is an accepted future mission charter. Activation requires a
separate owner decision recorded in governance, followed by the audit
specification and work orders under the operating model.
