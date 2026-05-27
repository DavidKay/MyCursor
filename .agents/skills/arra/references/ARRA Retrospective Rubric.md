# ARRA Retrospective Rubric

Use this rubric to classify retrospective findings from completed agent work. ARRA findings should be evidence-backed, scoped to the named target, and routed to the right A*A owner.

## Severity

- **Critical:** A platform pattern likely causes unsafe routing, missing approval, repeated major context waste, or invalid tool ownership across future tasks.
- **High:** A recurring or high-impact issue caused significant unnecessary context, missed required context, wrong tool selection, or avoidable rework.
- **Medium:** A bounded issue caused extra context, delayed handoff, unclear command use, or incomplete memory but did not invalidate the task.
- **Low:** A clarity, naming, documentation, or consistency issue that could improve future routing or reduce small context overhead.
- **Info:** A useful pattern to preserve, an observation without immediate action, or a speculative opportunity needing more evidence.

## Confidence

- **High:** directly supported by transcript, plan, diff, command, memory entry, or explicit user statement.
- **Medium:** supported by multiple indirect signals or partial evidence.
- **Low:** plausible but based on limited evidence; treat as a hypothesis or follow-up question.

## Categories

### Unnecessary Context

The agent loaded or inspected material not needed for the task outcome.

Evidence examples:

- broad repository reads for a narrow target
- loading unrelated tool doctrine
- reading full reference sets before target/tier selection
- repeating context already available in a summary or plan

Recommended owner:

- ARRA for retrospective finding and improvement plan
- ACA if the issue is platform context duplication or overloaded guidance
- AIA if implementation is needed to change tooling behaviour

### Missing Context

The agent lacked material context that would have improved correctness, routing, or speed.

Evidence examples:

- missing plan, memory, rule, transcript excerpt, domain invariant, or approval record
- avoidable rework caused by not checking existing guidance
- unclear final result because evidence was not captured

Recommended owner:

- ARRA for retrospective finding
- AJA when durable memory should be recorded or improved
- AOA when a tool contract should require that evidence

### Stale Or Duplicated Context

Guidance was outdated, repeated, contradictory, or scattered enough to cause confusion.

Evidence examples:

- commands and skills disagree
- memory conflicts with current platform conventions
- references repeat heavy doctrine that should be moved or summarized

Recommended owner:

- ACA for platform context audit and trim planning
- AOA for tool-contract or template changes
- AJA for durable memory correction

### Context Loaded Too Early

The agent loaded heavy doctrine before a target, tier, or approval gate justified it.

Evidence examples:

- reading all references before a named target was known
- reading multiple tools before deciding owner
- Tier 3 depth without explicit user approval

Recommended owner:

- ARRA for finding
- ACA for context-loading guidance cleanup
- AOA if templates or onboarding guidance should change

### Wrong Tool Route

The wrong A*A tool was used as the primary workflow.

Evidence examples:

- ARRA used for verification that belonged to AVA
- ACA used for new-tool onboarding that belonged to AOA
- AIA used before APA/AEA planning for ambiguous broad work

Recommended owner:

- ARRA for retrospective learning
- AOA if tool boundaries need clearer contracts
- relevant owner tool for follow-up execution

### Late Handoff

The right tool was eventually used, but only after avoidable drift, rework, or broad context loading.

Evidence examples:

- implementation began before planning clarified scope
- verification happened only after risky changes accumulated
- memory updated after future-agent guidance was already ambiguous

Recommended owner:

- ARRA for finding
- AOA for command/rule trigger improvements
- APA/AEA/AIA/AVA/AJA depending on missed handoff

### Weak Approval Gate

The workflow changed scope, edited artifacts, or widened evidence without a clear approval point.

Evidence examples:

- broad platform reads without tier approval
- applying platform changes from a retrospective without a named improvement plan
- changing memory or rules without approval when required

Recommended owner:

- ARRA for retrospective finding
- AOA for contract or template corrections
- AVA when the weak gate creates release or safety risk

### Memory Gap

Durable memory was missing, stale, overly broad, or not updated after meaningful platform changes.

Evidence examples:

- new tool added without AJA memory
- tool behavior changed but platform-tooling memory was not updated
- short-lived remembrance should be reviewed for promotion

Recommended owner:

- AJA for durable memory changes
- ARA for remembrance review or promotion
- ARRA for retrospective finding and improvement plan

### Unclear Command Contract

A slash command does not ask for needed target information, duplicates doctrine, or creates ambiguous tool authority.

Evidence examples:

- command does not ask for a named target
- command eagerly loads full references
- command and skill disagree about edit authority

Recommended owner:

- AOA for command convention or contract changes
- ACA if the problem is command-level context overload
- ARRA for retrospective finding and approved scoped fix

### Specialist Overuse

Specialist subagents were invoked when the parent agent could have handled a bounded question, or specialists were used before evidence justified them.

Evidence examples:

- multiple reviewers launched for a low-risk documentation edit
- specialists used without disclosing them
- direct reviewer invocation bypassed the owner workflow

Recommended owner:

- ARRA for retrospective finding
- AVA or AOA if specialist routing needs correction

### New-Tool Opportunity

A repeated pattern suggests a new A*A tool may be useful, but ARRA should not onboard it directly.

Evidence examples:

- repeated manual workflow without a clear owner
- recurring task type that crosses current tool boundaries
- repeated context waste that cannot be solved by rules, commands, memory, or existing tools

Recommended owner:

- AOA for tool discovery and onboarding
- APA/AEA if the opportunity is really planning or orchestration
- ACA/ASRA if the opportunity maps to existing tools

### Useful Pattern To Preserve

The task demonstrated a pattern worth keeping.

Evidence examples:

- target gate prevented context bloat
- staged approval avoided broad edits
- memory update improved future routing
- tool handoff worked cleanly

Recommended owner:

- AJA if the pattern should become durable memory
- AOA if templates should preserve the pattern
- ARRA if it belongs only in the retrospective report

## Finding Format

Each ARRA finding should include:

- category
- severity
- confidence
- evidence
- impact on context, routing, quality, or future-agent cost
- recommended owner tool
- recommended action
- whether approval is required before action

## Action Types

- **Preserve:** keep the pattern and optionally document it.
- **Clarify:** improve wording, trigger conditions, ownership, or evidence requirements.
- **Move:** relocate heavy guidance to references, memory, or a more appropriate tool.
- **Trim:** reduce duplicated or premature context; normally route to ACA for larger trims.
- **Route:** hand off to the correct A*A tool.
- **Plan:** produce an approved improvement plan before edits.
- **Apply:** make approved scoped A*A artifact edits.
- **Defer:** record follow-up when evidence or priority is insufficient.
