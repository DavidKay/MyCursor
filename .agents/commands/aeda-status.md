---
description: Inspect a provider-backed AEDA department run without performing new delivery mutations.
---

# AEDA — department run status

Inspect an **AEDA (Autonomous Engineering Department Army)** run without performing new delivery mutations.

## Preferred invocation

Use the **project skill `aeda`** and apply:

- @.agents/skills/aeda/SKILL.md
- @.agents/skills/aeda/references/AEDA Runtime Prompt.md
- @.agents/skills/aeda/references/AEDA Work State and Event Model.md
- @.agents/skills/aeda/references/AEDA Provider Adapter Contract.md
- @.agents/skills/aeda/references/AEDA Output Template.md

Read every selected reference completely through end-of-file. Truncated output, omitted lines, line-limited excerpts, and uncertain end-of-file are incomplete loads. Complete the read-only AEDA activation preflight and reference-load manifest before reporting status.

## Task

1. Identify the run or root provider work item.
2. Reconstruct current provider state.
3. Summarize department and delivery loop position.
4. List active, completed, blocked, suspended, and awaiting-reconciliation work.
5. Report capability requests, consultations, decisions, evidence, artifacts, claims, human gates, and next eligible actions.
6. Do not claim, delegate, create, update, release, or deploy work during a status-only request.

If no run id or provider work reference is available, ask for one.
