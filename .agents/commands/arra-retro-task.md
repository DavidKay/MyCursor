---
description: Run ARRA on a named completed task, transcript, PR, agent run, tool invocation, or summary and produce a retrospective report.
---

# /arra-retro-task

Run **ARRA (AI Retrospective Refinement Army)** in retrospective-only mode.

Use this command when the user wants to review completed agent work for unnecessary context, missing context, tool-routing friction, memory gaps, approval issues, or future A*A improvement opportunities.

## Preferred invocation

Use the **project skill `arra`** and apply the workflow from:

- @.cursor/skills/arra/SKILL.md
- @.cursor/skills/arra/references/ARRA Runtime Prompt.md

Load `ARRA Tool Contract.md`, `ARRA Retrospective Rubric.md`, and `ARRA Improvement Plan Template.md` only after the user has named the completed task, transcript, PR, agent run, tool invocation, summary, or concrete platform-learning concern and the selected scope tier requires them.

## Task

Review the requested completed agent work and produce an ARRA retrospective report with evidence, context usage assessment, tool-routing assessment, prioritized findings, recommended owner-tool handoffs, and AJA memory status.

## Execution

1. If the user did not provide a named completed task, transcript, PR, agent run, tool invocation, summary, or concrete platform-learning concern, ask for one before reading broad context.
2. Select the smallest sufficient scope tier:
   - Tier 1 focused task retrospective
   - Tier 2 multi-tool workflow retrospective
   - Tier 3 platform-pattern retrospective and approved deepening
3. Do not use Tier 3 unless the user explicitly requests platform-pattern analysis or approves the context cost.
4. Gather the smallest useful evidence set and produce a retrospective report with evidence, severity, confidence, impact, and recommended owner tool.
5. When retrospective findings point to direct platform context audit, context trimming, duplicated-doctrine remediation, overloaded-rule review, or broad cross-tool doctrine review, recommend ACA as the owner tool instead of deepening ARRA into an audit.
6. Do not apply artifact changes in this command unless the user explicitly asks to continue into improvement mode and approves a scoped plan.
7. Disclose specialist subagents used. If none were used, state that explicitly.

## Output

Return an ARRA retrospective report with:

- scope and selected tier
- evidence reviewed
- task reconstruction
- context usage assessment
- tool-routing and handoff assessment
- prioritized findings
- recommended owner-tool handoffs
- AJA memory status, if memory changed
