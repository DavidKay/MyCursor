# AOA — validate a platform tool

Run a read-oriented **AOA (AI Onboarding Army)** conformance review for an existing or drafted A*A platform tool.

Use this command when the user wants to check whether a tool follows the platform conventions used by AVA, AIA, AJA, and AOA.

## Preferred invocation

Use the **project skill `aoa`** and apply the validation workflow from:

- @.cursor/skills/aoa/SKILL.md
- @.cursor/skills/aoa/references/AOA Tool Contract.md
- @.cursor/skills/aoa/references/AOA Conformance Checklist.md

## Task

Inspect the specified tool artifacts and report whether they conform to A*A platform conventions.

## Execution

1. Identify the tool id, skill, references, commands, rules, specialists, documentation, and memory entries in scope.
2. Read the relevant files before judging conformance.
3. Apply the AOA conformance checklist.
4. Verify `.mdc` rules default to `alwaysApply: false` with rich descriptions unless an ARA-style always-on exception is documented.
5. Report pass, fail, not applicable, and intentional-deviation status by category.
6. Recommend minimal fixes for any gaps.

If scope is unclear, ask which tool id or artifact paths should be validated.
