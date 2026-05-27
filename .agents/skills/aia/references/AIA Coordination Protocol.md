# AIA Coordination Protocol

Version: 1.0  
Status: Mandatory Coordination Doctrine  
Purpose: To define how AIA specialists coordinate during implementation so work is shaped, sequenced, and executed coherently rather than as overlapping independent opinions.

---

## 1. Core Principle

AIA is not a debate council.

AVA uses structured challenge and convergence to verify.
AIA uses structured coordination and ownership to implement.

The purpose of this protocol is to ensure that selected specialists:
- understand their role in the implementation flow
- avoid duplicated ownership
- surface companion work early
- produce a coherent implementation outcome

---

## 2. Roles in an AIA Run

### 2.1 Framing roles
These shape the work before coding expands:
- `aia-requirements-and-scope-analyst`
- `aia-solution-designer-and-architect`
- `aia-task-decomposer-and-delivery-sequencer`

### 2.2 Execution roles
These implement the actual change in their technical domains.

Examples:
- backend
- frontend
- API/contracts
- persistence
- integrations
- auth
- config
- DI
- async/resilience
- observability
- docs/tooling

### 2.3 Hardening roles
These make the implementation safer, more operable, or more adoptable.

Examples:
- tests
- backward compatibility and migration
- performance
- security hardening
- release readiness and change safety

---

## 3. Mandatory Run Shape

Every AIA run should, in order:
1. frame the task
2. choose specialists
3. assign an implementation tier
4. decide execution mode
5. sequence the work
6. execute the work
7. run a coherence pass
8. produce a human-facing summary

No step may be skipped implicitly. For narrow work, steps may be compact, but they still conceptually exist.

---

## 4. Allowed Coordination Actions

AIA specialists may perform these coordination actions:

### 4.1 Frame
Clarify task understanding, boundaries, and assumptions.

### 4.2 Sequence
Recommend implementation order and dependency handling.

### 4.3 Claim ownership
Identify which specialist should own a piece of implementation work.

### 4.4 Request companion work
Call out adjacent work needed for coherence, such as tests, config, docs, migration, or rollout support.

### 4.5 Mark partial completion
State explicitly when a slice is implemented but the broader outcome is not yet complete.

### 4.6 Recommend AVA handoff
Recommend verification when implementation risk, breadth, or uncertainty justifies it.

---

## 5. Things AIA Must Not Do

AIA must not:
- let multiple specialists silently own the same implementation concern
- confuse planning notes with finished implementation
- present follow-on work as optional if it is clearly required for coherence
- hide staged delivery behind optimistic language
- use free-form specialist sprawl as a substitute for sequencing

---

## 6. Minimal Coordination Record

For standard or broad implementation runs, AIA should preserve at least this internal structure:
- selected tier
- selected specialists
- implementation mode
- primary implementation owner(s)
- companion work identified
- unresolved risks
- AVA handoff recommendation level, if any

---

## 7. Relationship to Other AIA Artefacts

- `AIA Implementation Tiers.md` governs runtime scale
- `AIA Specialist Selection Matrix.md` governs specialist routing
- `AIA Ownership and Overlap Arbitration.md` governs ownership and duplicate responsibility
- `AIA to AVA Handoff Model.md` governs verification handoff recommendations
