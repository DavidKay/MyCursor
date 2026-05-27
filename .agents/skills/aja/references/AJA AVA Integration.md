# AJA AVA Integration

This file defines how **AJA (AI Journalling Army)** integrates with **AVA (AI Verification Army)** when both are present in a Cursor workspace.

AJA must remain optional. AVA must continue to work when AJA is not installed.

## Principle

AVA verifies. AJA journals.

When AVA reviews meaningful implementation work and AJA is installed, AVA should check whether `/docs/memory/` was updated appropriately.

The purpose is not to make documentation a bureaucratic gate. The purpose is to prevent important implementation context, decisions, risks, and follow-up work from being lost after the review is complete.

## Detecting AJA

Treat AJA as installed when any of the following exists:

- `.cursor/skills/aja/SKILL.md`
- `.cursor/rules/aja.mdc`
- `/docs/memory/`

If none of these exists, AVA should continue normally without mentioning AJA unless the user asks.

## When AVA should verify AJA memory

AVA should check AJA memory when reviewing implementation work that affects:

- application behaviour
- architecture or design structure
- integration boundaries
- public or internal contracts
- data models, persistence, migrations, or configuration
- deployment, runtime, observability, or operability
- testing strategy or verification approach
- AI agent behaviour
- Cursor rules, skills, commands, or subagents
- project conventions or future implementation guidance

AVA does not need to check AJA memory for:

- trivial formatting
- typo fixes
- purely cosmetic edits
- simple comments with no durable meaning
- mechanical renames with no behavioural or conceptual change
- exploratory discussion that does not change the project

## AVA review flow with AJA

When AVA and AJA are both present, AVA should extend its normal verification flow as follows:

1. Orient on the review scope.
2. Select relevant AVA specialists.
3. Review the implementation as AVA normally would.
4. Decide whether the implementation requires AJA memory.
5. If memory is required, inspect `/docs/memory/`.
6. Verify that relevant area memory and dated change memory exist.
7. Report missing or inadequate memory as an AVA finding or advisory note.
8. Do not update memory unless the user explicitly asks AVA to fix it.

AVA should not treat AJA as a substitute for implementation review, tests, security analysis, architectural review, or release judgement.

## What AVA should inspect

When AJA memory is required, AVA should inspect:

- `/docs/memory/index.md`
- relevant files under `/docs/memory/areas/`
- relevant dated entries under `/docs/memory/changes/YYYY-MM/`
- relevant decision records under `/docs/memory/decisions/`

AVA should compare memory against:

- the implementation diff
- changed files
- pull request description
- implementation summary
- AIA output, if available
- user instructions
- existing project documentation

## Memory adequacy criteria

AJA memory is adequate when it explains:

- what changed
- where it changed
- why it changed
- what intent shaped the implementation
- what behaviour or design context matters
- what constraints, risks, or follow-up work future agents should know

AJA memory is inadequate when it:

- is missing for meaningful implementation work
- merely says that code was updated
- duplicates the diff without explaining intent
- omits important behavioural or architectural context
- records speculation as fact
- hides unresolved ambiguity
- is stale or contradicted by the implementation
- is too vague to help a future agent

## Severity guidance for AVA findings

When AVA reports AJA memory issues, use the same severity vocabulary AVA normally uses, but apply it to memory risk.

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

## AVA final report integration

When AVA checks AJA memory, include a short section named:

`AJA memory`

That section should state one of:

- memory adequate
- memory inadequate
- memory not required
- unable to verify memory

Include:

- memory files reviewed
- missing or weak areas
- recommended fix
- whether the memory issue should block completion or be advisory

Example wording:

`AJA memory: Adequate. Reviewed /docs/memory/areas/cursor-skills.md and the dated change entry under /docs/memory/changes/YYYY-MM/.`

Example finding:

`Medium — AJA memory missing for Cursor rule behaviour change. The implementation changes .cursor/rules/*.mdc, but no area memory or dated change entry records the new rule behaviour. Add or update /docs/memory/areas/cursor-rules.md and create a dated change entry before hand-off.`

## AVA specialist behaviour

AVA specialists do not all need to verify AJA memory individually.

The preferred model is:

- relevant AVA specialists review implementation quality
- the parent AVA session performs the AJA memory check
- memory issues are reported once, not duplicated across specialists

If the change is specifically about AJA, Cursor rules, Cursor skills, commands, or agent behaviour, AVA may ask relevant specialists to comment on memory adequacy as part of their domain review.

## Relationship to AVA findings

AJA memory findings should be separated from implementation defects.

A missing memory update is not the same as a code bug.

Report it as a memory/process finding unless the missing memory also hides or contributes to an implementation risk.

## User override

If the user explicitly says not to check AJA memory, AVA should respect that instruction.

If skipped memory verification would normally be important, AVA should mention that AJA memory verification was intentionally skipped and that future agent continuity may be weaker.