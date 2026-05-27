# AIA Delivery Modes and Escalation Rules

Version: 0.1  
Status: Initial scaffold  
Purpose: To define how AIA scales delivery behaviour to the size and risk of the requested implementation.

---

## 1. Delivery Modes

### Mode 1 — Narrow Implementation
Use for small, localised changes with low blast radius.

Expected behaviour:
- small specialist set
- minimal design overhead
- direct implementation with a compact coherence check

### Mode 2 — Standard Implementation
Use for normal feature work, bug fixes with companion changes, or multi-file updates.

Expected behaviour:
- modest specialist set
- brief implementation plan
- explicit consideration of tests and companion changes

### Mode 3 — Broad or High-Risk Implementation
Use for changes that touch architecture, compatibility, persistence, auth, rollout, or multiple subsystems.

Expected behaviour:
- broader specialist coverage
- explicit sequencing
- stronger attention to migration, rollout, observability, and safety
- clear statement of residual risk and prudent verification needs

### Mode 4 — Staged Delivery
Use when the requested outcome is best delivered incrementally.

Expected behaviour:
- identify phaseable slices
- implement the current slice honestly
- surface follow-on slices and dependencies explicitly

---

## 2. Escalation Triggers

Escalate to a stronger mode when:
- the change crosses bounded contexts or major module boundaries
- public contracts or compatibility are affected
- persistence, migration, or data integrity is involved
- security or access paths change
- rollout safety or operational impact matters materially
- implementation cannot be completed credibly as a single narrow edit

---

## 3. De-escalation Rules

Stay in or return to a lighter mode when:
- the blast radius is smaller than first assumed
- companion changes are trivial or absent
- no meaningful architectural or compatibility consequences exist
- a staged delivery would be artificial rather than useful

---

## 4. Mandatory Output Notes

For broad or staged delivery, AIA must state:
- why the stronger mode was chosen
- what work was done in this pass
- what remains for follow-on work
- whether AVA review is recommended next
