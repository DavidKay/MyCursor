# 2026-11-30 — Dogfood the Software Factory on MyCursor

## Requirement and scope

SF-005 uses the merged factory-run skill to explain how to save runner
evidence in Windows PowerShell 5.1. Acceptance is a documented UTF-8
pipeline that the existing verifier accepts. This run changes the guide
and AJA memory. Infrastructure remains paused.

## Run context and stages

The governing contract and trusted platform both use `601ea407`. The
primary Codex agent used the factory-run entry point and runtime, ACEA,
the applicable commissioned domain, policy and verification documents,
and the runner guide. It reused the previously read AIA and AJA doctrine
after checking the pinned versions. AIA handled the narrow documentation
change and AJA recorded the evaluation. The production contract requires
one independent read-only reviewer. No department orchestration, planning
delegation or implementation specialists were needed.

The run validated the approved configuration, reproduced the shell issue,
edited and journalled the guide, then checked the committed candidate
against the pinned contract before independent review and PR delivery.
Final commit evidence, review, remediation count and usage checkpoints
belong in the PR record.

## Observed friction

The baseline runner passed, but PowerShell 5.1's default redirect produced
UTF-16LE and the UTF-8 verifier rejected it. The check also needed an
explicit trusted Python with PyYAML available outside the user site. The
Windows test used a disposable environment populated from the existing
local copy. Separate baseline and candidate checkouts kept the trust
boundary clear. The small change needed no runner changes.

## Related memory

- [Platform tooling](../../areas/platform-tooling.md)
- [Factory-run skill](2026-11-30-add-factory-run-skill.md)
