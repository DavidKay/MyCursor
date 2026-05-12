# AJA Memory Quality Standard

This file defines the quality bar for AJA memory.

AJA memory exists to help future AI agents and human maintainers understand meaningful implementation context after the original chat, task, branch, or pull request context has been lost.

Memory should be useful, factual, concise, and durable.

## Core standard

AJA memory is acceptable when it explains:

- what changed
- where it changed
- why it changed
- what intent shaped the implementation
- what behaviour or design context matters
- what constraints, risks, or follow-up work future agents should know

AJA memory is not acceptable when it merely says that work was done.

## Good memory

Good memory is:

- factual
- concise
- specific
- implementation-relevant
- scoped to the repository
- useful to future agents
- clear about affected areas
- clear about implementation intent
- clear about behavioural or design implications
- clear about uncertainty where uncertainty exists

Good memory helps a future agent work faster without needing to rediscover important context.

## Poor memory

Poor memory is:

- vague
- bloated
- speculative
- self-congratulatory
- detached from the implementation
- a duplicate of the diff
- a generic progress update
- a substitute for proper documentation
- too detailed to be quickly useful
- too shallow to explain intent

Poor memory increases prompt noise without improving future understanding.

## Required qualities

### Factual

Memory must be based on evidence from:

- changed files
- diffs
- implementation summaries
- user instructions
- existing project documentation
- existing memory
- AIA output
- AVA output
- test or verification notes

Do not invent intent.

If the available context is incomplete, say so.

### Concise

Memory should be short enough for future agents to read quickly.

Prefer a precise paragraph over a long narrative.

Do not document every line-level implementation detail.

### Durable

Memory should focus on context that remains useful after the immediate task is complete.

Prefer durable concepts such as:

- changed boundaries
- changed responsibilities
- changed behaviours
- changed conventions
- changed assumptions
- known risks
- follow-up work

Avoid transient details that are only useful during the current chat.

### Specific

Memory should name relevant areas, files, modules, boundaries, rules, skills, commands, or concepts.

Avoid phrases such as:

- “updated the code”
- “made improvements”
- “fixed issues”
- “enhanced functionality”
- “refactored stuff”
- “improved architecture”

Use concrete language instead.

### Scoped

Memory should be scoped to the repository and affected area.

Do not generalise beyond the evidence.

Do not import assumptions from unrelated projects.

Do not apply one project’s conventions to another project unless explicitly documented.

### Honest about uncertainty

When intent or impact is unclear, memory should say so.

Acceptable wording includes:

- “The available context suggests...”
- “The apparent intent is...”
- “This should be confirmed before relying on it...”
- “The implementation appears to affect...”

Do not present uncertain interpretation as fact.

## Area memory quality

Area memory files under `/docs/memory/areas/` should describe the current understanding of a durable system area.

Area memory should include:

- the purpose of the area
- current implementation shape
- important files, modules, rules, skills, commands, or boundaries
- important conventions
- known constraints
- known risks
- recent significant changes
- guidance for future agents

Area memory should not become a chronological dump.

When area memory becomes stale, update it.

When new information supersedes old information, replace or clearly qualify the old information rather than appending contradictions.

## Change memory quality

Change memory files under `/docs/memory/changes/YYYY-MM/` should describe one coherent implementation change.

A good change entry explains:

- the date of the change
- affected area or areas
- implementation intent
- what changed
- why it changed
- important files, modules, or boundaries affected
- behaviour notes
- design notes
- risks or limitations
- follow-up work
- related area memory or decisions

A change entry should not be a complete reproduction of the diff.

## Decision memory quality

Decision memory files under `/docs/memory/decisions/` should be used only for durable project decisions.

A good decision entry explains:

- decision context
- the decision made
- why the decision was made
- consequences
- affected areas
- known trade-offs
- follow-up work

Decision memory should not be created for every implementation task.

Use decision memory sparingly.

## Verification standard

When verifying memory, classify the result as one of:

- adequate
- inadequate
- not required
- unable to verify

### Adequate

Memory is adequate when it records the meaningful implementation context future agents are likely to need.

It does not need to be perfect.

It does need to be clear, factual, and useful.

### Inadequate

Memory is inadequate when required context is missing, vague, stale, speculative, misleading, or too shallow to help future agents.

### Not required

Memory is not required when the change is trivial, cosmetic, mechanical, exploratory, or has no meaningful durable context.

### Unable to verify

Use this when the implementation context, diff, changed files, or memory files are not available.

Do not guess.

## Severity guidance

Use this severity guidance for memory verification findings.

### High

Use **High** when missing or misleading memory affects a major architectural, integration, data, security, operational, or cross-cutting change that future agents are likely to rely on.

High severity memory issues should usually block completion until fixed.

### Medium

Use **Medium** when memory is missing or weak for meaningful implementation work affecting behaviour, conventions, configuration, testing strategy, maintainability, or future-agent context.

Medium severity memory issues should usually be fixed before hand-off.

### Low

Use **Low** when the memory gap is minor, localised, or unlikely to mislead future agents.

Low severity memory issues may be advisory.

### Not required

Use **Not required** when the change does not warrant memory.

## Anti-patterns

Avoid these memory anti-patterns.

### Diff duplication

Do not rewrite the code diff in prose.

Memory should explain intent and implications, not list every small edit.

### False certainty

Do not claim intent, completion, test coverage, or behavioural guarantees without evidence.

### Memory bloat

Do not create long entries that future agents will avoid reading.

### Contradictory append-only memory

Do not append new statements that contradict old statements without resolving the conflict.

### Generic best-practice commentary

Do not write abstract advice unless it is directly tied to the project’s implementation.

### Over-journalling

Do not create memory for every tiny change.

AJA is for meaningful implementation context, not administrative noise.

## Final quality check

Before completing an AJA memory update, check:

- Would this help a future agent understand the area faster?
- Is the entry based on evidence?
- Is the intent clear?
- Are affected areas clear?
- Are risks or follow-up items captured?
- Is anything speculative clearly marked?
- Is the memory concise enough to read quickly?
- Does it avoid duplicating the diff?

If the answer to these is mostly yes, the memory is probably good enough.