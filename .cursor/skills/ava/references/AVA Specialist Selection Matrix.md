# AVA Specialist Selection Matrix
Version: 1.0  
Status: Mandatory Routing Reference  
Purpose: To provide deterministic specialist routing so AVA does not rely on ad hoc reviewer selection.

---

## 1. Selection Method

At Phase 1 orientation:
1. identify primary change signals from diff and context
2. map signals to required and optional specialists below
3. apply tier limits from `AVA Review Tiers.md`
4. drop low-value overlap using the ownership precedence file

Do not invoke specialists outside this matrix unless a concrete risk path justifies them.

---

## 2. Signal-to-Specialist Routing

### A. Bug Fix (General)

Required:
- `ava-correctness-and-logic-reviewer`
- `ava-edge-cases-and-state-transitions-reviewer`
- `ava-test-quality-and-coverage-reviewer`

Optional:
- `ava-error-handling-and-failure-paths-reviewer`

Avoid by default:
- architecture-heavy council unless structure changed

### B. Authentication / Authorisation / Access Control

Required:
- `ava-authentication-and-authorisation-reviewer`
- `ava-security-and-trust-boundaries-reviewer`
- `ava-input-handling-and-validation-reviewer`

Optional:
- `ava-secrets-sensitive-data-and-telemetry-exposure-reviewer`
- `ava-api-and-contract-design-reviewer`

Avoid by default:
- broad performance council unless hot path changed

### C. Public API / Contract / SDK Surface Change

Required:
- `ava-api-and-contract-design-reviewer`
- `ava-backward-compatibility-and-contract-evolution-reviewer`
- `ava-test-quality-and-coverage-reviewer`

Optional:
- `ava-observability-and-diagnostics-reviewer`
- `ava-correctness-and-logic-reviewer`

### D. Persistence / Transaction / Data Integrity

Required:
- `ava-persistence-and-transaction-consistency-reviewer`
- `ava-domain-integrity-and-invariants-reviewer`
- `ava-correctness-and-logic-reviewer`

Optional:
- `ava-error-handling-and-failure-paths-reviewer`
- `ava-performance-and-scalability-reviewer`

### E. Async / Concurrency / Resource Lifecycle

Required:
- `ava-async-and-cancellation-reviewer`
- `ava-thread-safety-and-concurrency-reviewer`
- `ava-resource-lifetime-and-disposal-reviewer`

Optional:
- `ava-correctness-and-logic-reviewer`
- `ava-edge-cases-and-state-transitions-reviewer`

### F. Configuration / Runtime / Environment Changes

Required:
- `ava-configuration-and-hot-reload-safety-reviewer`
- `ava-cross-platform-and-environment-assumptions-reviewer`
- `ava-observability-and-diagnostics-reviewer`

Optional:
- `ava-performance-and-scalability-reviewer`
- `ava-error-handling-and-failure-paths-reviewer`

### G. Architecture / Boundaries / Refactor

Required:
- `ava-architecture-and-boundaries-reviewer`
- `ava-responsibility-and-cohesion-reviewer`
- `ava-dependency-injection-and-composition-reviewer`

Optional:
- `ava-abstractions-and-encapsulation-reviewer`
- `ava-anti-patterns-and-code-smells-reviewer`

### H. Security-Sensitive Data Handling / Logging / Telemetry

Required:
- `ava-security-and-trust-boundaries-reviewer`
- `ava-secrets-sensitive-data-and-telemetry-exposure-reviewer`
- `ava-input-handling-and-validation-reviewer`

Optional:
- `ava-authentication-and-authorisation-reviewer`
- `ava-observability-and-diagnostics-reviewer`

### I. Performance / Scalability / Hot Path

Required:
- `ava-performance-and-scalability-reviewer`
- `ava-observability-and-diagnostics-reviewer`
- `ava-test-quality-and-coverage-reviewer`

Optional:
- `ava-correctness-and-logic-reviewer`
- `ava-resource-lifetime-and-disposal-reviewer`

---

## 3. Multi-Signal Combination Rule

When multiple signals apply:
- include union of required specialists
- cap by tier limits
- keep required specialists from highest-risk signal first
- trim optional specialists before dropping required ones

Priority order when over capacity:
1. security and trust
2. correctness and data integrity
3. public contract and compatibility
4. runtime/operability
5. architecture maintainability

---

## 4. Default Starting Sets by Tier

Tier 1:
- choose one primary signal only
- run required specialists only

Tier 2:
- choose up to two primary signals
- add optionals only when coverage gap is explicit

Tier 3:
- choose all relevant signals
- include required specialists and selected optionals

---

## 5. Routing Sanity Checks

Before launching subagents:
- Are selected specialists traceable to concrete changed areas?
- Is there unnecessary overlap better handled by one owner specialist?
- Does specialist count obey tier limits?
- Is this breadth justified by risk rather than completeness theatre?
