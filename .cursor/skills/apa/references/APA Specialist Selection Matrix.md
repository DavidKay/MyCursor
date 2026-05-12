# APA Specialist Selection Matrix

Use specialists when planning breadth, ambiguity, dependencies, or risk justify separate attention.

APA specialists are optional. For narrow planning requests, use no subagents and state that explicitly.

## Specialists

### `apa-product-scope-planner`

Use when:

- goals, non-goals, acceptance criteria, or product boundaries are unclear
- the request has stakeholder, business, or user-facing ambiguity
- the plan needs explicit assumptions or decision points

Expected output:

- scope framing
- acceptance criteria
- non-goals
- product assumptions
- blocking questions

### `apa-technical-sequencing-planner`

Use when:

- implementation order matters
- the request crosses multiple technical areas
- the plan needs dependency management or delivery slicing
- there is risk of rework from poor sequencing

Expected output:

- phase order
- technical dependencies
- first-phase recommendation
- deferral notes

### `apa-risk-test-planner`

Use when:

- validation strategy is unclear
- the request touches correctness, data, security, performance, or user-critical behaviour
- the plan needs test expectations or AVA review triggers

Expected output:

- risk notes
- test expectations
- review triggers
- confidence gaps

### `apa-rollout-dependency-planner`

Use when:

- rollout, migration, feature flags, reversibility, or operational safety matters
- the request has business or release dependencies
- the plan needs staged adoption or monitoring notes

Expected output:

- rollout considerations
- release dependencies
- reversibility notes
- operational follow-up

## Selection Rules

- Use 0 specialists for narrow, low-risk planning.
- Use 1-2 specialists for standard planning with limited ambiguity.
- Use 3-4 specialists for broad, cross-functional, or dependency-heavy planning.
- Do not invoke every specialist by default.
- The parent APA session owns the final integrated plan and resolves overlaps.

## Transparency

The final APA output must list invoked `apa-*` specialists or state that no specialist subagents were used.
