# platform/_shared/bash — Reviewed Executable Scripts

This directory holds reviewed, executable Bash scripts and reusable shell
implementation components for the HX desired-state plane.

## Governance

1. Every script is governed by an owner-approved specification, tests,
   evidence, and rollback requirements.
2. Scripts must be idempotent and secret-safe; no credentials or
   host-specific secrets may appear here.
3. No Ansible content (HX-SD-002).
4. This directory intentionally contains no scripts yet: no implementation
   script exists until a specification authorizes one.
