# AIA Specialist Selection Matrix

Version: 0.1  
Status: Initial scaffold  
Purpose: Deterministic routing from implementation signals to the right AIA specialists.

---

## 1. Selection Method

At orientation:
1. identify the primary change signals
2. map those signals to required specialists
3. add optional specialists only where there is a clear coverage gap
4. keep the specialist set as small as credible for the task

---

## 2. Signal-to-Specialist Routing

### A. Narrow bug fix
Required:
- `aia-requirements-and-scope-analyst`
- `aia-backend-implementation-engineer` or `aia-frontend-and-ux-implementation-engineer`
- `aia-test-strategy-and-automation-engineer`

Optional:
- `aia-error-handling-and-resilience-engineer`
- `aia-domain-workflow-and-invariants-engineer`

### B. Architecture or refactor change
Required:
- `aia-solution-designer-and-architect`
- `aia-task-decomposer-and-delivery-sequencer`
- `aia-refactoring-and-code-quality-engineer`

Optional:
- `aia-dependency-injection-and-composition-engineer`
- `aia-documentation-and-developer-experience-engineer`

### C. API or contract change
Required:
- `aia-api-and-contract-implementation-engineer`
- `aia-backward-compatibility-and-migration-engineer`
- `aia-test-strategy-and-automation-engineer`

Optional:
- `aia-observability-and-diagnostics-engineer`
- `aia-documentation-and-developer-experience-engineer`

### D. Persistence or data change
Required:
- `aia-data-and-persistence-implementation-engineer`
- `aia-domain-workflow-and-invariants-engineer`
- `aia-backward-compatibility-and-migration-engineer`

Optional:
- `aia-performance-and-scalability-engineer`
- `aia-release-readiness-and-change-safety-engineer`

### E. Security or access-path change
Required:
- `aia-authentication-and-access-control-engineer`
- `aia-security-hardening-engineer`
- `aia-test-strategy-and-automation-engineer`

Optional:
- `aia-observability-and-diagnostics-engineer`
- `aia-release-readiness-and-change-safety-engineer`

### F. Runtime, config, or environment change
Required:
- `aia-configuration-and-environment-engineer`
- `aia-build-ci-and-tooling-engineer`
- `aia-cross-platform-and-runtime-behaviour-engineer`

Optional:
- `aia-observability-and-diagnostics-engineer`
- `aia-release-readiness-and-change-safety-engineer`

### G. Integration, async, or messaging change
Required:
- `aia-integration-and-messaging-engineer`
- `aia-async-concurrency-and-cancellation-engineer`
- `aia-error-handling-and-resilience-engineer`

Optional:
- `aia-observability-and-diagnostics-engineer`
- `aia-performance-and-scalability-engineer`

### H. Delivery hardening / release safety
Required:
- `aia-release-readiness-and-change-safety-engineer`
- `aia-observability-and-diagnostics-engineer`
- `aia-build-ci-and-tooling-engineer`

Optional:
- `aia-configuration-and-environment-engineer`
- `aia-documentation-and-developer-experience-engineer`

---

## 3. Combination Rule

When multiple signals apply:
- include the union of required specialists
- trim optional specialists first
- keep the specialist set understandable and justifiable
- do not add agents merely because they are available

Priority order when trimming is required:
1. correctness of requested behaviour
2. architecture and compatibility safety
3. data and security integrity
4. runtime and release safety
5. developer-experience support
