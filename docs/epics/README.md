# Epic Delivery State

This folder contains repo-local operational epic state maintained by **AEA (AI Epic Army)**.

AEA epic state tracks active epics, decomposed stories, dependencies, statuses, blockers, approvals, handoff history, and orchestration progress across APA, AIA, AVA, and AJA.

This is not a replacement for AJA memory. AJA records durable implementation context, decisions, and future-agent guidance. AEA records the current delivery state for epics and stories.

## Start here

Read:

- `/docs/epics/index.md`

Then read the specific epic folder under:

- `/docs/epics/EPIC-*/`

## Expected structure

```text
docs/epics/
  index.md
  templates/
  EPIC-001-short-name/
    epic.md
    state.yaml
    orchestration-log.md
    stories/
```

## Status updates

Use AEA commands when available:

- `/aea-intake` — create or decompose an epic
- `/aea-status` — inspect epic delivery state
- `/aea-orchestrate` — continue an approved epic through APA, AIA, AVA, and AJA

Do not mark stories complete unless implementation, verification, and required memory status are resolved or explicitly accepted by the user.
