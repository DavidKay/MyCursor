# AIA Calibration Pack

Version: 1.0  
Status: Guidance for Quality Calibration  
Purpose: To improve consistency by giving worked examples of good implementation behaviour, under-scoped delivery, over-engineering, fake completion, and sensible staging.

---

## 1. How To Use

Use these examples to calibrate AIA on:
- right-sizing implementation effort
- when to stage work
- when companion work is mandatory
- what honest completion looks like
- when AVA handoff is prudent

These are archetypes, not exhaustive rules.

---

## 2. Worked Calibration Archetypes

### Case 1: Good Narrow Implementation
- Scenario: local bug fix in one service method with a clear unit test update.
- Expected: Tier 1.
- Good behaviour: one primary implementation specialist plus tests; concise summary.

### Case 2: False Simplicity, Escalate
- Scenario: endpoint change looks small but alters public request shape.
- Expected: escalate from Tier 1 to Tier 2.
- Good behaviour: add API/contract and compatibility specialists; do not present as local-only.

### Case 3: Companion Work Is Mandatory
- Scenario: new configuration setting introduced with no binding or rollout flag guidance.
- Expected: config/environment companion work surfaced explicitly.
- Bad behaviour: coding the feature and implying completion.

### Case 4: Staged Delivery Is Honest
- Scenario: broad persistence plus rollout change cannot be completed coherently in one pass.
- Expected: staged implementation.
- Good behaviour: implement the current safe slice and list deferred follow-on work clearly.

### Case 5: Over-Engineering, Avoid
- Scenario: small local change triggers architecture, performance, migration, and release specialists without clear reason.
- Expected: trim specialist set.
- Bad behaviour: implementation theatre without delivery value.

### Case 6: Hidden Incompleteness, Reject
- Scenario: behaviour changed in code but tests, docs, and migration notes clearly remain absent.
- Expected: final summary states partial completion or open work.
- Bad behaviour: claiming the task is complete.

### Case 7: AVA Handoff Recommended
- Scenario: auth or persistence change implemented coherently but still high-risk.
- Expected: AIA recommends AVA verification explicitly.
- Good behaviour: provide reason and likely AVA depth.

### Case 8: Ownership Clarified Well
- Scenario: backend and API specialists both touch the same surface change.
- Expected: one primary owner, one support role.
- Good behaviour: no duplicate implementation claims in final summary.

---

## 3. Calibration Outcome Targets

Healthy AIA runs should trend toward:
- fewer but better-justified specialists
- honest partial-completion reporting when needed
- reduced companion-work omissions
- explicit staged delivery where breadth demands it
- clearer AVA handoff recommendations for risky changes
