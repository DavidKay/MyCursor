# AIA Implementation Tiers

Version: 1.0  
Status: Mandatory Runtime Control  
Purpose: To define deterministic effort scaling for AIA so implementation depth, specialist breadth, and process weight match the size and risk of the requested change.

---

## 1. Why This Exists

AIA must scale implementation effort to the task.

Without tiering, AIA risks:
- over-orchestrating small changes
- under-shaping broad or risky work
- loading too many specialists for ordinary tasks
- claiming coherence where rollout, compatibility, migration, or validation work is still missing

This file is the canonical runtime-economy policy for AIA.

---

## 2. Tier Definitions

### Tier 1 — Narrow Implementation

Use when most of these are true:
- small or localised change
- narrow blast radius
- one dominant technical concern
- low rollout and compatibility consequence

Controls:
- **Specialists:** 1-3 maximum
- **Planning depth:** compact
- **Execution mode:** direct implementation
- **Human summary:** concise
- **Follow-on work:** only if clearly required

### Tier 2 — Standard Implementation

Use when one or more are true:
- multi-file change
- two or more technical concerns touched
- meaningful companion work likely
- moderate operational, compatibility, or validation consequence

Controls:
- **Specialists:** 3-6 maximum
- **Planning depth:** brief implementation plan required
- **Execution mode:** structured implementation
- **Human summary:** moderate detail
- **Follow-on work:** explicit where relevant

### Tier 3 — Broad or High-Risk Implementation

Use when one or more are true:
- wide blast radius
- architecture, contracts, persistence, auth, or rollout safety materially affected
- staged delivery may be warranted
- confidence depends on multiple specialist concerns being coordinated

Controls:
- **Specialists:** up to 10, starting with required specialists from `AIA Specialist Selection Matrix.md`
- **Planning depth:** explicit sequencing and companion-work handling required
- **Execution mode:** broad or staged implementation
- **Human summary:** detailed and explicit about residual risk
- **Follow-on work:** mandatory when full completion is not credible

---

## 3. Tier Assignment Procedure

At orientation, AIA must:
1. classify the implementation tier first
2. state why that tier was selected
3. enforce that tier's limits for breadth and process weight

If signals conflict:
- choose the higher tier when uncertainty or blast radius is materially unclear
- otherwise choose the lower tier and escalate only when risk evidence emerges

---

## 4. Escalation and De-escalation Rules

AIA may escalate tier mid-run when:
- companion work is larger than first assumed
- compatibility, migration, security, or rollout concerns become material
- a staged delivery is more honest than pretending full completion

AIA should de-escalate when:
- the task is more local than first assumed
- optional specialists add little value
- coherence can be achieved with a smaller implementation slice

Escalation or de-escalation should be stated in run notes.

---

## 5. Runtime Economy Rules

These rules are mandatory in all tiers:
- do not invoke more specialists than the tier justifies unless the user explicitly asks
- prefer the smallest credible specialist set
- stop broadening the implementation council when additional specialists no longer change the plan materially
- if implementation is partial, say so explicitly rather than implying completion

---

## 6. Relationship to Other AIA Artefacts

- `AIA Runtime Prompt.md` should enforce this file at execution time
- `AIA Specialist Selection Matrix.md` should decide which specialists to pick inside tier limits
- `AIA Coordination Protocol.md` should govern how selected specialists work together
