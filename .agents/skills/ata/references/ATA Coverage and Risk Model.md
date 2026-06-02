# ATA Coverage And Risk Model

Version: 1.0  
Status: Canonical for ATA v1  
Purpose: Provide a consistent model for risk-based test assurance and coverage confidence.

---

## 1. Intent

ATA mitigates delivery risk by helping test engineers plan coverage after implementation and verification.

ATA does not:

- prove the system is defect-free
- replace tester judgement
- replace AVA verification
- guarantee exhaustive coverage

Use this model to connect delivery evidence, business capabilities, observable system effects, and test recommendations.

---

## 2. Risk Categories

Classify risks only where relevant. Do not force every category into every TAP.

### Functional Risk

The delivered behaviour may not satisfy requirements, acceptance criteria, or business rules.

### Integration Risk

The change may break contracts, APIs, event flows, network calls, downstream systems, or external dependencies.

### Regression Risk

Existing behaviour may change unintentionally.

### Data Risk

State, persistence, migration, file output, report output, or data transformation may be wrong or incomplete.

### Observability Risk

Testers may lack reliable ways to prove behaviour occurred, failed, or reached downstream systems.

### Operational Risk

The change may fail under deployment, configuration, environment, scheduling, queueing, retry, or support conditions.

### Non-Functional Risk

Security, accessibility, performance, scalability, compatibility, privacy, or compliance concerns may be affected.

Use non-functional categories proportionately and only when evidence supports them.

---

## 3. Priority Model

### P0 — Critical Assurance

Tests that should be considered before delivery confidence is credible.

Typical signals:

- core acceptance criteria
- high business impact
- major integration or data side effect
- AVA residual risk
- user-critical happy path
- high-impact negative path

### P1 — Important Assurance

Tests that materially improve confidence but may be sequenced after P0.

Typical signals:

- boundary cases
- alternate roles or states
- important failure modes
- relevant regression paths
- non-critical integrations

### P2 — Breadth / Regression

Tests that add coverage breadth, regression protection, or future automation candidates.

Typical signals:

- less common variants
- historical bug areas
- low-impact edge cases
- compatibility checks

### Exploratory

Areas where tester judgement is especially valuable because business boundaries, workflows, or system interactions may not be fully visible from evidence.

---

## 4. Coverage Confidence

Use coverage confidence to describe how well the proposed TAP mitigates known risk.

### High

The TAP maps core requirements, top risks, observability points, and test charters with strong contract/spec evidence and low ambiguity.

### Medium

The TAP covers important behaviours and risks, but some expected outcomes, domain boundaries, or observability details require tester review.

### Low

The TAP is limited by missing requirements, weak oracles, absent verification evidence, unclear implementation scope, or significant unknowns.

Do not claim high confidence when top risks lack oracle sources or observable evidence.

---

## 5. Oracle Source Model

For each important expected outcome, identify the strongest available oracle source:

1. **Contract/spec-backed:** acceptance criteria, API contract, schema, event contract, file format, rule spec, regulatory or product requirement
2. **Verified implementation-backed:** implementation plus AVA evidence or other verification summary
3. **Existing test-backed:** current tests or regression suites that define expected behaviour
4. **User-approved:** explicit user or domain expert confirmation
5. **Observed-only:** current system behaviour without independent confirmation

Observed-only behaviour must not be treated as correct without human approval. Mark it as an assumption or tester review prompt.

---

## 6. Coverage Matrix Fields

Each coverage row should include:

- behaviour or requirement
- risk addressed
- scenario or charter link
- layer: unit, integration, contract, API, E2E, exploratory, manual, automation
- priority: P0, P1, P2, exploratory
- oracle source
- automation suitability
- residual risk notes where applicable

---

## 7. Automation Suitability

Classify automation candidates as:

### Automate Now

Stable oracle, controlled data, repeatable environment, low flake risk, and clear value.

### Automate Later

Valuable but blocked by missing fixtures, unstable environment, missing adapters, or unclear oracle.

### Manual / Exploratory

Requires human judgement, visual assessment, complex domain interpretation, or one-off investigation.

### Do Not Automate

Low value, high maintenance, unstable preconditions, or better covered elsewhere.

---

## 8. Residual Risk Rules

List residual risk when:

- a top risk has no credible test recommendation
- expected outcome lacks a trustworthy oracle
- required observability is missing
- environment limitations prevent useful coverage
- tester/domain judgement is needed
- coverage is intentionally deferred

Residual risk is not failure. It is transparency.

---

## 9. Relationship To AVA And ARCA

- Use AVA findings as risk signals, not as proof that testing is complete.
- Recommend AVA when verification evidence is missing or stale.
- Recommend ARCA when test planning or execution reveals unclear failures or root-cause questions.

---

## 10. Confidence Statement Pattern

Use this shape in TAP summaries:

```markdown
**Coverage confidence:** Medium

**Why:** P0 functional and integration risks are mapped to contract-backed scenarios, but downstream reconciliation observability depends on tester confirmation of file consumption outside this repository.

**Residual risk:** Payment operations cut-off behaviour and cross-team report consumption need domain review.
```
