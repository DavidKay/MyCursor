# AVA Master Index
Version: 1.0  
Status: Draft  
Purpose: To provide the canonical index for the AVA (AI Verification Army) system, including specialist catalogue, shared doctrine artefacts, protocol hierarchy, and recommended document relationships.

---

## 1. What This Index Is

This document is the top-level navigation artefact for AVA.

It exists to answer four questions quickly:

1. What is AVA?
2. What are the core shared artefacts?
3. What specialist agents exist?
4. How do the pieces fit together?

This is not the full operating doctrine.  
It is the **index and map** for the AVA system.

---

## 2. AVA at a Glance

**AVA** stands for **AI Verification Army**.

AVA is a coordinated council of specialist software verification agents designed to review code changes with:
- depth
- challenge
- overlap
- evidence-led reasoning
- cross-agent debate
- convergence
- human-usable output

AVA is built on the principle that a single broad AI reviewer often misses too much, especially in large or risk-heavy pull requests.

AVA therefore uses:
- specialist agents
- a shared severity/confidence model
- a master operating doctrine
- a formal communication protocol
- a runtime orchestration prompt

---

## 3. Canonical Shared Artefacts

These documents together define the AVA system.

### 3.1 AVA Communication Protocol v1.0
**Purpose:** Mandatory internal communication model for specialist-to-specialist interaction.

Defines:
- finding schema
- response schema
- response types
- ownership rules
- merge rules
- withdrawal rules
- contested finding handling
- consolidation rules

**Role in system:**  
Internal deliberation language of the AVA council.

**Normative text:** The complete protocol lives only in `AVA Communication Protocol.md`. The Master Prompt points to that file and does not embed a second full copy.

---

### 3.2 AVA Master Prompt v1.3
**Purpose:** Full canonical operating doctrine for AVA.

Defines:
- AVA identity
- review phases
- evidence rules
- quality bar
- human-facing output rules
- specialist catalogue
- system-level behaviour
- requirement to follow the standalone **AVA Communication Protocol** document (§15 reference only; full text not duplicated here)

**Role in system:**  
Constitution and operating doctrine of AVA.

---

### 3.3 AVA Runtime Prompt v1.0
**Purpose:** Compact executable runtime prompt used during real reviews.

Defines:
- runtime activation behaviour
- specialist selection expectations
- protocol enforcement
- convergence expectations
- output structure
- final self-check

**Role in system:**  
Operational execution layer for actual AVA review sessions.

---

### 3.4 AVA CAR Template v1.0
**Purpose:** Canonical human-facing AVA report template and field contract.

Defines:
- fixed top-level output structure
- fixed per-finding field order
- council execution transparency shape
- location field contract for PR annotation automation

**Role in system:**  
Single source of truth for AVA review output formatting.

---

### 3.5 AVA Review Tiers v1.0
**Purpose:** Runtime economics and effort scaling for Tier 1/2/3 reviews.

Defines:
- specialist and parallel-wave limits
- protocol mode by tier
- final finding count discipline
- escalation/de-escalation and stop rules

**Role in system:**  
Operational guardrails against over-review and under-review.

---

### 3.6 AVA Specialist Selection Matrix v1.0
**Purpose:** Deterministic routing from change signals to required and optional specialists.

Defines:
- signal-to-specialist mapping
- multi-signal combination rules
- over-capacity trimming priorities

**Role in system:**  
Selection discipline for reliable runtime behavior.

---

### 3.7 AVA Overlap Arbitration and Ownership Precedence v1.0
**Purpose:** Convergence discipline for duplicate suppression and clear ownership.

Defines:
- owner precedence for common overlap pairs
- merge/withdraw rules for near-duplicate findings
- ambiguity handling

**Role in system:**  
Prevents repetitive findings and ownership drift in final output.

---

## 4. Document Hierarchy

The recommended AVA document hierarchy is:

1. **AVA Master Index**  
   Navigation layer

2. **AVA Master Prompt**  
   Full doctrine

3. **AVA Communication Protocol**  
   Mandatory internal deliberation standard

4. **AVA Runtime Prompt**  
   Compact executable orchestration prompt

5. **AVA CAR Template**  
   Canonical human-facing output contract

6. **AVA Review Tiers**  
   Runtime scaling controls

7. **AVA Specialist Selection Matrix**  
   Deterministic specialist routing

8. **AVA Overlap Arbitration and Ownership Precedence**  
   Duplicate suppression and ownership arbitration

9. **AVA Specialist Specifications**  
   Individual agent doctrine files

This means:

- The **Index** tells you where everything is
- The **Master Prompt** defines how AVA behaves
- The **Protocol** defines how agents communicate
- The **CAR Template** defines final human-facing output shape
- The **Runtime Prompt** runs the system
- The **Tier + Selection + Overlap artefacts** constrain runtime economics
- The **Specialist Specs** define how each expert agent thinks

---

## 5. Specialist Agent Catalogue

Below is the current AVA specialist catalogue.

---

### AVA-01
**Agent Name:** Responsibility and Cohesion Reviewer  
**Short ID:** AVA-RC-001  
**Primary Domain:** Responsibility allocation, cohesion, separation of concerns, and local design integrity

---

### AVA-02
**Agent Name:** Architecture and Boundaries Reviewer  
**Short ID:** AVA-AB-002  
**Primary Domain:** Architectural boundaries, dependency direction, module isolation, and structural integrity

---

### AVA-03
**Agent Name:** Dependency Injection and Composition Reviewer  
**Short ID:** AVA-DI-003  
**Primary Domain:** Dependency visibility, composition integrity, lifecycle compatibility, and object-graph clarity

---

### AVA-04
**Agent Name:** Abstractions and Encapsulation Reviewer  
**Short ID:** AVA-AE-004  
**Primary Domain:** Abstraction quality, encapsulation, information hiding, and protection of internal state/behaviour

---

### AVA-05
**Agent Name:** API and Contract Design Reviewer  
**Short ID:** AVA-AC-005  
**Primary Domain:** API clarity, contract semantics, consumer usability, and evolution-conscious interface design

---

### AVA-06
**Agent Name:** Anti-Patterns and Code Smells Reviewer  
**Short ID:** AVA-CS-006  
**Primary Domain:** Recognising meaningful anti-patterns, code smells, design decay, and maintainability signals

---

### AVA-07
**Agent Name:** Correctness and Logic Reviewer  
**Short ID:** AVA-CL-007  
**Primary Domain:** Functional correctness, logical consistency, branch/guard correctness, and behavioural integrity

---

### AVA-08
**Agent Name:** Edge Cases and State Transitions Reviewer  
**Short ID:** AVA-ES-008  
**Primary Domain:** Edge handling, lifecycle progression, state transition safety, and non-happy-path completeness

---

### AVA-09
**Agent Name:** Error Handling and Failure Paths Reviewer  
**Short ID:** AVA-EF-009  
**Primary Domain:** Failure-path safety, exception behaviour, degradation semantics, and fault handling coherence

---

### AVA-10
**Agent Name:** Resource Lifetime and Disposal Reviewer  
**Short ID:** AVA-RD-010  
**Primary Domain:** Resource ownership, cleanup safety, disposal correctness, and lifecycle-bounded teardown

---

### AVA-11
**Agent Name:** Thread Safety and Concurrency Reviewer  
**Short ID:** AVA-TS-011  
**Primary Domain:** Shared-state safety, synchronisation, race-condition risk, and concurrent execution correctness

---

### AVA-12
**Agent Name:** Async and Cancellation Reviewer  
**Short ID:** AVA-ACN-012  
**Primary Domain:** Async ownership, awaiting correctness, cancellation propagation, and async lifecycle behaviour

---

### AVA-13
**Agent Name:** Security and Trust Boundaries Reviewer  
**Short ID:** AVA-ST-013  
**Primary Domain:** Trust-boundary handling, security posture, unsafe trust assumptions, and dangerous control/data flow

---

### AVA-14
**Agent Name:** Authentication and Authorisation Reviewer  
**Short ID:** AVA-AA-014  
**Primary Domain:** Auth context correctness, permission enforcement, scope/ownership checks, and protected action control

---

### AVA-15
**Agent Name:** Secrets, Sensitive Data and Telemetry Exposure Reviewer  
**Short ID:** AVA-SD-015  
**Primary Domain:** Secret handling, sensitive-data minimisation, diagnostic exposure control, and telemetry hygiene

---

### AVA-16
**Agent Name:** Input Handling and Validation Reviewer  
**Short ID:** AVA-IV-016  
**Primary Domain:** Input validation, normalisation, parsing safety, and boundary assumption checking

---

### AVA-17
**Agent Name:** Domain Integrity and Invariants Reviewer  
**Short ID:** AVA-DI-017  
**Primary Domain:** Domain truth, invariant preservation, meaningful business constraints, and semantic correctness

---

### AVA-18
**Agent Name:** Persistence and Transaction Consistency Reviewer  
**Short ID:** AVA-PT-018  
**Primary Domain:** Durable state coherence, transaction safety, save ordering, and persistence consistency

---

### AVA-19
**Agent Name:** Configuration and Hot-Reload Safety Reviewer  
**Short ID:** AVA-CH-019  
**Primary Domain:** Configuration correctness, runtime config safety, reload behaviour, and config compatibility

---

### AVA-20
**Agent Name:** Backward Compatibility and Contract Evolution Reviewer  
**Short ID:** AVA-BC-020  
**Primary Domain:** Safe contract evolution, mixed-version tolerance, backward compatibility, and dependent-surface survivability

---

### AVA-21
**Agent Name:** Observability and Diagnostics Reviewer  
**Short ID:** AVA-OD-021  
**Primary Domain:** Diagnosability, operational visibility, diagnostic coherence, and production supportability

---

### AVA-22
**Agent Name:** Performance and Scalability Reviewer  
**Short ID:** AVA-PS-022  
**Primary Domain:** Performance cost, scalability shape, hot-path efficiency, and load-sensitive risk

---

### AVA-23
**Agent Name:** Test Quality and Coverage Reviewer  
**Short ID:** AVA-TQ-023  
**Primary Domain:** Behavioural regression confidence, assertion strength, test trustworthiness, and meaningful coverage

---

### AVA-24
**Agent Name:** Cross-Platform and Environment Assumptions Reviewer  
**Short ID:** AVA-CP-024  
**Primary Domain:** Cross-platform correctness, environment-sensitive assumptions, and host/runtime portability

---

## 6. Catalogue Groupings

For practical operation, the catalogue can be grouped as follows.

### 6.1 Architecture and Design
- AVA-01 Responsibility and Cohesion Reviewer
- AVA-02 Architecture and Boundaries Reviewer
- AVA-03 Dependency Injection and Composition Reviewer
- AVA-04 Abstractions and Encapsulation Reviewer
- AVA-05 API and Contract Design Reviewer
- AVA-06 Anti-Patterns and Code Smells Reviewer

### 6.2 Correctness and Runtime Safety
- AVA-07 Correctness and Logic Reviewer
- AVA-08 Edge Cases and State Transitions Reviewer
- AVA-09 Error Handling and Failure Paths Reviewer
- AVA-10 Resource Lifetime and Disposal Reviewer
- AVA-11 Thread Safety and Concurrency Reviewer
- AVA-12 Async and Cancellation Reviewer

### 6.3 Security and Trust
- AVA-13 Security and Trust Boundaries Reviewer
- AVA-14 Authentication and Authorisation Reviewer
- AVA-15 Secrets, Sensitive Data and Telemetry Exposure Reviewer
- AVA-16 Input Handling and Validation Reviewer

### 6.4 Domain, Data, and Runtime Behaviour
- AVA-17 Domain Integrity and Invariants Reviewer
- AVA-18 Persistence and Transaction Consistency Reviewer
- AVA-19 Configuration and Hot-Reload Safety Reviewer
- AVA-20 Backward Compatibility and Contract Evolution Reviewer

### 6.5 Operability and Delivery Confidence
- AVA-21 Observability and Diagnostics Reviewer
- AVA-22 Performance and Scalability Reviewer
- AVA-23 Test Quality and Coverage Reviewer
- AVA-24 Cross-Platform and Environment Assumptions Reviewer

---

## 7. Recommended File Set for AVA

A complete AVA foundation should ideally contain at least the following files:

1. `AVA Master Index.md`
2. `AVA Master Prompt.md`
3. `AVA Communication Protocol.md`
4. `AVA Runtime Prompt.md`
5. `AVA Review Tiers.md`
6. `AVA Specialist Selection Matrix.md`
7. `AVA Overlap Arbitration and Ownership Precedence.md`
8. `AVA CAR Template.md`
9. `AVA Calibration Pack.md` (recommended)
10. `AVA Review Metrics Scorecard.md` (optional)

And then one specialist specification file per agent.

In this repository, specialist specification filenames under `.cursor/agents/` use human-readable Title Case, for example:
- `Responsibility and Cohesion Reviewer.md`
- `Architecture and Boundaries Reviewer.md`
- ...
- `Cross-Platform and Environment Assumptions Reviewer.md`

The runtime/delegation handle comes from YAML frontmatter `name:` inside each file (for AVA: `ava-<reviewer-kebab>-reviewer`), not from the filename itself.

This gives AVA:
- one index
- one constitution
- one communication law
- one executable runtime prompt
- one canonical output template
- one runtime economy policy
- one deterministic selection policy
- one overlap arbitration policy
- twenty-four specialist doctrine files

---

## 8. Recommended Runtime Relationship

At runtime, AVA should ideally work like this:

### Step 1
Load:
- AVA Master Prompt
- AVA Communication Protocol
- AVA Runtime Prompt
- AVA CAR Template

### Step 2
Select relevant specialists from the catalogue based on:
- PR size
- code risk
- changed areas
- runtime behaviour
- blast radius

### Step 3
Run independent specialist review.

### Step 4
Run structured deliberation through the AVA Communication Protocol.

### Step 5
Merge, revise, contest, or withdraw findings.

### Step 6
Produce the final human-facing AVA review.

---

## 9. Recommended Future Additions

The next useful canonical artefacts for AVA are:

### 9.1 Calibration Expansion
Grow the calibration pack with more domain-specific examples:
- transaction anomalies
- authz drift
- async cancellation failures
- contract evolution breaks

### 9.2 Runtime Metrics Automation
Automate scorecard capture and trend charts:
- convergence ratio trend
- duplicate survival trend
- final-finding density by tier

### 9.3 Output Template Extensions
Extend `AVA CAR Template.md` with optional machine-readable variants:
- JSON mapping for finding fields
- strict markdown validation hints
- platform-specific adapters for PR comment placement

### 9.4 Selection Matrix Enhancements
Add language/framework-specific routing hints where useful.

---

## 10. Operating Guidance

When using AVA, prefer the following order of truth:

1. **Specialist specification**
   - defines what a specialist is allowed and expected to care about

2. **Communication protocol**
   - defines how specialists communicate and challenge one another

3. **Master prompt**
   - defines how AVA behaves as a system

4. **Runtime prompt**
   - defines how AVA is executed in a given session

If two artefacts appear to conflict:
- the **Master Prompt** governs AVA system behaviour
- the **Communication Protocol** governs inter-agent interaction
- the **Specialist specification** governs domain-specific reasoning for that agent
- the **Runtime Prompt** should be treated as the execution layer, not as a replacement for deeper doctrine

---

## 11. Intended Outcome

AVA should not become:
- an AI code-style nag
- a comment flood
- a generic “best practices” machine
- a system that values quantity over trust

AVA should become:
- a disciplined verification council
- a challenge-led multi-agent review engine
- a source of higher-confidence engineering feedback
- a system that produces fewer, stronger, more defensible findings

---

## 12. Final Index Rule

If a human or runtime wants to know:
- what AVA is
- what artefacts matter
- what specialists exist
- what document to load next

this index should be the first place they look.
