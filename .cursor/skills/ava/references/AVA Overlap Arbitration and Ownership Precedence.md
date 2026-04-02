# AVA Overlap Arbitration and Ownership Precedence
Version: 1.0  
Status: Mandatory Convergence Aid  
Purpose: To preserve useful specialist overlap while preventing duplicate findings and ownership confusion.

---

## 1. Core Rule

Overlap is allowed during candidate generation.  
Duplication is not allowed in final output.

If two or more findings describe substantially the same risk path:
- merge into one finding
- assign one primary owner using precedence rules below
- keep others as supporting or contesting agents

---

## 2. Ownership Precedence Map

Apply these precedence rules when overlap exists:

1. **Correctness vs Edge Cases**
- Default owner: `ava-correctness-and-logic-reviewer`
- Promote edge-cases owner when risk is primarily transition/lifecycle completeness.

2. **Security and Trust vs Input Validation**
- Default owner: `ava-security-and-trust-boundaries-reviewer`
- Promote input-validation owner when risk is parser/normalization mechanics without broader trust-path consequence.

3. **Architecture and Boundaries vs Responsibility and Cohesion**
- Default owner: `ava-architecture-and-boundaries-reviewer`
- Promote cohesion owner for local design ownership with limited architectural blast radius.

4. **Resource Lifetime vs Async vs Thread Safety**
- Default owner: choose the dominant failure mode:
  - ordering/cancellation semantics -> `ava-async-and-cancellation-reviewer`
  - race/shared-state semantics -> `ava-thread-safety-and-concurrency-reviewer`
  - ownership/disposal leak semantics -> `ava-resource-lifetime-and-disposal-reviewer`

5. **Performance vs Observability**
- Default owner: `ava-performance-and-scalability-reviewer` for throughput/latency/capacity risks
- Observability owns only when diagnosability is the principal risk and performance impact is secondary.

---

## 3. Merge Discipline Rules

During convergence:
- near-duplicate findings surviving to final output is a process failure
- if two findings have same remediation path, they should be one finding
- if one finding subsumes another with stronger evidence, withdraw the weaker one

Exceptions are allowed only if:
- impact paths are materially different, or
- remediation ownership differs and cannot be cleanly co-owned

---

## 4. Escalation Rules for Ambiguous Ownership

If ownership remains ambiguous after one merge pass:
1. assign temporary owner based on highest-confidence evidence
2. run one additional challenge round limited to involved specialists
3. if still ambiguous, keep one owner and note ownership ambiguity in open uncertainty

Do not keep multiple near-identical findings to avoid arbitration.
