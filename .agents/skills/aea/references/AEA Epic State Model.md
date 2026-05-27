# AEA Epic State Model

AEA owns operational epic delivery state under `/docs/epics/`.

This state is separate from AJA memory. AJA records durable implementation context and decisions. AEA records the current delivery map, story statuses, blockers, approvals, handoffs, and orchestration progress.

## Folder Structure

Recommended structure:

```text
docs/epics/
  README.md
  index.md
  templates/
    epic-template.md
    story-template.md
    state-template.yaml
    orchestration-log-template.md
  EPIC-001-short-name/
    epic.md
    state.yaml
    orchestration-log.md
    stories/
      STORY-001-short-name.md
      STORY-002-short-name.md
```

## Epic State

Each epic should track:

- epic id
- title
- status
- business outcome
- scope
- non-goals
- success criteria
- assumptions
- decisions
- blockers
- story list
- story dependencies
- current active story
- next recommended story
- approvals
- handoff history
- related AJA memory entries

## Epic Statuses

Use:

- `intake`
- `needs-clarification`
- `decomposed`
- `approved`
- `in-progress`
- `blocked`
- `complete`
- `deferred`

## Story Statuses

Use:

- `identified`
- `ready-for-apa`
- `planned-by-apa`
- `ready-for-aia`
- `in-aia`
- `implemented`
- `in-ava`
- `changes-requested`
- `accepted`
- `memory-updated`
- `blocked`
- `deferred`

## State Update Rules

AEA must update epic state when:

- an epic is created
- stories are added, removed, split, merged, or reordered
- the user approves or rejects decomposition
- APA produces or changes a story brief
- AIA begins or completes implementation
- AVA finds blockers or accepts the story
- AJA memory is updated or deemed not required
- blockers, assumptions, decisions, or deviations change
- the next recommended story changes

## Orchestration Log

The orchestration log should append dated entries for:

- user approvals
- material decisions
- tool handoffs
- status changes
- blockers
- deviations from plan
- re-review loops

Keep the log factual and concise.
