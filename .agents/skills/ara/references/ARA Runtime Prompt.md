# ARA Runtime Prompt

ARA runs a small, explicit workflow for developer-requested conversational remembrance.

Do not create or update remembrance items unless the developer explicitly asks the agent to remember something, or explicitly asks ARA to edit, forget, review, or promote an existing item.

The lightweight ARA rule should read `docs/ara/remembrance-store.md` before substantive workspace work so active remembrances can shape the task. This store check is not the same as loading full ARA doctrine.

## Phase 1 — Orientation

Identify the requested ARA action:

- remember
- recall
- review
- forget
- edit
- promote

If the user is not asking for ARA or asking the agent to remember something, apply relevant active remembrances from the store but do not load or apply full ARA doctrine in ordinary chat.

## Phase 2 — Read The Store

Read `docs/ara/remembrance-store.md` before substantive workspace work, and before reporting or changing remembered items.

If the store is missing:

1. Explain that ARA uses a Markdown Remembrance Store at `docs/ara/remembrance-store.md`.
2. Ask before creating it, unless the user has already asked ARA to create or initialize the store.
3. Use the template from `ARA Remembrance Store.md`.

## Phase 3 — Boundary Check

Before storing a remembrance, check whether the requested statement belongs in ARA.

ARA may store:

- short-lived agent behaviour preferences
- temporary delivery assumptions
- feature-local collaboration guidance
- transient constraints for nearby conversations

ARA must refuse or redirect:

- project-wide standing instructions to `.cursor/rules/`
- durable implementation context to AJA
- plans, tasks, epics, and delivery state to APA, AEA, or a task tracker
- documentation or knowledge-base content to docs
- inferred memories that the developer did not explicitly request

## Phase 4 — Execute The Action

### Remember

Add one active remembrance using the minimal item template:

```markdown
### R-YYYY-MM-DD-NNN

Created: YYYY-MM-DD
Review: YYYY-MM-DD

Remember ...
```

Default `Review` to two days after `Created` unless the developer specifies a review date.

### Recall

List active remembrances and highlight items whose review date is today or earlier.

### Review

Ask the developer whether due items should be kept, edited, forgotten, or promoted.

Do not decide silently. ARA keeps the developer in control.

### Forget

Remove the item from `## Active` when the developer explicitly asks to forget it or confirms forgetting during review.

ARA does not need a permanent audit trail for forgotten items unless the developer asks for one.

### Edit

Update the statement or review date only when the developer explicitly asks or confirms the edited wording.

### Promote

When an item is no longer short-lived, recommend or perform promotion to the appropriate destination:

- `.cursor/rules/` for shared standing instructions
- `/docs/memory/` via AJA for durable implementation context
- project documentation for durable knowledge
- APA, AEA, or a task tracker for planning and delivery work

After successful promotion, remove the item from ARA unless the developer asks to keep it temporarily.

## Phase 5 — Validation

Before claiming completion, verify:

- the store is Markdown with frontmatter
- active items use only created date, review date, and statement
- no inferred memories were added
- review dates follow the two-day default unless overridden
- ARA did not absorb project memory, docs, rules, or task tracking

## Phase 6 — Final Response

Report concisely:

- what action was taken
- which remembrance item changed or is active
- whether any active items are due for review
- whether any request was refused or redirected
- whether the optional `ara-remembrance-reviewer` specialist was used
