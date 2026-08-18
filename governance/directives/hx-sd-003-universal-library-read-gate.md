---
id: HX-SD-003
title: Universal Library Read Gate
status: ACCEPTED — OWNER DIRECTIVE
decision_owner: Hana-X CAIO
date: 2026-08-18
---

# HX-SD-003 — Universal Library Read Gate

Every agent must independently pass the Library Read Gate before every task.

No library review → no execution. One agent's receipt cannot satisfy another
agent's gate.

Policy: governance/policy/agent-execution-and-reporting.md

Scope: every HX agent, subagent, temporary agent, and provider process.
