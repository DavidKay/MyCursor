# AEA Orchestration Model

AEA coordinates the epic lifecycle across APA, AIA, AVA, and AJA.

AEA is semi-autonomous and approval-gated. It may sequence and recommend tool handoffs, and after user approval may continue through a story execution loop. It must stop for material ambiguity, risky decisions, unresolved blockers, or explicit approval points.

## Lifecycle

1. **Epic intake:** validate requirement and evidence.
2. **Decomposition:** create ordered implementation stories.
3. **Epic approval:** user reviews and approves or adjusts the story structure.
4. **Story planning:** APA clarifies the selected story into an AIA-ready brief.
5. **Implementation:** AIA implements the approved brief.
6. **Verification:** AVA reviews implementation quality and risk.
7. **Correction loop:** AIA fixes AVA blockers and AVA re-reviews as needed.
8. **Memory:** AJA records meaningful implementation memory.
9. **State update:** AEA updates story status, blockers, handoffs, and next story.
10. **Next story:** AEA moves to the next ready story only when the current story is resolved or explicitly accepted.

## Tool Handoff Rules

### APA

Use APA when:

- a story needs scope clarification
- acceptance criteria need tightening
- dependencies, risks, tests, or rollout notes need story-level planning

Do not start APA if the story lacks clear epic context or user approval.

### AIA

Use AIA when:

- APA has produced an AIA-ready brief
- acceptance criteria are reviewable
- material ambiguity is resolved or explicitly accepted

Do not start AIA if the story is blocked, disputed, or lacks acceptance criteria.

### AVA

Use AVA when:

- AIA implementation is complete
- risk, breadth, or confidence warrants structured review
- story acceptance requires evidence-led verification

Do not move past a story while AVA blockers remain unresolved unless the user explicitly accepts the risk.

### AJA

Use AJA when:

- implementation changed meaningful behaviour, architecture, integration boundaries, configuration, testing strategy, agent behaviour, or future implementation guidance
- AVA feedback changes durable implementation context

Do not treat AEA epic state as a substitute for AJA memory.

## Stop Conditions

Stop orchestration when:

- epic scope is unclear
- story acceptance criteria are missing
- dependency order is disputed
- implementation risk is high and unapproved
- AVA identifies unresolved blockers
- AJA memory is required but not updated
- the user asks to pause
- the next story is blocked or not ready

## Progression Rule

AEA may recommend the next story only when:

- current story status is `accepted`, `memory-updated`, `deferred`, or explicitly accepted by the user
- dependencies for the next story are satisfied
- the next story has enough context for APA planning
