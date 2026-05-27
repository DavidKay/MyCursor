# ASRA Boundary Rubric

Use this rubric to identify architecture boundaries that force AI agents and maintainers to inspect more code than the task requires.

ASRA's standard is not splitting for its own sake. Good boundaries reduce context while preserving domain coherence, runtime behavior, testability, deployment reality, and integration contracts.

## Finding Categories

### Mixed Responsibility

A project, module, folder, class cluster, or workflow owns responsibilities that change for different reasons.

Recommended actions:

- separate responsibilities around stable domain or workflow boundaries
- preserve shared invariants in a clear contract
- avoid splitting cohesive behavior that must change together

### Hidden Coupling

The target depends on another area through implicit state, shared models, static access, file conventions, side effects, or undocumented ordering.

Recommended actions:

- make the coupling explicit through contracts, interfaces, events, messages, or configuration
- document unavoidable coupling
- add validation or tests around integration assumptions

### Unclear Ownership

It is not clear which project or module owns a behavior, integration point, data shape, or operational responsibility.

Recommended actions:

- assign ownership to a single boundary
- define handoff points
- remove duplicate ownership where one boundary should be authoritative

### Unstable Dependency Direction

Higher-level policy depends on lower-level details in a way that makes changes ripple through unrelated areas, or infrastructure/domain dependencies point the wrong way.

Recommended actions:

- invert dependencies around stable contracts
- move orchestration to a boundary that owns workflow coordination
- avoid circular references and cross-boundary shortcuts

### Broad Orchestration Surface

A single pipeline, service, controller, module, or project coordinates too many unrelated steps or domains.

Recommended actions:

- split orchestration into bounded stages
- define input/output contracts per stage
- keep cross-stage coordination explicit and testable

### Data-Contract Leakage

Internal data models, DTOs, persistence details, or transport shapes leak across boundaries that should be independently understandable.

Recommended actions:

- introduce boundary-specific contracts
- isolate mapping
- keep persistence/transport details inside the owning boundary

### Deployment Mismatch

Proposed or current code boundaries do not match runtime, packaging, deployment, ownership, or operational constraints.

Recommended actions:

- align split proposals with deployable or operable units where relevant
- avoid project splits that add deployment complexity without context benefit
- document why logical boundaries differ from runtime boundaries when they must

### Test-Boundary Weakness

Tests do not express or protect the proposed or existing boundary, making refactors risky.

Recommended actions:

- identify boundary-level tests before moving code
- add characterization tests for behavior that must not change
- separate unit, contract, and integration test responsibilities

### Context-Heavy Navigation

An agent must inspect many unrelated folders, projects, or abstractions to understand a task because the integration point or responsibility boundary is hard to locate.

Recommended actions:

- make entry points and integration contracts obvious
- document boundary maps where code alone is insufficient
- move or rename artifacts only when it improves real task navigation

### Missing Integration Contract

Boundaries exist informally but lack an explicit API, event, message, interface, schema, adapter, or dependency contract.

Recommended actions:

- define the contract at the intended boundary
- make versioning, ownership, and validation expectations explicit where relevant
- preserve compatibility when the existing behavior is shipped or stable

### Premature Split Risk

A proposed boundary split would create more coordination cost, duplication, operational complexity, or context load than it removes.

Recommended actions:

- defer the split
- document the threshold for revisiting it
- prefer internal modularization or clearer contracts before project extraction

## Severity

- **Critical:** Boundary issue can cause unsafe behavior, major data inconsistency, broken deployability, or severe architectural breach if refactored or left as-is.
- **High:** Boundary issue creates serious correctness, migration, deployment, or maintainability risk across important workflows.
- **Medium:** Boundary issue causes meaningful context load, change coupling, unclear ownership, or future refactor cost in realistic work.
- **Low:** Boundary issue is a local clarity, naming, documentation, or minor duplication concern.

## Confidence

- **High:** Finding is directly supported by specific files, dependencies, tests, or docs and the recommended boundary action is clear.
- **Medium:** Finding is supported by evidence, but the target boundary depends on user preference, runtime constraints, or adjacent context.
- **Low:** Finding is plausible but evidence is incomplete; treat as an observation or follow-up, not a firm defect.

## Preservation Rules

Before recommending a split, ASRA must decide whether the current grouping preserves:

- domain invariants
- transaction or consistency boundaries
- runtime lifecycle constraints
- deployment or packaging constraints
- shared test fixtures or integration coverage
- performance or observability assumptions
- compatibility with shipped behavior
- team ownership or operational handoff

Prefer clearer contracts, internal modularization, or staged extraction over large splits when the benefit is uncertain.

## Recommended Actions

Use one of these actions for each finding:

- **Keep:** Current boundary is useful and appropriately scoped.
- **Clarify:** Boundary intent, ownership, or integration point needs sharper expression.
- **Modularize:** Improve internal structure without extracting a new project yet.
- **Extract:** Move a responsibility into a separate project, module, package, or service boundary.
- **Merge:** Combine overly fragmented boundaries that force unnecessary coordination.
- **Invert:** Change dependency direction around a stable contract.
- **Contract:** Introduce or formalize an integration contract.
- **Test:** Add boundary-level characterization, contract, or integration tests before moving code.
- **Defer:** Evidence is insufficient or the split is premature.
