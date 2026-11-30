# 2026-11-30 — Add Software Factory commissioning

## Status

Proposed in a feature branch for review.

## Intent

Consolidate the Software Factory initiative into A*A rather than duplicate
planning, implementation, verification and orchestration in another platform.

## What changed

Added the opt-in factory-setup skill, commissioning contract, runtime and
templates, thin command and routing rule, and platform documentation. The
configuration is product-owned under .factory/ and references existing docs.
Owner approval is required before generating or updating governing artefacts.

## Design notes

AOA conventions guide the onboarding. Use .agents/ rather than historical
.cursor/ paths. AIA, AVA, AEDA and AJA retain their responsibilities. The
factory is an operating layer over these tools, not a replacement orchestrator.
No new specialist agents, runner, dependencies or always-on rules.

## Risks and follow-up

Host installation and behavioural conformance are not demonstrated yet.
Manual config validation is not technical enforcement. Commission MyCursor
with its owner, then implement deterministic validation and factory-run.
Cross-host distribution remains separate. No actual product has been
commissioned by adding the skill.

## Related memory

- [Platform tooling](../../areas/platform-tooling.md)
