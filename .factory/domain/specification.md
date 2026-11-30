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
distinguishes available commissioning from planned delivery automation.
The current distribution is Cursor-oriented; Claude Code and Codex are
target harnesses, not verified distribution channels.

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
Future factory operation should accept a requirement, establish acceptance
criteria, select relevant capabilities, implement, verify and prepare a PR,
or report a concrete blocker. No automatic merge or deployment. Do not
claim technical enforcement, cross-host compatibility or autonomous delivery
until demonstrated.

Detailed capability contracts remain in the platform; this document does
not replace them.
