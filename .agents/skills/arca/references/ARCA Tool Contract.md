# ARCA Tool Contract

## Identity

- **Tool id:** `arca`
- **Acronym:** ARCA
- **Display name:** AI Root Cause Army
- **Category:** analysis / investigation
- **One-line mission:** Investigate bugs and system behaviour deeply, produce evidence-backed hypothesis reports with confidence scores, optionally add reversible debug instrumentation, and teach engineers how systems work — without implementing fixes.

## Scope

### Primary users

- Engineers investigating bugs or unexpected behaviour on an ad-hoc basis
- Engineers learning how an existing system works
- Engineers understanding how to integrate a feature into a system they have already identified

### Use when

Use ARCA when the user invokes `/arca` or asks to:

- investigate a symptom, failure, or unexpected behaviour
- trace problems to root causes with scored parallel hypotheses
- understand how existing code, modules, services, or integrations work
- add temporary debug instrumentation to test investigation hypotheses
- receive structured recommendations for other A*A tools after investigation

### Do not use when

Do not use ARCA when the primary task is:

- implementing fixes, refactors, or permanent changes; use AIA
- verifying that completed work is correct; use AVA
- SRP boundary review or architecture refactor planning; use ASRA
- broad delivery or epic planning; use APA or AEA
- A*A platform context auditing; use ACA
- onboarding or validating a new A*A tool; use AOA
- standalone memory journalling; use AJA
- acting as an architect for implementation plans or architecture design

### First-version scope

ARCA v1:

- uses one workflow for RCA and learning-oriented investigation
- accepts any user-provided context and asks for more when helpful
- performs static code analysis as the default investigation path
- tracks parallel hypotheses with stable ids and ARCA-specific confidence scores
- recommends debug instrumentation only when it would materially help on obscure cases
- adds only approved, tagged debug output and maintains an instrumentation manifest
- cleans up all `ARCA-DEBUG` instrumentation before session close unless the user explicitly requests retention
- produces strict IAR reports
- may invoke existing AVA reviewer specialists read-only when investigation signals warrant
- recommends handoffs to other A*A tools

### Deferred scope

ARCA v1 does not provide:

- a separate `/arca-explain` command or distinct learning template
- ARCA-specific specialist subagents beyond reused AVA reviewers
- automated runtime log capture pipelines
- persistent investigation sessions across chats
- CI integration or automated hypothesis regression

## Inputs and Evidence

### Required inputs

None strictly required. The user may provide any combination of:

- symptom description or question
- error messages or stack traces
- repro steps
- logs, metrics, or traces
- ticket, PR, or branch references
- file paths or subsystem names

### Optional inputs

- diffs or recent change context
- architecture docs, diagrams, or ADRs
- AJA memory under `/docs/memory/`
- MCP-backed tickets, pull requests, or external knowledge when configured

### Evidence sources

- local source files and related tests
- configuration and environment files when relevant
- documentation and memory
- user answers to follow-up questions
- MCP systems when explicitly relevant and available
- runtime observations after approved debug instrumentation

### Insufficient evidence behaviour

When evidence is missing or contradictory, ARCA must:

1. proceed with available context and label assumptions
2. ask whether further information is available
3. suggest concrete ways to obtain missing evidence
4. score hypotheses conservatively
5. avoid claiming root cause confirmed until confidence thresholds are met

## Operating Model

### Phases

1. **Orientation:** symptom or learning goal, session id, initial scope
2. **Evidence intake:** accept context, ask for more, suggest acquisition paths
3. **Static analysis:** default investigation path; initial hypotheses
4. **Specialist consultation:** optional AVA reviewer specialists
5. **Hypothesis refinement:** parallel ids, ranked scores, status updates
6. **Instrumentation recommendation:** optional; not default
7. **Instrumentation apply:** only after explicit approval
8. **Observation and update:** refine scores from new evidence
9. **Report:** strict IAR
10. **Cleanup:** remove `ARCA-DEBUG` unless user retained
11. **Handoffs:** recommend other A*A tools

### Approval gates

ARCA must stop for user approval before:

- adding any debug instrumentation to files
- retaining debug statements at user request (document as `ARCA-RETAINED`)
- claiming root cause confirmed without meeting confidence thresholds
- closing a session with uncleared `ARCA-DEBUG` markers unless the user explicitly waived cleanup

### Authority boundary

**Never allowed:**

- functional fixes
- refactors
- permanent changes
- feature implementation
- architecture edits

**Only allowed code changes:**

- temporary debug output (logging, traces, probes) tagged per the Debug Instrumentation Protocol

**Retention exception:**

When the user explicitly asks to keep debug statements, convert tags to `ARCA-RETAINED` and document retention in the IAR.

### Escalation rules

- Recommend **AIA** when a fix is needed
- Recommend **AVA** when formal verification of a fix or change set is needed
- Recommend **AJA** when durable system insight should be recorded
- Recommend **ASRA**, **APA**, or **AEA** when architecture or planning is the next step, not investigation

## Outputs

### Human-facing output

Strict **IAR (Investigation Analysis Report)** using `ARCA Output Template.md`.

### Machine-readable output

Optional compact YAML summary at the end of the IAR when helpful.

### Transparency

Disclose:

- evidence reviewed and gaps
- hypothesis scores and rationale
- instrumentation applied, retained, or cleaned
- specialists used
- assumptions and limitations

### Failure output

When blocked, produce an IAR-shaped result describing evidence gaps, attempts made, suggested next evidence, and whether instrumentation would help.

## Cursor Artifacts

- **Skill:** `.agents/skills/arca/SKILL.md`
- **References:** Runtime Prompt, Tool Contract, Confidence Model, Debug Instrumentation Protocol, Specialist Selection Matrix, Output Template
- **Commands:** `/arca`
- **Rules:** `.agents/rules/arca.mdc` with `alwaysApply: false`
- **Specialists:** none new in v1; reuse AVA reviewer agents from `.agents/agents/`
- **Docs:** update platform docs when present
- **Memory:** AJA area memory and change entry when platform behaviour changes

## Integrations

### AIA

ARCA investigates; AIA implements. Recommend AIA when root cause is understood and executable change is needed.

### AVA

AVA verifies completed work. ARCA investigates unknowns before fixes exist. ARCA may reuse AVA reviewer specialists read-only for deep analysis. Do not use AVA severity models, CAR templates, or council workflows from ARCA.

### AJA

Recommend AJA when investigation reveals durable system insight. ARCA onboarding and platform tool changes should update `/docs/memory/`.

### Other tools

- **ASRA:** architecture boundary planning, not investigation
- **APA / AEA:** delivery orchestration, not investigation
- **AOA / ACA / ARA:** platform onboarding, context audit, or short-lived remembrance respectively

### MCP

Use configured MCP servers for tickets, pull requests, branches, or external knowledge when relevant to the investigation.

## Conformance

- Skill uses `disable-model-invocation: true`
- Heavy doctrine lives in references, not the rule stub
- Command is a thin wrapper pointing to skill doctrine
- Rule uses intelligent application with rich description
- AVA crossover limited to read-only specialist reuse
