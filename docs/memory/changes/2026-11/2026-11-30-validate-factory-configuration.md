# 2026-11-30 — Validate Software Factory configuration

## Intent and affected area

SF-002 adds a repeatable configuration check for any target repository.
The A*A platform validator continues checking the shared package.

## What changed

`scripts/validate_factory.py` loads the target's `.factory/factory.yaml` with
PyYAML, validates the contract fields and authority rules, and resolves configured
paths within the target repository. CLI tests cover valid and invalid YAML,
containment, authority, policy warnings and the command-execution boundary.

## Limits and follow-up

Exit zero means the configuration is structurally valid, including drafts.
Warnings flag missing verification decisions. Human evidence establishes
approval, exceptions, and readiness. SF-003 will address execution and
revision-bound evidence.

## Related memory

- [Platform tooling](../../areas/platform-tooling.md)
- [Commissioning](2026-11-30-commission-my-cursor-factory.md)
