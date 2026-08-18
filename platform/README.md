# Platform — Desired-State Implementation Plane

platform/ is the desired-state implementation plane of HX-Ai-Platform. It
contains reusable native Bash/SSH tooling, configuration, installation logic,
validation helpers, and host-targeted implementation assets.

It answers: "What should HX apply, and how?"

## Rules

1. Native Bash/SSH is the HX orchestration baseline (HX-SD-002); Ansible is prohibited. This plane contains no Ansible content.
2. This plane describes desired state and implementation assets only. It
   contains no fabricated as-built claims about any host.
3. No credentials or host-specific secrets may appear in this plane.
4. Scripts under platform/_shared/bash/ are reviewed executable components,
   governed by specifications, tests, evidence, and rollback requirements.
5. Per-host directories materialize desired-state content only when an
   owner-approved specification exists for that host.

## Layout

- _shared/bash/ — reviewed reusable shell implementation components
- hxs-cp/ — control-plane host desired state (repository host)
- hxs-1/, hxs-2/, hxs-3/, hxs-4/ — declared compute hosts; no desired state
  approved or materialized for them yet
