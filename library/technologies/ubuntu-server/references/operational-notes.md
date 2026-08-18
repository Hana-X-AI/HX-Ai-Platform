# Operational Notes — Ubuntu Server

Locally authored guidance. Upstream sources are cited by source ID; all are
metadata-only in this library.

## Which official page answers what

- Server documentation root: `ubuntu-server.docs-root`.
- Installation guide: `ubuntu-server.install-guide`.
- Release and LTS lifecycle windows: `ubuntu-server.release-cycle`
  (temporal status: rolling — re-check before lifecycle decisions).
- Package management guide: `ubuntu-server.package-management`.

## Lifecycle practice

- Treat LTS support windows as rolling upstream information: always consult
  `ubuntu-server.release-cycle` at decision time rather than hardcoding
  support dates in HX records.
- Do not copy lifecycle tables into this repository; cite the source.

## Package management practice

- Standard apt workflow: `apt update`, `apt upgrade`, `apt install`,
  `apt-cache search`; consult `ubuntu-server.package-management` for the
  authoritative guide.
- Package installation on HX hosts is governed work: installing or upgrading
  software requires owner direction and never happens as a side effect of
  library maintenance.

## Acquisition notes

- ubuntu.com pages are served to unauthenticated retrieval as
  client-rendered document shells in places; this does not affect metadata
  status, but means retained copies would be useless as reference content.
- Per contract A4, Ubuntu content is retained only after license and
  attribution requirements are affirmatively verified; that verification
  was not achieved during Stage 3 acquisition, so all four sources are
  metadata-only. Re-verification is a future governed acquisition step, not
  a Stage 3 obligation.

## HX boundary

- Ubuntu host configuration is owned by Owen (owen-ubuntu-platform) under
  hx-meta-agent work orders.
- No host state, installed versions, or deployment status is asserted in
  this library. Desired state for HX hosts has not been approved or applied
  through this repository.
