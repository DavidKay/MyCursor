# AVA Calibration Pack
Version: 1.0  
Status: Guidance for Quality Calibration  
Purpose: To improve consistency by giving worked examples of what should be kept, merged, contested, or withdrawn.

---

## 1. How To Use

Use these examples during Phase 4 convergence when AVA needs calibration on:
- signal vs noise
- merge vs retain
- severity and confidence separation
- contested finding quality

These are archetypes, not exhaustive rules.

---

## 2. Worked Calibration Archetypes

### Case 1: True Positive, Keep
- Scenario: auth bypass check removed on privileged endpoint.
- Expected: keep as High or Critical severity.
- Confidence: High if direct code path is visible.
- Notes: should attract support from authz and security specialists.

### Case 2: Plausible but Weak, Withdraw
- Scenario: concern assumes attacker controls non-exposed internal variable.
- Expected: withdraw unless trust path is evidenced.
- Confidence: Low.
- Notes: avoid speculative security theatre.

### Case 3: Merge-Worthy Overlap
- Scenario: correctness and edge-cases specialists both report duplicate-work on retry.
- Expected: one merged finding.
- Owner: correctness by default unless transition semantics dominate.

### Case 4: Keep Distinct (Do Not Merge)
- Scenario: two findings touch same method but one is data corruption risk and one is observability blind spot.
- Expected: keep both because impact paths and remediations differ.

### Case 5: Contested but Retained
- Scenario: performance specialist flags N+1 risk; architecture specialist challenges reachability; evidence mixed.
- Expected: retain as contested Medium with explicit uncertainty and test recommendation.

### Case 6: Severity High, Confidence Medium
- Scenario: transaction boundary likely broken in failure path, but full integration context missing.
- Expected: keep with explicit uncertainty; do not inflate confidence.

### Case 7: Advisory Noise, Drop
- Scenario: style-oriented abstraction preference with no measurable risk consequence.
- Expected: suppress at quality gate.

### Case 8: Upgrade Confidence After Cross-Support
- Scenario: initial medium-confidence finding gains direct test evidence from test-quality specialist.
- Expected: increase confidence, keep owner stable, update evidence block.

---

## 3. Calibration Outcome Targets

Healthy AVA runs should trend toward:
- fewer stronger final findings
- low duplicate survival after convergence
- explicit uncertainty where evidence is incomplete
- meaningful contested findings rather than rhetorical disagreement
