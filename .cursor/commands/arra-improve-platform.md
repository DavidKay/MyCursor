---
description: Use ARRA to turn an approved retrospective finding into a scoped A*A platform improvement plan or approved artifact edits.
---

# /arra-improve-platform

Run **ARRA (AI Retrospective Refinement Army)** in improvement-planning mode.

Use this command when a retrospective finding should become a scoped A*A platform improvement, such as a rule clarification, skill boundary update, command target gate, reference-doctrine adjustment, memory update, or owner-tool handoff.

## Instructions

1. Read `.cursor/skills/arra/SKILL.md`.
2. Confirm the source retrospective target or finding. If none is provided, ask for the completed task, transcript, PR, agent run, tool invocation, summary, or concrete platform-learning concern before reading broad context.
3. Load `references/ARRA Runtime Prompt.md` first.
4. Select the smallest sufficient scope tier:
   - Tier 1 focused task retrospective
   - Tier 2 multi-tool workflow retrospective
   - Tier 3 platform-pattern retrospective and approved deepening
5. Do not use Tier 3 unless the user explicitly requests platform-pattern analysis or approves the context cost.
6. After a target and tier are identified, load only the ARRA references needed for the work:
   - `references/ARRA Tool Contract.md`
   - `references/ARRA Retrospective Rubric.md`
   - `references/ARRA Improvement Plan Template.md`
7. Draft an A*A improvement plan before editing. Name the files, intended guidance change, expected future-agent benefit, risks, validation, owner tools, and AJA memory impact.
8. Ask for approval before applying edits unless the user has already approved the specific files and edit scope.
9. Apply only approved scoped A*A artifact edits inside ARRA.
10. Route broad implementation to AIA, verification to AVA, new-tool onboarding to AOA, platform context audit, context trimming, duplicated-doctrine remediation, overloaded-rule review, or broad cross-tool doctrine review to ACA, codebase SRP boundary issues to ASRA, planning to APA/AEA, memory-only work to AJA, and remembrance changes to ARA.
11. Update AJA memory when platform behavior, tool guidance, conventions, or future-agent routing changes.
12. Disclose specialist subagents used. If none were used, state that explicitly.

## Output

Return an ARRA improvement result with:

- source retrospective and evidence
- approved improvement objective
- proposed or applied changes
- validation result
- owner-tool handoffs
- AJA memory status
- unresolved risks or follow-up work
