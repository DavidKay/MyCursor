# ARCA Specialist Selection Matrix

Version: 1.0  
Status: Mandatory routing reference for ARCA  
Purpose: Deterministic read-only reuse of AVA reviewer specialists during investigation.

---

## 1. Scope and Constraints

ARCA may invoke existing AVA reviewer specialists from `.agents/agents/` **only** for read-only investigation support.

This is the **only permitted AVA crossover**.

ARCA must not:

- run AVA council workflows
- use AVA CAR templates
- use AVA severity or finding-confidence models
- ask specialists to edit code or add instrumentation

Specialists return analysis that ARCA converts into hypothesis evidence and IAR content.

---

## 2. Selection Method

At specialist selection:

1. identify primary **investigation signals** from symptoms and evidence
2. map signals to required and optional specialists below
3. prefer one to three specialists for focused investigations
4. widen only when multiple concrete unresolved risk paths remain
5. drop low-value overlap

Do not invoke specialists outside this matrix unless a concrete investigation path justifies them.

---

## 3. Investigation Signal Routing

### A. General Bug or Unexpected Behaviour

Required:

- `ava-correctness-and-logic-reviewer`
- `ava-edge-cases-and-state-transitions-reviewer`

Optional:

- `ava-error-handling-and-failure-paths-reviewer`
- `ava-test-quality-and-coverage-reviewer`

### B. Authentication, Authorisation, or Access Failures

Required:

- `ava-authentication-and-authorisation-reviewer`
- `ava-security-and-trust-boundaries-reviewer`

Optional:

- `ava-input-handling-and-validation-reviewer`
- `ava-secrets-sensitive-data-and-telemetry-exposure-reviewer`

### C. API, Contract, or Integration Failures

Required:

- `ava-api-and-contract-design-reviewer`
- `ava-error-handling-and-failure-paths-reviewer`

Optional:

- `ava-backward-compatibility-and-contract-evolution-reviewer`
- `ava-observability-and-diagnostics-reviewer`

### D. Data, Persistence, or Transaction Symptoms

Required:

- `ava-persistence-and-transaction-consistency-reviewer`
- `ava-domain-integrity-and-invariants-reviewer`

Optional:

- `ava-correctness-and-logic-reviewer`
- `ava-error-handling-and-failure-paths-reviewer`

### E. Concurrency, Async, Deadlock, or Cancellation Symptoms

Required:

- `ava-async-and-cancellation-reviewer`
- `ava-thread-safety-and-concurrency-reviewer`

Optional:

- `ava-resource-lifetime-and-disposal-reviewer`
- `ava-edge-cases-and-state-transitions-reviewer`

### F. Configuration, Environment, or Deployment Mismatch

Required:

- `ava-configuration-and-hot-reload-safety-reviewer`
- `ava-cross-platform-and-environment-assumptions-reviewer`

Optional:

- `ava-observability-and-diagnostics-reviewer`
- `ava-error-handling-and-failure-paths-reviewer`

### G. Performance, Latency, or Scalability Symptoms

Required:

- `ava-performance-and-scalability-reviewer`
- `ava-observability-and-diagnostics-reviewer`

Optional:

- `ava-resource-lifetime-and-disposal-reviewer`
- `ava-correctness-and-logic-reviewer`

### H. Security, Secrets, or Sensitive Data Exposure Concerns

Required:

- `ava-security-and-trust-boundaries-reviewer`
- `ava-secrets-sensitive-data-and-telemetry-exposure-reviewer`

Optional:

- `ava-authentication-and-authorisation-reviewer`
- `ava-input-handling-and-validation-reviewer`

### I. Understanding System Structure or Module Boundaries

Required:

- `ava-architecture-and-boundaries-reviewer`
- `ava-responsibility-and-cohesion-reviewer`

Optional:

- `ava-dependency-injection-and-composition-reviewer`
- `ava-abstractions-and-encapsulation-reviewer`

Avoid by default:

- broad specialist councils when a narrow learning question can be answered from static analysis alone

---

## 4. Specialist Output Handling

When a specialist returns findings:

1. map each finding to one or more hypothesis ids
2. translate findings into ARCA confidence updates
3. record specialist name and contribution in the evidence log
4. do not copy AVA severity labels into the IAR

List all specialists used in the IAR. If none were used, state **None**.

---

## 5. Handoff to AVA Verification

When a fix or change set exists and needs formal verification, recommend **AVA** after investigation.

Do not substitute ARCA specialist consultation for AVA verification of implemented work.
