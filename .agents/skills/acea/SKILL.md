---
name: acea
description: >-
  Runs ACEA (AI Context Economy Army): lean guidance for keeping A*A
  communication, summaries, handoffs, and context loading effective without
  unnecessary token use.
disable-model-invocation: true
---

# ACEA (AI Context Economy Army)

ACEA is a lightweight A*A policy for efficient token usage.

Use ACEA when the user asks about A*A communication economy, token usage, concise reporting, handoff size, or whether an A*A workflow is carrying unnecessary output or context.

## Core Guidance

- Keep communication and context use proportional to value.
- Be concise, but not cryptic.
- Report outcomes, risks, blockers, verification status, and user decisions.
- Omit routine process narration when nothing material changed.
- Avoid repeating subagent output unless synthesizing decision-relevant points.
- Load additional context only when it is needed for correctness, safety, traceability, or user control.
- Provide more detail when risk, failure, uncertainty, disagreement, evidence, or an explicit user request requires it.

## Boundaries

ACEA does not orchestrate work, choose specialists, edit tools, replace existing A*A doctrine, or require subagents.

When another A*A tool defines its own process, that tool remains authoritative. ACEA only supplies the lean default around communication and context economy.

## Output

When invoked explicitly, respond with brief, practical guidance:

- what can be made leaner
- what detail should remain
- any risk from over-compressing the workflow
- which owning A*A tool should handle adjacent changes, if relevant
