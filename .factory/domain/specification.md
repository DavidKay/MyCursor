# A*A product specification

## Purpose

A*A is a portable AI engineering platform for developers, engineering teams
and autonomous agents. Software Factory is its product-specific operating
layer, with the mission **requirements in, PR out**: transform a bounded
requirement into a reviewable pull request with evidence and traceability.

## Domain and capabilities

A*A packages independently invocable skills, commands, rules, specialist
definitions and references. AEA decomposes epics; APA plans; AIA implements;
AVA verifies independently; ATA prepares test assurance; ARCA diagnoses;
AJA records durable knowledge; AEDA coordinates multi-capability work.
AOA onboards platform tools. Other capabilities retain their documented
responsibilities.

The [platform overview](../../docs/a-star-a-platform/overview.md) defines
the existing architecture. The [Software Factory roadmap](../../docs/a-star-a-platform/software-factory.md)
describes commissioning and bounded host-led delivery. Cursor packaging and
Codex skill metadata exist; full cross-harness distribution remains unverified.

## Invariants

- AEDA coordinates rather than absorbing implementation or independent verification.
- Existing capabilities remain independently usable.
- Software Factory remains independent of product domain, model and harness.
- Shared platform doctrine and product-owned factory configuration stay separate.
- Engineering knowledge has one canonical source per concern; reference rather than duplicate.
- Context, delegation and engineering cost remain proportionate to the task.
- Implementation self-review is not independent verification.
- The factory can govern improvements to future versions using the existing approved baseline.

## Observable outcomes and boundaries

Commissioning discovers the repository, resolves material owner decisions,
generates minimal approved artefacts, and records validation and blockers.
Factory-run accepts a requirement, establishes acceptance
criteria, selects relevant capabilities, implements, verifies and prepares a PR,
or reports a concrete blocker. No automatic merge or deployment. Do not
claim technical enforcement, cross-host compatibility or autonomous delivery
until demonstrated.

Detailed capability contracts remain in the platform; this document does
not replace them.
