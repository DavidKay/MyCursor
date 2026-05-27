---
description: Use ARRA to turn an approved retrospective finding into a scoped A*A platform improvement plan or approved artifact edits.
---

# /arra-improve-platform

Run **ARRA (AI Retrospective Refinement Army)** in improvement-planning mode.

Use this command when a retrospective finding should become a scoped A*A platform improvement, such as a rule clarification, skill boundary update, command target gate, reference-doctrine adjustment, memory update, or owner-tool handoff.

## Preferred invocation

Use the **project skill `arra`** and apply the workflow from:

- @.cursor/skills/arra/SKILL.md
- @.cursor/skills/arra/references/ARRA Runtime Prompt.md

Load `ARRA Tool Contract.md`, `ARRA Retrospective Rubric.md`, and `ARRA Improvement Plan Template.md` only when the named retrospective target, improvement finding, and selected tier require them.

## Task

Turn ARRA retrospective findings into a scoped A*A improvement plan, ask for approval before edits, apply only approved scoped A*A artifact edits inside ARRA, route owner-tool follow-up work, and update AJA memory when platform guidance changes.

## Execution

1. Confirm the source retrospective target or finding. If none is provided, ask for the completed task, transcript, PR, agent run, tool invocation, summary, or concrete platform-learning concern before reading broad context.
2. Select the smallest sufficient scope tier:
   - Tier 1 focused task retrospective
   - Tier 2 multi-tool workflow retrospective
   - Tier 3 platform-pattern retrospective and approved deepening
3. Do not use Tier 3 unless the user explicitly requests platform-pattern analysis or approves the context cost.
4. Draft an A*A improvement plan before editing. Name the files, intended guidance change, expected future-agent benefit, risks, validation, owner tools, and AJA memory impact.
5. Ask for approval before applying edits unless the user has already approved the specific files and edit scope.
6. Apply only approved scoped A*A artifact edits inside ARRA.
7. Route broad implementation to AIA, verification to AVA, new-tool onboarding to AOA, platform context audit, context trimming, duplicated-doctrine remediation, overloaded-rule review, or broad cross-tool doctrine review to ACA, codebase SRP boundary issues to ASRA, planning to APA/AEA, memory-only work to AJA, and remembrance changes to ARA.
8. Update AJA memory when platform behavior, tool guidance, conventions, or future-agent routing changes.
9. Disclose specialist subagents used. If none were used, state that explicitly.

## Output

Return an ARRA improvement result with:

- source retrospective and evidence
- approved improvement objective
- proposed or applied changes
- validation result
- owner-tool handoffs
- AJA memory status
- unresolved risks or follow-up work
