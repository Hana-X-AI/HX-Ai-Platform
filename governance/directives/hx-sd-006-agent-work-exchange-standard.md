---
id: HX-SD-006
title: Agent Work Exchange Standard
status: ACCEPTED — OWNER DIRECTIVE
decision_owner: Hana-X CAIO
activation_state: Design accepted; implementation pending
date: 2026-08-18
---

# HX-SD-006 — Agent Work Exchange Standard

GitHub is the governed HX agent work-order and review exchange. hxs-cp is the
local execution authority. HX agents shall execute immutable, hashed task
snapshots against the governed local library and shall return retained
reports and evidence. External collaboration systems, including Google Drive,
may provide approved source material but do not replace the repository
library, execution gate, evidence record, or owner authority.

## Encoded Controls

1. Explicit human approval is required for every task snapshot execution.
2. Approval-actor verification: the actor granting approval is recorded and
   verifiable.
3. Immutable task snapshots carry SHA-256 identity.
4. The design mandates provider-neutral Kimi and DeepSeek launchers for
   task execution.
5. The universal per-agent Library Read Gate applies, with an individual
   receipt per agent per task.
6. Retained reports and evidence are required for every outcome.
7. No secrets in tasks, logs, reports, evidence, or Git.
8. No automatic execution from GitHub issue creation.
9. No inferred commit, push, merge, deployment, host-contact, or stage authority.
10. Tessa validation is separate and non-mutating.
11. Google Drive serves as source intake and human collaboration only.
12. Relay design accepted but implementation and operational acceptance
    pending.
