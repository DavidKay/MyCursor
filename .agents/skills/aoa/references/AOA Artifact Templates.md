# AOA Artifact Templates

Use these templates when drafting a new A*A platform tool.

Replace bracketed placeholders before creating files.

## Skill Template

Path: `.cursor/skills/[tool-id]/SKILL.md`

```markdown
---
name: [tool-id]
description: >-
  Runs [ACRONYM] ([Display Name]): [one-line purpose and trigger conditions].
disable-model-invocation: true
---

# [ACRONYM] ([Display Name])

You are **[ACRONYM]**: [identity statement].

[Brief purpose paragraph.]

## Tool contract summary

- **Mission:** [one-line mission]
- **Use when:** [primary trigger]
- **Do not use when:** [boundary]
- **Required evidence:** [minimum context]
- **First-version scope:** [v1 scope]
- **Deferred scope:** [future scope]

## Doctrine

Load these reference files from this skill when [ACRONYM] is explicitly invoked:

1. `references/[ACRONYM] Runtime Prompt.md` — [purpose]
2. `references/[ACRONYM] Tool Contract.md` or `references/[ACRONYM] Master Prompt.md` — [mission, scope, operating principles]
3. `references/[ACRONYM] Output Template.md` — [human-facing output contract]
4. `references/[ACRONYM] Conformance Checklist.md` — [validation expectations, if this tool needs a custom checklist]

Progressive disclosure is file-granular. Once selected, a reference is loaded only after it has been read completely through end-of-file. Truncation, omitted lines, explicit line limits, partial excerpts, oversized-file responses, or uncertain end-of-file are incomplete loads. Continue reading before acting; context-economy guidance does not shorten required doctrine.

[For mutation-capable tools: define a fail-closed activation gate that permits only doctrine loading and read-only orientation until required references are complete.]

## When to use [ACRONYM]

Use [ACRONYM] when the user asks to:

- [trigger]

Do not use [ACRONYM] for:

- [non-goal]

## Relationship to other tools

- **AIA:** [relationship]
- **AVA:** [relationship]
- **AJA:** [relationship]
- **Other tools:** [relationship]

If AJA is installed, [ACRONYM] should [update/verify/not require] memory when [memory-worthy condition].

## Core operating model

[ACRONYM] should:

1. [phase]
2. Validate against [tool-specific checks or AOA Conformance Checklist].
3. Report conformance, drift, or intentional deviations.

## Final output

When producing a human-facing result, include:

- [required section]
- integration decisions for AIA, AVA, AJA, and other tools
- evidence, assumptions, confidence, or limitations where relevant
- conformance result or validation status
- AJA memory status when AJA is installed and memory is relevant

When specialist subagents are used, list them. If no specialist subagents were used, state that explicitly.
```

## Runtime Reference Template

Path: `.cursor/skills/[tool-id]/references/[ACRONYM] Runtime Prompt.md`

```markdown
# [ACRONYM] Runtime Prompt

## Activation preflight

[Define which references must be read completely through end-of-file before action. State that partial or truncated reads are incomplete and identify which provider/workspace mutations fail closed.]

## Phase 1 — Orientation

[Instructions.]

## Phase 2 — Evidence or Intake

[Instructions.]

## Phase 3 — Draft or Execution

[Instructions.]

## Phase 4 — Validation

[Run tool-specific validation and record pass, fail, not applicable, intentional deviations, and follow-up work.]

## Phase 5 — Final Response

[Report outcome, evidence used, conformance result, integration decisions, AJA memory status, and unresolved risks.]
```

## Command Template

Path: `.cursor/commands/[tool-id]-[action].md`

```markdown
---
description: [Short command trigger and purpose.]
---

# [ACRONYM] — [command purpose]

[Short description.]

## Preferred invocation

Use the **project skill `[tool-id]`** and apply the workflow from:

- @.cursor/skills/[tool-id]/SKILL.md
- @.cursor/skills/[tool-id]/references/[ACRONYM] Runtime Prompt.md

Select `[ACRONYM] Tool Contract.md`, `[ACRONYM] Rubric.md`, `[ACRONYM] Output Template.md`, or equivalent references only after the user has named the required target and the selected scope tier requires them. Read every selected reference completely through end-of-file; truncated or partial output is not a completed load.

## Task

[Command task.]

## Execution

1. [Step.]
2. Preserve A*A platform conventions: opt-in skill loading, whole-file progressive references, fail-closed activation for mutation-capable tools, thin command wrappers, intelligently applied lightweight rules (`alwaysApply: false` by default, with ARA-style exceptions only when justified), explicit integrations, and AJA memory when required.
3. Report conformance status, intentional deviations, and follow-up work.

If scope is unclear, ask [clarifying context].
```

## Rule Template

Path: `.cursor/rules/[tool-id].mdc`

```markdown
---
description: >-
  Apply when working on [tool purpose]: `/[tool-id]`, `/[tool-id]-[action]`,
  creating or changing `.cursor/skills/[tool-id]/`, `.cursor/commands/`,
  `.cursor/rules/`, `.cursor/agents/`, or related references; conformance or
  onboarding questions involving [ACRONYM], AVA, AIA, or AJA integration.
alwaysApply: false
---

# [ACRONYM] ([Display Name])

For **[trigger category]**, use the **`/[tool-id]`** skill or **`/[tool-id]-[action]`** command so [ACRONYM] doctrine loads intentionally.

[ACRONYM] is a Cursor Agent Skill at `.cursor/skills/[tool-id]/`. It uses `disable-model-invocation: true`, so it is included when explicitly invoked, not on every chat.

This rule is applied intelligently rather than loaded into every conversation. Use an always-on rule only for an explicitly justified ARA-style pre-work gate.

Keep this rule lightweight. Do not load full [ACRONYM] doctrine into ordinary chats unless the user asks for [ACRONYM] or invokes a related command.

If AJA is installed, meaningful [ACRONYM] work should [update/verify/not require] project memory under `/docs/memory/` when [memory-worthy condition].
```

## Specialist Template

Path: `.cursor/agents/[Specialist Name].md`

```markdown
---
name: [tool-id]-[specialist-kebab]
description: [What this specialist does.]
model: [model-if-needed]
readonly: true
---

# [Specialist Name]

## Mission

[Mission.]

## Use when

- [Trigger.]

## Do not use when

- [Boundary.]

## Output

Return concise findings or recommendations using the parent tool's requested format.
```

## Documentation Snippet

Use this shape in `README.md` or `REPO_OVERVIEW.md`:

```markdown
### [ACRONYM] — [Display Name]

**[ACRONYM] is:**

- [capability]

**[ACRONYM] is not:**

- [non-goal]

Use [ACRONYM] when the question is:

- [question]

Document [ACRONYM] in the repository layout, Cursor mapping, command list, usage flow, troubleshooting, and ownership sections when those sections exist.
```

## AJA Memory Snippet

Use this shape when a new tool changes platform behaviour or future-agent guidance:

```markdown
## Behaviour notes

[ACRONYM] [creates/verifies/analyzes/etc.] [platform behaviour]. It follows A*A conventions for opt-in skill loading, whole-file progressive references, fail-closed activation where mutations are possible, thin commands, intelligently applied lightweight rules, explicit tool integrations, conformance reporting, and AJA memory when required.

## Design notes

The approved tool contract is the source of truth for [ACRONYM]. Future changes should update the contract, templates, docs, and memory together so small deviations do not accumulate across tools.
```

## Conformance Summary Snippet

Use this in the final response after creating or validating a tool:

```markdown
### A*A conformance result

- Skill: Pass/Fail/Not applicable
- References: Pass/Fail/Not applicable
- Commands: Pass/Fail/Not applicable
- Rules: Pass/Fail/Not applicable
- Specialists: Pass/Fail/Not applicable
- Integrations: Pass/Fail/Not applicable
- Documentation: Pass/Fail/Not applicable
- AJA memory: Pass/Fail/Not applicable

### Intentional deviations

- [deviation or None]

### Follow-up work

- [follow-up or None]
```
