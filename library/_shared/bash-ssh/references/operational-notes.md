# Operational Notes — Bash/SSH Orchestration Baseline

Locally authored guidance (HX-SD-002). Upstream sources are cited by source
ID; all are metadata-only in this library.

## Baseline rules

- Native Bash/SSH is the HX orchestration baseline (HX-SD-002).
- Ansible is prohibited in all HX orchestration and implementation planes,
  including platform/ and servers/.
- Orchestration tooling lives in the platform/ plane; servers/ is the
  authoritative record plane. No fabricated as-built state.

## Bash practice

- Consult `bash-ssh.gnu-bash-manual` for language reference; this library
  does not restate the manual.
- HX Bash tooling conventions: strict mode where appropriate (`set -u`,
  explicit error handling), `[[ ]]` tests in Bash (not POSIX `[ ]` where
  Bash-specific), quoted expansions, no secrets in command lines, logs, or
  transcripts.
- Deterministic, evidence-grade scripts: label outputs, record exit codes,
  use absolute paths in governed execution.
- Scripts are bounded and reversible; mutation requires authorization and
  must record before/after evidence.

## SSH practice

- Consult `bash-ssh.openssh-man-pages` (man.openbsd.org) for ssh, sshd,
  ssh_config, and sshd_config references; this library does not restate the
  man pages.
- Non-interactive automation: BatchMode for automation paths, explicit
  identity and host-key verification choices recorded per operation, no
  interactive prompts in governed automation.
- Credentials and keys are never stored in the repository, in reports, or
  in evidence; they are never echoed or logged.
- Contacting HXS-1 through HXS-4 is prohibited work for library
  maintenance and for Stage 3 execution generally.

## HX boundary

- Host configuration work is owned by Owen (owen-ubuntu-platform);
  runtime work by Craig (craig-ollama); model work by Quincy
  (quincy-model-portfolio) — each under hx-meta-agent work orders.
- No host state, no deployment status, no operational claims are made in
  this library.
