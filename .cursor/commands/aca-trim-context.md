# ACA — trim approved context

Use **ACA (AI Context Audit Army)** to draft or apply an approved context trim plan for A*A platform artifacts.

Use this command after an ACA audit identifies duplicated, overloaded, stale, misplaced, or unnecessarily loaded context and the user wants concrete cleanup.

## Preferred invocation

Use the **project skill `aca`** and apply the workflow from:

- @.cursor/skills/aca/SKILL.md
- @.cursor/skills/aca/references/ACA Runtime Prompt.md

Load `ACA Tool Contract.md`, `ACA Audit Rubric.md`, and `ACA Output Template.md` only when the named trim target and selected tier require them.

## Task

Turn ACA audit findings into a concrete trim plan, ask for approval before edits, apply only approved scoped changes, validate A*A conformance, and update AJA memory when platform guidance changes.

## Execution

1. Confirm the named A*A tool, artifact, command, rule, audit findings, or concrete context concern that justifies trimming.
2. If no target is named, ask which A*A tool or artifact should be trimmed before reading broad platform context.
3. Select the smallest useful audit tier before drafting the trim plan: Tier 1 targeted artifact, Tier 2 named tool, or Tier 3 platform inventory and approved deepening.
4. Draft a trim plan naming files, intended changes, preserved context, expected behavior change, risks, validation, and AJA memory impact.
5. Ask for user approval before changing files unless the user has already approved the specific edit scope.
6. Apply only approved changes to skills, references, commands, rules, agents, docs, or memory.
7. Validate changed artifacts against ACA and AOA conventions.
8. Invoke or perform AJA memory updates when ACA changes platform behavior, conventions, or future-agent guidance.
9. Report artifacts changed, validation status, specialists used, memory status, and follow-up work.

If scope is unclear, ask for the audit report, files, or concrete context concern that should drive the trim.
