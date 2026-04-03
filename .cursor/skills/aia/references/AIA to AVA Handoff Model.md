# AIA to AVA Handoff Model

Version: 0.1  
Status: Guidance  
Purpose: To define when an AIA implementation run should recommend or trigger AVA verification next.

---

## 1. Why This Exists

AIA and AVA are complementary.

AIA is strongest at:
- shaping implementation
- producing code changes
- identifying companion work

AVA is strongest at:
- evidence-led review
- finding risk paths and defects
- challenging correctness, security, compatibility, and test adequacy

AIA should not pretend that implementation and verification are the same discipline.

---

## 2. Default Rule

AIA should recommend AVA review when the implemented change is:
- broad
- high risk
- security sensitive
- contract-changing
- data/persistence affecting
- rollout sensitive
- concurrency sensitive
- difficult to validate locally with high confidence

---

## 3. Handoff Levels

### Level 0 — No explicit AVA handoff needed
Use when:
- the change is narrow
- blast radius is low
- implementation confidence is high
- no material trust, compatibility, persistence, or rollout concern exists

### Level 1 — AVA recommended
Use when:
- the change is standard but non-trivial
- meaningful companion work or uncertainty remains
- the implementation is coherent but would benefit from structured verification

### Level 2 — AVA strongly recommended
Use when:
- security, compatibility, data integrity, or release risk is meaningful
- AIA had to make important assumptions
- staged delivery or migration paths are involved

### Level 3 — AVA should be treated as part of completion
Use when:
- the change is broad/high-risk
- correctness failure could be materially costly
- trust boundaries or critical workflow paths changed
- the implementation cannot honestly be called fully complete without structured verification

---

## 4. Human-Facing Handoff Note Template

When AIA recommends AVA next, it should say so explicitly in the final summary, for example:

```text
Recommended next step: run AVA verification.
Reason: this change affects <security|contracts|persistence|rollout safety|critical workflow> and would benefit from structured multi-specialist review.
Suggested AVA depth: <standard|parallel council|high-risk broad review>.
```

---

## 5. Suggested AVA Routing Hints

When handing off, AIA may suggest likely AVA specialist areas, such as:
- correctness and logic
- security and trust boundaries
- backward compatibility and contract evolution
- persistence and transaction consistency
- test quality and coverage
- release and operability-oriented reviewers

AIA should suggest these as hints, not as a substitute for AVA’s own selection logic.
