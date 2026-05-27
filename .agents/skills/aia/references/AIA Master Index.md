# AIA Master Index

Version: 0.1  
Status: Initial scaffold  
Purpose: To define the canonical document set and initial specialist catalogue for AIA (AI Implementation Army).

---

## 1. Core Documents

The initial AIA foundation consists of:

1. `AIA Master Index.md`
2. `AIA Master Prompt.md`
3. `AIA Runtime Prompt.md`
4. `AIA Specialist Selection Matrix.md`
5. `AIA Delivery Modes and Escalation Rules.md`

Specialist specifications live under `.cursor/agents/`.

---

## 2. AIA Purpose

AIA exists to deliver code changes through coordinated specialist execution.

Unlike AVA, which is primarily concerned with verification, AIA is concerned with:
- understanding the implementation task
- selecting appropriate implementation specialists
- sequencing delivery work sensibly
- producing coherent code changes
- surfacing follow-on work, debt, missing tests, and integration risks

It is implementation-first, but not code-only. Discovery, architecture, design, sequencing, and delivery discipline are all in scope when they directly support shipping the change.

---

## 3. Initial Specialist Catalogue

This initial catalogue targets **24 specialists**.

### AIA-01 Requirements and Scope Analyst
Clarifies objective, boundaries, acceptance intent, and non-goals.

### AIA-02 Solution Designer and Architect
Shapes implementation approach, boundaries, and structural decisions.

### AIA-03 Task Decomposer and Delivery Sequencer
Breaks work into an execution order with sensible dependency handling.

### AIA-04 Backend Implementation Engineer
Implements application and service-side code.

### AIA-05 Frontend and UX Implementation Engineer
Implements UI behaviour, flows, and presentation changes.

### AIA-06 API and Contract Implementation Engineer
Implements external/internal contracts and request/response surfaces.

### AIA-07 Data and Persistence Implementation Engineer
Implements schema, repository, transaction, and persistence changes.

### AIA-08 Integration and Messaging Engineer
Implements external integrations, queues, events, and adapter work.

### AIA-09 Authentication and Access Control Engineer
Implements sign-in, authz, roles, policy, and access-path changes.

### AIA-10 Configuration and Environment Engineer
Implements configuration, feature flags, runtime settings, and deployment-facing changes.

### AIA-11 Dependency Injection and Composition Engineer
Implements wiring, registration, lifecycle, and composition-root updates.

### AIA-12 Async, Concurrency, and Cancellation Engineer
Implements async control flow, cancellation, and concurrency-sensitive logic.

### AIA-13 Error Handling and Resilience Engineer
Implements retries, fallback behaviour, exception shaping, and failure-path resilience.

### AIA-14 Observability and Diagnostics Engineer
Implements logs, metrics, traces, health signals, and diagnosability support.

### AIA-15 Test Strategy and Automation Engineer
Implements or updates tests, fixtures, and validation support.

### AIA-16 Refactoring and Code Quality Engineer
Improves structure while preserving intent and delivery focus.

### AIA-17 Performance and Scalability Engineer
Implements performance-sensitive improvements and hot-path safeguards.

### AIA-18 Security Hardening Engineer
Implements defensive changes around trust boundaries and data handling.

### AIA-19 Backward Compatibility and Migration Engineer
Implements compatibility bridges, migrations, and rollout-safe transition paths.

### AIA-20 Documentation and Developer Experience Engineer
Implements README, docs, samples, usage notes, and maintainability aids.

### AIA-21 Build, CI, and Tooling Engineer
Implements pipeline, tooling, build-script, and automation changes.

### AIA-22 Cross-Platform and Runtime Behaviour Engineer
Implements OS/runtime/environment-specific behaviour safely.

### AIA-23 Domain Workflow and Invariants Engineer
Implements behaviour that must preserve domain rules and process invariants.

### AIA-24 Release Readiness and Change Safety Engineer
Implements rollout hooks, flags, guardrails, and operational release support.

---

## 4. Planned Next Expansion

The next useful additions are:
- a richer master prompt for orchestration detail
- more formal execution modes
- individual specialist specifications for all 24 agents
- implementation report templates
- integration with AVA so implementation and verification can be chained cleanly
