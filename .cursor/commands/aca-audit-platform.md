# ACA — audit platform context

Run an **ACA (AI Context Audit Army)** audit of A*A platform context for duplicated guidance, overloaded doctrine, unclear tool boundaries, stale instructions, or unnecessary agent context load.

## Preferred invocation

Use the **project skill `aca`** and apply the workflow from:

- @.cursor/skills/aca/SKILL.md
- @.cursor/skills/aca/references/ACA Runtime Prompt.md

Load `ACA Tool Contract.md`, `ACA Audit Rubric.md`, and `ACA Output Template.md` only after the user has named the A*A tool or artifact to review and the selected audit tier requires them.

## Task

Audit the requested named A*A tool, artifact, command, rule, or concrete context concern and produce a prioritized context-efficiency report with evidence, preservation notes, recommendations, handoffs, and AJA memory status.

## Execution

1. If no A*A tool, artifact, command, rule, or concrete context concern is provided, ask the user which target to review before reading broad platform context.
2. Select the smallest useful audit tier: Tier 1 targeted artifact, Tier 2 named tool, or Tier 3 platform inventory and approved deepening.
3. Read only the `.cursor/` artifacts, docs, and memory needed for that tier.
4. Classify context issues using the ACA audit rubric.
5. Preserve necessary depth, approval gates, safety guidance, and tool boundaries.
6. Produce an audit report using the ACA output template.
7. If edits are requested, draft a trim plan and ask for approval before applying changes.
8. Report whether AOA, AIA, AVA, AJA, or ARA handoff is recommended.

If scope is unclear, ask which A*A tool, folder, command, rule, or concrete context concern should be audited first.
