# quincy-model-portfolio — Agent Reports

Retained report directory for `quincy-model-portfolio` (Quincy): the model
portfolio — registry of approved models, identities, versions, sizes,
quantization, pull policies, and verification hashes. Operates only within
work orders from hx-meta-agent.

Attempt directories follow the contract in `../README.md`. Each attempt
carries `report.md`, `manifest.yaml`, and — where the task's Library Read Gate
completed — `library-read-receipt.yaml`.

Governed-empty until the agent's first reported attempt. No report is
acceptance evidence without an explicit status; Tessa independent validation
is never claimed by this agent (HX-SD-005).
