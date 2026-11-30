# 2026-11-30 — Software Factory over A*A

## Status

Accepted direction; implementation subject to review.

## Context and decision

The owner agreed to consolidate Software Factory into the existing A*A
platform rather than create parallel engineering capabilities.

Software Factory commissions and applies product-specific engineering
contracts. A*A owns reusable capabilities; AEDA remains the department
orchestrator for work that warrants it. Keep the shared plugin payload
separate from generated .factory/ configuration. Start with setup and
dogfood before adding an execution engine or service.

## Consequences

Preserve existing commands and doctrine. Avoid loading full department
context for small tasks. Reuse existing specifications and checks. New
commissioning output requires explicit owner approval; later runtime work
must not relax the approved baseline. Keep the stable governing version
separate from the version being changed during dogfooding.

## Related memory

- [Platform tooling](../areas/platform-tooling.md)
- [Commissioning change](../changes/2026-11/2026-11-30-add-software-factory-setup.md)
