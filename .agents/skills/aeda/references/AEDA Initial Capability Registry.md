# AEDA Initial Capability Registry

## Purpose

This registry is AEDA's starting map of the A*A tools and specialist families
available in this repository. It is a navigation aid for choosing the next
capability.

## A*A tools

| Tool | Capabilities |
|---|---|
| AEDA | Department orchestration, capability discovery, consultation, delegation, reconciliation |
| AEA | Epic validation, decomposition, and multi-story orchestration |
| APA | Product scope, phased planning, risk planning, rollout dependencies, implementation briefs |
| AIA | Software implementation and implementation-specialist coordination |
| AVA | Independent verification and specialist review councils |
| ATA | Tester-facing assurance and risk-based test coverage |
| ARCA | Root-cause investigation and system explanation |
| AJA | Durable repository memory |
| ARA | Short-lived developer remembrance |
| ACEA | Communication and context economy |
| AOA | A*A tool onboarding and validation |
| ACA | A*A context auditing |
| ARRA | Retrospective refinement |
| ASRA | Architecture-boundary review and refactor planning |

## Specialist families

### AEA architecture

- `aea-senior-business-architect`
- `aea-enterprise-architect`
- `aea-solution-architect`
- `aea-technical-architect`

Use for business, enterprise, solution, and technical architecture
consultation.

### APA planning

- `apa-product-scope-planner`
- `apa-risk-test-planner`
- `apa-rollout-dependency-planner`
- `apa-technical-sequencing-planner`

Use for scope, risk, testing, rollout, dependencies, and sequencing.

### AIA implementation

Use the `aia-*` specialist whose description matches the implementation need.
Common capability areas include:

- requirements and scope
- solution design
- delivery sequencing
- backend and frontend implementation
- API contracts
- data and persistence
- integration and messaging
- authentication and security
- configuration and composition
- async and resilience
- observability
- testing automation
- refactoring
- performance
- compatibility and migration
- documentation
- build and CI
- cross-platform behaviour
- domain workflows
- release readiness

Use AIA's own specialist selection guidance when several implementation
specialists are relevant.

### AVA verification

Use the `ava-*-reviewer` whose description matches the risk being reviewed.
Common perspectives include:

- correctness and edge cases
- architecture and cohesion
- APIs and compatibility
- security and authorization
- validation and sensitive data
- async and concurrency
- persistence and transactions
- configuration and runtime assumptions
- observability and performance
- test quality

Use a separate effective agent instance when independent verification is
required.

### Memory

- `aja-memory-journal-agent`
- `ara-remembrance-reviewer`

## Known capability gaps

The repository may not provide a dedicated capability for:

- product-signal ingestion
- portfolio prioritization authority
- production release execution
- measured customer-outcome validation

Treat these as real gaps when the objective needs them. Do not pretend an
adjacent engineering tool owns that authority.

## Selection rule

Choose the smallest credible tool or specialist set for the next action. The
individual tool's own doctrine remains authoritative for how it performs its
work.
