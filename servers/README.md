# Servers — Authoritative Per-Server Record Plane

servers/ is the authoritative per-server record plane of HX-Ai-Platform. It
contains verified inventory, intended role, approved assignments, discovery
results, configuration records, and links to retained evidence.

It answers: "What is this server assigned to do, and what has been verified?"

## Fact Separation

Every record must keep five classes of fact strictly separated:

1. Desired state — what an approved specification says should be applied
   (lives in platform/, referenced here).
2. Declared state — what is declared by owner decision or registry (for
   example: a host is declared a member of the HX infrastructure scope).
3. Observed evidence — what retained, verifiable evidence supports, linked by
   repository-relative path.
4. Historical material — observations from the past, labeled historical and
   never presented as current truth.
5. Unknown / unverified — anything else, recorded as null, pending, or
   explicitly unverified.

Records must never fabricate state. A record without evidence makes no
claim. Acceptance checks reject fabricated positive claims and fabricated
negative claims equally.

## Rules

1. No Ansible content in this plane (HX-SD-002).
2. No credentials or host-specific secrets may appear in this plane.
3. Records change only through evidence-backed, owner-approved updates.

## Layout

- hxs-cp/ — control-plane record
- hxs-1/, hxs-2/, hxs-3/, hxs-4/ — declared-host records; states unverified
