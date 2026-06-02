# ATA TAP Structure

The **TAP (Test Assurance Pack)** is ATA's primary artifact.

It must onboard human engineers smoothly, then provide progressive disclosure into risk, coverage, and observability detail.

**Read first:** [ATA Human Reader Guide.md](ATA%20Human%20Reader%20Guide.md)

Markdown is the source of truth. HTML/static-site rendering may be generated later by external tooling, but ATA v1 should not hand-author HTML.

## Recommended Directory Layout

```text
docs/test-assurance/<delivery-id-or-short-slug>/
  index.md                      # Human front door — two paths (test today / full context)
  00-why-and-intent.md          # REQUIRED — problem, intent, success, exclusions (plain English)
  00-how-it-works.md            # REQUIRED — mental model, flow, happy path, not-this
  01-delivery-context.md        # Evidence, scope, implementation summary, key files
  02-business-capabilities.md   # Capabilities, journeys, expected behaviour, review prompts
  03-risk-map.md
  04-coverage-matrix.md         # Reference index — not the front door
  05-test-charters/
    p0-critical.md
    p1-important.md
    p2-regression.md            # optional
    exploratory.md
  06-technical-observability/
    api-endpoints.md
    network-messages.md         # optional
    disk-outputs.md             # optional
    data-state-effects.md       # optional
    logs-metrics-telemetry.md
  07-automation-candidates.md
  08-residual-risk.md
  09-tester-review-notes.md
  10-pack-metadata.md           # Evidence, AVA summary, confidence, A*A handoffs (agent/audit)
```

Use this layout as the default. If the project already has a test assurance convention, follow it. Otherwise propose `docs/test-assurance/<delivery-id-or-short-slug>/` and ask approval before creating the directory.

For small changes, see **Minimal TAP** in the Human Reader Guide.

## Navigation Principles

### Path A — Testing today (~15 min)

`index.md` must link this path prominently:

1. [Why and intent](00-why-and-intent.md)
2. [How it works](00-how-it-works.md)
3. [P0 charter](05-test-charters/p0-critical.md)
4. Definition of done (in why/intent or index)

### Path B — Full context (~30–60 min)

1. Why → How → Delivery context → Expected behaviour
2. Charters (P0 → P1 → exploratory)
3. Observability → Residual risk → Coverage matrix

### Deep reference

Risk map, automation candidates, tester review notes, pack metadata.

## File Responsibilities

### `index.md`

Human front door. Must include:

- One-sentence **why** (not “what changed” in jargon)
- **Path A — Testing today** with links
- **Definition of done** for this release
- **Path B — Full context** with links
- Compact **reference index** (all files, one list)
- Link to [Pack metadata](10-pack-metadata.md) at the bottom only

Do **not** put evidence reviewed, coverage confidence, or A*A handoffs in the top half of `index.md`.

### `00-why-and-intent.md`

See Human Reader Guide for required sections: problem, intent, success for testing, what this is not, who consumes it.

Write for engineers without delivery thread context. Defer ADO/PR links until after the narrative.

### `00-how-it-works.md`

See Human Reader Guide: plain summary, flow diagram, happy path, annotated example, not-this, glossary.

### `01-delivery-context.md`

Capture:

- story, PR, release slice, or change id (after narrative files exist)
- implementation summary (may use technical names)
- AVA verification summary or equivalent
- scope inclusions and exclusions
- changed files or components at a high level

### `02-business-capabilities.md`

Capture:

- capabilities touched
- affected user journeys
- roles, permissions, states, and decisions
- **expected behaviour** rules and outcomes
- tester review prompts for domain boundaries

If capability context is missing, state that inferred capabilities are provisional.

### `03-risk-map.md` through `09-tester-review-notes.md`

Unchanged in purpose from prior ATA v1. See prior sections in this file's history for charter template and observability guidance.

### `10-pack-metadata.md`

Agent and audit metadata:

- evidence reviewed and provenance
- coverage confidence and why
- capability context status
- AVA / verification pointers
- A*A handoffs
- ATA pack version or refinement notes

## Test Charter Template

```markdown
# Test Charter: [Capability / Risk Area]

## Purpose

[What this charter validates — plain language.]

## Business Risk

[What could go wrong for users, operations, or support.]

## Primary Behaviours

- [Behaviour]

## Setup And Data

- [Environment, modules, accounts, flags.]

## Suggested Scenarios

Each scenario must be **runnable** for MVP scope, or cite an existing automated test with command.

1. [Scenario — steps, expected, observable evidence]

## Tester Review Prompts

- [Prompt]

## Residual Risk

- [Risk or None identified]
```

## Sizing Guidance

Prefer more small, linked files over one huge document.

**Standard TAP** (default for feature delivery): includes `00-*`, `index` with two paths, charters, observability, metadata.

**Minimal TAP** (trivial changes only): `index.md` with inline why/how + optional `08-residual-risk.md`; document exception in metadata.

## Human Readability Validation

Before finishing, run the checklist in [ATA Human Reader Guide.md](ATA%20Human%20Reader%20Guide.md) section 8.
