# ACA Audit Rubric

Use this rubric to identify context that makes A*A agents load, reason over, or preserve more guidance than the task requires.

ACA's standard is not brevity at all costs. Necessary depth, safety guidance, approval gates, and tool boundaries should remain available, but should live in the right artifact and load only when relevant.

## Finding Categories

### Duplication

The same instruction, doctrine, command behavior, or output requirement appears in multiple places without a clear reason.

Recommended actions:

- keep the canonical version
- replace repeats with references
- merge near-duplicates when they serve the same trigger
- preserve deliberate redundancy only when it protects safety or discoverability

### Contradiction

Two artifacts give incompatible instructions, boundaries, approval gates, or output expectations.

Recommended actions:

- identify the canonical source
- reconcile the affected artifacts
- document intentional deviations
- recommend AOA or AVA review when safety or tool behavior changes

### Overloaded Rule

A `.mdc` rule carries heavy doctrine, broad instructions, or unrelated triggers that cause excessive context to load.

Recommended actions:

- keep the rule as a lightweight retrieval nudge
- move heavy detail into skill references
- narrow the description to accurate trigger conditions
- preserve `alwaysApply: false` unless an ARA-style exception is explicitly justified

### Misplaced Doctrine

Detailed guidance lives in a command, rule, README section, or memory entry when it should live in a skill reference or contract.

Recommended actions:

- move durable workflow detail into references
- keep commands as thin wrappers
- keep memory focused on what changed and why
- keep docs focused on overview and navigation

### Unclear Trigger

The artifact does not make it clear when the tool should be used, when it should not be used, or which command should be invoked.

Recommended actions:

- add or sharpen use cases and non-goals
- make handoffs to AIA, AVA, AJA, AOA, ARA, APA, or AEA explicit
- remove vague trigger phrases that match unrelated work

### Boundary Overlap

Two or more tools appear to own the same task without a routing rule.

Recommended actions:

- define primary ownership
- add handoff guidance
- preserve collaboration points without making optional tools mandatory
- recommend AOA validation when tool contracts need updates

### Stale Guidance

Guidance no longer matches current platform conventions, files, commands, or memory.

Recommended actions:

- update the stale artifact
- remove obsolete references when safe
- add AJA memory if future agents need to know the convention changed

### Unnecessary Always-On Load

Context loads for ordinary chats even though it is only needed for explicit tool workflows.

Recommended actions:

- change the rule to intelligent application when appropriate
- preserve ARA-style always-on exceptions only with explicit justification
- move heavy always-on content into opt-in skills or references

### Missing Routing

The artifact identifies a problem but does not tell the agent which A*A tool should handle adjacent work.

Recommended actions:

- add concise handoff rules
- avoid requiring unrelated tools as runtime dependencies
- recommend next commands only when useful

### Missing Preservation Context

The artifact is long or repetitive, but the audit does not yet identify which parts are essential.

Recommended actions:

- do not trim yet
- ask for or gather more evidence
- separate useful depth from removable duplication before editing

## Severity

- **Critical:** Context issue can cause unsafe behavior, lost approval gates, wrong tool invocation, or materially incorrect platform guidance.
- **High:** Context issue causes repeated misrouting, contradictory behavior, or significant unnecessary context load across common workflows.
- **Medium:** Context issue creates avoidable duplication, unclear boundaries, or heavier-than-needed loading in specific workflows.
- **Low:** Context issue is minor wording duplication, small stale phrasing, or an optional clarity improvement.

## Confidence

- **High:** Finding is directly supported by specific artifact content and the recommended fix is clear.
- **Medium:** Finding is supported by artifact content, but the right fix depends on user preference or adjacent context.
- **Low:** Finding is plausible but evidence is incomplete; treat as an observation or follow-up, not a firm defect.

## Preservation Rules

Before recommending removal, ACA must decide whether the content is:

- safety-critical
- an approval gate
- a tool boundary
- a durable contract field
- a user-visible output requirement
- a memory-worthy convention
- a discoverability aid

Prefer moving or consolidating useful content over deleting it. Delete only when the content is obsolete, contradicted by the canonical source, or duplicated without distinct value.

## Recommended Actions

Use one of these actions for each finding:

- **Keep:** Context is useful and appropriately placed.
- **Shorten:** Context is useful but too verbose for its artifact.
- **Move:** Context is useful but belongs in another artifact type.
- **Merge:** Context overlaps with another artifact and should share a canonical source.
- **Remove:** Context is obsolete, contradictory, or unnecessary.
- **Clarify:** Context needs sharper triggers, boundaries, or handoffs.
- **Defer:** Evidence is insufficient or the fix needs broader platform agreement.
