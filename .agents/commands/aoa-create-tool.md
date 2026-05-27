# AOA — create a new platform tool

Run a guided **AOA (AI Onboarding Army)** onboarding session for a new A*A platform tool.

Use this command when the user has an executive statement or early idea for a new tool and wants Cursor to turn it into platform-conforming artifacts.

## Preferred invocation

Use the **project skill `aoa`** and apply the workflow from:

- @.cursor/skills/aoa/SKILL.md
- @.cursor/skills/aoa/references/AOA Runtime Prompt.md
- @.cursor/skills/aoa/references/AOA Tool Contract.md
- @.cursor/skills/aoa/references/AOA Interview Guide.md
- @.cursor/skills/aoa/references/AOA Conformance Checklist.md
- @.cursor/skills/aoa/references/AOA Artifact Templates.md

## Task

Guide the user from executive tool intent to an approved tool contract, then create the agreed artifacts for the new A*A tool.

## Execution

1. Orient on the proposed tool and existing AVA/AIA/AJA/AOA platform conventions.
2. Ask focused clarification questions using the AOA interview guide.
3. Draft the canonical tool brief and contract.
4. Stop for user approval before creating files unless the user has already approved a complete brief.
5. Create only the agreed skill, reference, command, rule, specialist, documentation, and memory artifacts.
6. Ensure `.mdc` rule stubs use `alwaysApply: false` with rich descriptions unless the approved contract documents an ARA-style always-on exception.
7. Run the AOA conformance checklist.
8. If AJA is installed, update `/docs/memory/` for meaningful platform changes.
9. Report artifacts created, conformance result, AJA memory status, and follow-up work.

If scope is unclear, ask for the intended mission, non-goals, expected inputs, expected outputs, and whether the tool needs specialists.
