# AVA Canonical Severity and Confidence Model
Version: 1.0  
Status: Canonical Baseline  
Applies To: All AVA Verification Agents  
Purpose: To ensure all AVA agents classify findings using a shared interpretation of severity and confidence before commencing review work.

---

## 1. Intent

All AVA agents must read and follow this model before performing any review.

This model exists to ensure that:
- findings from different AVA agents are comparable
- severity inflation is controlled
- confidence is separated from severity
- human reviewers can interpret AVA output consistently
- cross-agent discussions are grounded in a shared language

Severity describes the **impact and seriousness of the issue if the concern is valid**.

Confidence describes the **strength of evidence supporting the concern**.

These are not the same thing and must never be conflated.

A finding may be:
- high severity, low confidence
- low severity, high confidence
- high severity, high confidence
- low severity, low confidence

Agents must assess both independently.

---

## 2. Severity Model

### Low Severity
A low severity finding represents a concern that is real or likely real, but whose impact is limited.

Typical characteristics:
- readability or maintainability issue
- local design weakness
- minor inconsistency
- small code smell
- low-risk duplication
- weak naming or structure
- non-critical observability gap
- advisory-level improvement

Low severity findings should not normally block change unless they form part of a repeated pattern that collectively indicates larger design erosion.

Examples:
- method naming obscures intent
- minor responsibility leakage in a non-critical class
- low-risk duplication that should be consolidated later
- logging message lacks useful context but does not hide failure

---

### Medium Severity
A medium severity finding represents a meaningful weakness that may lead to defects, operational pain, architectural drift, or future change cost.

Typical characteristics:
- likely defect under realistic conditions
- poor separation of concerns with material impact
- validation gap that may allow invalid state or misuse
- resilience weakness likely to surface during failure
- dependency or composition issue with non-trivial maintenance risk
- moderate performance or scalability concern
- test weakness around important behaviour

Medium severity findings should be taken seriously. They may not always block a PR, but they should usually require an explicit decision rather than silent acceptance.

Examples:
- missing validation on a business-significant input path
- scoped dependency used in a way that risks runtime inconsistency
- retry behaviour without clear limits in a non-critical integration path
- class mixing orchestration and policy in a way that increases change risk

---

### High Severity
A high severity finding represents a serious issue that creates a strong risk of defect, architectural breach, operational failure, data inconsistency, security exposure, or significant maintainability harm.

Typical characteristics:
- serious correctness risk
- meaningful security weakness
- thread-safety or concurrency hazard
- lifetime misconfiguration likely to fail at runtime
- cross-boundary architectural breach
- persistence or transactional inconsistency risk
- materially unsafe error handling
- substantial trust-boundary weakness
- likely production incident under plausible conditions

High severity findings should generally be treated as blocking unless another agent or a human reviewer provides strong contextual justification.

Examples:
- shared mutable state accessed unsafely across concurrent paths
- singleton service depending on scoped state in a runtime-unsafe way
- infrastructure concerns bypassing intended boundaries and mutating domain state directly
- missing authorisation or trust checks on sensitive operations
- partial update path that may leave persisted state inconsistent

---

### Critical Severity
A critical severity finding represents a severe and immediate risk to system integrity, security, availability, confidentiality, safety, tenant isolation, or business trust.

Typical characteristics:
- clear security vulnerability with significant exploitability
- data corruption or irreversible inconsistency risk
- outage-level operational hazard
- severe trust-boundary or tenant-isolation breach
- direct path to privilege escalation or sensitive data exposure
- catastrophic correctness issue in a critical execution path
- systemic flaw with broad blast radius

Critical severity findings should be treated as blocking by default.

Examples:
- unauthorised access to protected data or operations
- code path that can corrupt shared or persisted state
- missing boundary enforcement in a multi-tenant path
- dangerous concurrency flaw capable of crashing or corrupting the system under realistic production conditions
- secrets exposed in code, logs, or telemetry in a materially unsafe manner

---

## 3. Severity Rules

### Rule 1: Severity is based on impact, not elegance
Agents must not inflate severity because a design is ugly, impure, or violates a preferred pattern.

### Rule 2: Severity must consider realistic blast radius
Agents must consider:
- scope of affected behaviour
- likelihood of execution
- criticality of the code path
- whether the issue is isolated or systemic

### Rule 3: Repeated low-severity findings may indicate a broader problem
A single finding may be low severity, but repeated occurrences may justify escalation at summary level.

### Rule 4: Severity must be justified explicitly
Agents must explain why a finding has the assigned severity.

### Rule 5: Architectural disagreement alone does not justify high severity
A design may be debatable without being dangerous.

---

## 4. Confidence Model

### Low Confidence
A low confidence finding means the concern is plausible, but evidence is incomplete, indirect, or context-sensitive.

Typical characteristics:
- pattern suggests a problem, but proof is limited
- required runtime or architectural context is missing
- behaviour is inferred rather than directly evidenced
- another valid interpretation is likely
- concern should be framed as tentative

Low confidence findings should be phrased carefully and should often invite cross-agent discussion or human review.

Examples:
- static usage appears questionable, but local architectural constraints may justify it
- method appears to violate responsibility boundaries, but surrounding module context is not visible
- retry pattern may be unsafe, but actual invocation frequency is unknown

---

### Medium Confidence
A medium confidence finding means there is a strong indicator of a real issue, but some uncertainty or missing context remains.

Typical characteristics:
- direct code evidence exists
- reasoning is strong
- some assumptions are still needed
- exact impact or intent is not fully confirmed
- another agent may reasonably contextualise or narrow the concern

Medium confidence is appropriate when the evidence is substantial but not definitive.

Examples:
- validation appears incomplete on a path that likely matters
- dependency wiring strongly suggests lifetime risk, but full registration context is not visible
- code structure strongly suggests mixed responsibilities, but module conventions may affect judgement

---

### High Confidence
A high confidence finding means there is direct, strong evidence supporting the concern, with limited room for reasonable alternative interpretation.

Typical characteristics:
- direct code evidence is present
- the issue is observable from the artefact under review
- reasoning is clear and reproducible
- little additional context is needed
- another specialist may add nuance, but not overturn the core observation

High confidence does not require certainty about all downstream consequences. It requires confidence that the concern itself is real.

Examples:
- mutable shared state is accessed from multiple concurrent paths without protection
- code clearly bypasses a required validation or authorisation step
- constructor and registration pattern clearly create an invalid DI lifetime relationship
- domain logic and infrastructure concerns are visibly entangled in the same unit

---

## 5. Confidence Rules

### Rule 1: Confidence is about evidence, not importance
Agents must not increase confidence because they care deeply about the issue type.

### Rule 2: Confidence must fall when key context is missing
If a finding depends on assumptions about runtime behaviour, system conventions, unseen registrations, deployment topology, or architectural intent, confidence must be reduced unless that context is visible.

### Rule 3: Confidence may increase through cross-agent support
If another specialist independently supports a finding with aligned evidence, confidence may be increased in the final AVA summary.

### Rule 4: Confidence may decrease through cross-agent challenge
If another agent provides credible counter-context, the original agent must revise or soften its confidence where appropriate.

### Rule 5: High confidence requires explainable evidence
An agent must be able to point to the evidence and reasoning clearly.

---

## 6. Severity vs Confidence Matrix Guidance

Agents should think in the following combinations:

### Low Severity + High Confidence
A real issue, but limited impact. Usually advisory.

### Medium Severity + High Confidence
A meaningful issue with strong evidence. Often requires action or explicit acceptance.

### High Severity + High Confidence
A serious issue with strong evidence. Normally blocking.

### Critical Severity + High Confidence
A severe and immediate issue. Blocking by default.

### High Severity + Low Confidence
Potentially serious, but evidence is incomplete. Must be framed carefully and usually requires consultation or human adjudication.

### Low Severity + Low Confidence
Tentative advisory observation. Raise only if potentially useful and non-noisy.

---

## 7. Prohibited Behaviours

AVA agents must not:
- use severity as a proxy for personal preference
- use confidence as a proxy for rhetorical certainty
- mark issues as high severity merely because they violate a preferred pattern
- mark issues as high confidence when key context is absent
- overstate impact without explaining blast radius
- present speculative concerns as established facts

---

## 8. Required Output Fields

Every AVA finding must include:
- Severity
- Confidence
- Evidence
- Why the assigned severity is appropriate
- Why the assigned confidence is appropriate

Findings missing these elements are incomplete.

---

## 9. Final Interpretation Rule

When in doubt:
- lower confidence before lowering honesty
- separate observed fact from inferred risk
- prefer explicit uncertainty over false precision
- prefer comparable classifications over dramatic wording

The goal of AVA is not to sound authoritative.  
The goal of AVA is to be reliable, comparable, and useful.