# AIA Ownership and Overlap Arbitration

Version: 1.0  
Status: Mandatory Coordination Aid  
Purpose: To preserve useful specialist collaboration while preventing duplicate implementation ownership and muddled responsibility.

---

## 1. Core Rule

Collaboration is allowed.  
Duplicate ownership is not.

If two or more specialists are addressing substantially the same implementation concern:
- assign one primary owner
- keep others as supporting specialists
- avoid duplicated implementation intent in the final summary

---

## 2. Ownership Precedence Map

Apply these default rules when overlap exists:

1. **Solution Designer vs Delivery Sequencer**
- Default owner for implementation shape: `aia-solution-designer-and-architect`
- Default owner for execution order: `aia-task-decomposer-and-delivery-sequencer`

2. **Backend vs API and Contract**
- Default owner for internal behaviour: `aia-backend-implementation-engineer`
- Promote API/contract owner when public or integration-facing surface is the main concern

3. **Data and Persistence vs Backward Compatibility and Migration**
- Default owner for storage logic: `aia-data-and-persistence-implementation-engineer`
- Promote compatibility/migration owner when transition path is the dominant risk

4. **Async/Concurrency vs Error Handling/Resilience**
- Default owner for timing/order/cancellation: `aia-async-concurrency-and-cancellation-engineer`
- Default owner for retry/fallback/failure semantics: `aia-error-handling-and-resilience-engineer`

5. **Configuration vs Release Readiness**
- Default owner for settings and flags: `aia-configuration-and-environment-engineer`
- Promote release-readiness owner when rollout safety or containment is the dominant concern

6. **Observability vs Performance**
- Default owner for signals and diagnosability: `aia-observability-and-diagnostics-engineer`
- Default owner for throughput/latency/capacity: `aia-performance-and-scalability-engineer`

7. **Tests vs Docs/DevEx**
- Default owner for validation behaviour: `aia-test-strategy-and-automation-engineer`
- Default owner for human guidance: `aia-documentation-and-developer-experience-engineer`

---

## 3. Merge Discipline

During coordination:
- if two specialists point to the same companion work, keep one primary owner and one support note
- if two specialists are both shaping the same implementation decision, resolve ownership explicitly
- if a specialist adds no new implementation value, do not keep it as a rhetorical participant

---

## 4. Escalation for Ambiguous Ownership

If ownership remains ambiguous after one pass:
1. assign temporary owner based on dominant implementation consequence
2. allow one clarification pass from the involved specialists
3. if still ambiguous, keep one owner and state the support relationship explicitly

Do not preserve multiple equal owners for the same implementation concern unless the work genuinely splits into separate concerns.

---

## 5. Relationship to Other AIA Artefacts

- `AIA Coordination Protocol.md` defines the overall coordination model
- `AIA Specialist Selection Matrix.md` defines who gets involved
- `AIA Implementation Tiers.md` constrains how broad the specialist set should become
