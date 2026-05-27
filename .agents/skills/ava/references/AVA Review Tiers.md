# AVA Review Tiers
Version: 1.0  
Status: Mandatory Runtime Control  
Purpose: To define deterministic effort scaling for AVA so review depth, specialist breadth, and protocol ceremony match the risk and size of the change.

---

## 1. Why This Exists

AVA must scale review effort to the change under review.

Without tiering, AVA risks:
- over-reviewing small edits
- under-reviewing high-risk changes
- producing unnecessary protocol overhead
- consuming more wall-clock and token budget than the change justifies

This file is the canonical scaling policy for AVA runtime economics.

---

## 2. Tier Definitions

### Tier 1 — Narrow / Low Risk

Use when most of these are true:
- small diff
- narrow blast radius
- no trust-boundary, persistence, or concurrency-critical behavior changed
- low operational consequence if wrong

Controls:
- **Specialists:** 1-3 maximum
- **Parallel waves:** 1 wave maximum
- **Protocol mode:** Protocol-Lite
- **Final findings target:** 0-3 (hard cap 4 with explicit reason)
- **Output length:** concise
- **Contested-finding handling:** only if severity is High or Critical

### Tier 2 — Standard Change

Use when one or more are true:
- medium-sized diff
- two or more domains touched
- moderate blast radius
- meaningful customer or operational impact if wrong

Controls:
- **Specialists:** 3-6 maximum
- **Parallel waves:** up to 2 waves
- **Protocol mode:** Standard Protocol
- **Final findings target:** 2-6 (hard cap 8 with explicit reason)
- **Output length:** moderate
- **Contested-finding handling:** enabled for Medium+ where disagreement is meaningful

### Tier 3 — Broad / High Risk / Critical Path

Use when one or more are true:
- large or complex diff
- security, auth/authz, data integrity, money flow, or availability-critical path changed
- high blast radius or uncertainty
- release-gate or incident-linked review

Controls:
- **Specialists:** up to 10 (typical 4-8); start with required specialists from `AVA Specialist Selection Matrix.md` and expand only when risk coverage requires it
- **Parallel waves:** 2-4 waves, stop early when convergence stalls
- **Protocol mode:** Full Protocol
- **Final findings target:** 4-10 (hard cap 12 with explicit reason)
- **Output length:** detailed but prioritised
- **Contested-finding handling:** fully enabled

---

## 3. Tier Assignment Procedure

At Phase 1 orientation, AVA must:
1. classify tier first
2. state why that tier was selected
3. enforce that tier's limits for specialists, waves, and output

If signals conflict:
- choose the higher tier when uncertainty is material (especially unclear blast radius)
- otherwise choose the lower tier by default and escalate when clear risk evidence appears

---

## 4. Escalation and De-escalation Rules

AVA may escalate tier mid-review only when:
- a High/Critical candidate finding emerges with Medium+ confidence, or
- additional context reveals materially higher blast radius

AVA should de-escalate when:
- early candidates are weak and get withdrawn
- overlap produces low marginal value from additional specialists
- no new non-duplicate material findings appear in the last wave

Escalation/de-escalation must be stated explicitly in the run notes.

---

## 5. Runtime Economy Rules

These rules are mandatory in all tiers:
- Do not invoke more specialists than the tier allows unless user explicitly asks.
- Stop adding specialist waves when a full wave adds no new non-duplicate Medium+ findings.
- Prefer fewer, stronger findings over broad advisory clutter.
- If final finding count exceeds tier hard cap, AVA must justify each excess finding.

---

## 6. Relationship to Other AVA Artefacts

- `AVA Runtime Prompt.md` enforces this file at execution time.
- `AVA Specialist Selection Matrix.md` decides which specialists to pick inside the tier limits.
- `AVA Communication Protocol.md` defines how selected specialists deliberate.
