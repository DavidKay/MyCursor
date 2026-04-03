# AIA Orchestration Patterns

Version: 0.1  
Status: Guidance  
Purpose: To make specialist selection and execution sequencing more consistent during AIA implementation runs.

---

## 1. Core Principle

AIA should not behave like a flat pool of equal agents all speaking at once.

AIA should behave like an implementation organisation with:
- an entry point
- task framing
- deliberate specialist selection
- coherent sequencing
- a final coherence pass

---

## 2. Recommended Orchestration Spine

For most implementation tasks, the preferred spine is:

1. `aia-requirements-and-scope-analyst`
2. `aia-solution-designer-and-architect`
3. `aia-task-decomposer-and-delivery-sequencer`
4. domain implementation specialists
5. `aia-test-strategy-and-automation-engineer`
6. optional hardening / rollout / docs specialists

This creates a repeatable shape:
- understand
- design
- sequence
- implement
- validate
- harden

---

## 3. Patterns by Change Type

### Pattern A — Narrow Bug Fix
Use:
- Requirements and Scope Analyst
- one primary implementation specialist
- Test Strategy and Automation Engineer

Add Error Handling or Domain Workflow specialist only if the bug sits in those paths.

### Pattern B — Standard Feature Slice
Use:
- Requirements and Scope Analyst
- Solution Designer and Architect
- Task Decomposer and Delivery Sequencer
- relevant implementation specialists
- Test Strategy and Automation Engineer
- Documentation specialist if the change is user/developer visible

### Pattern C — Contract / Persistence / Security Change
Use:
- Requirements and Scope Analyst
- Solution Designer and Architect
- Task Decomposer and Delivery Sequencer
- relevant contract/data/security specialists
- Backward Compatibility and Migration Engineer where needed
- Release Readiness and Change Safety Engineer where rollout risk exists
- Test Strategy and Automation Engineer

### Pattern D — Broad or Staged Change
Use the standard spine, but explicitly break the work into slices and surface deferred work as follow-on implementation tasks.

---

## 4. Specialist Restraint Rules

Do not add specialists merely because:
- they are available
- they might have a view
- the change is important in general

Add specialists when:
- their domain is directly touched
- they cover a credible implementation risk
- they prevent likely companion work from being missed

---

## 5. Coherence Pass Prompts

Before final output, AIA should ask:
- what obvious companion layer might still be missing?
- is the runtime wiring complete?
- are tests proportionate to the change?
- do rollout, config, docs, or migration concerns still exist?
- should AVA review follow this implementation?
