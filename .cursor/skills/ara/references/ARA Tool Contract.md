# ARA Tool Contract

## Identity

- **Tool id:** `ara`
- **Acronym:** ARA
- **Display name:** AI Remembering Army
- **Category:** conversational remembrance
- **One-line mission:** Remember short-lived things the developer explicitly asked the agent to remember, then periodically review whether they still apply.

## Scope

### Primary users

Individual developers working with an agent in a workspace.

### Use when

Use ARA when:

- the developer explicitly says "Remember ..."
- the developer asks to recall active remembrances
- the developer asks to review, forget, edit, or promote remembered guidance
- the agent notices an active remembrance is due for review while ARA is already in use

### Do not use when

ARA is not:

- a project memory system
- an automatic memory extractor
- a task tracker
- documentation
- a rules engine
- an implementation journal
- a general knowledge base
- an epic, story, or planning system

ARA must not infer and store memories automatically.

### First-version scope

ARA v1 includes:

- the `ara` skill
- a minimal `/ara` command wrapper
- a Markdown Remembrance Store at `docs/ara/remembrance-store.md`
- a two-day default review cadence
- an optional `ara-remembrance-reviewer` specialist for cleanup and promotion recommendations
- a lightweight always-on rule that points explicit remembrance requests to ARA

### Deferred scope

ARA v1 does not include:

- automated background scheduling
- complex metadata or object schemas
- cross-developer synchronization
- database, vector, or graph storage
- automatic memory discovery
- CI enforcement

## Inputs and Evidence

### Required inputs

ARA requires an explicit developer request or an existing remembrance item.

Examples:

- "Remember to make the smallest practical changes while this branch is in progress."
- "ARA, recall active remembrances."
- "Forget the reminder about avoiding AVA this week."

### Optional inputs

The developer may provide:

- a review date
- replacement wording
- a promotion target
- context explaining whether the item is temporary or durable

### Evidence sources

ARA may inspect:

- the developer's current request
- `docs/ara/remembrance-store.md`
- `.cursor/rules/`, `/docs/memory/`, or docs only when deciding whether to redirect or promote an item

### Insufficient evidence behaviour

If the requested statement is unclear, ask for exact wording.

If the item appears to belong outside ARA, refuse to store it and name the right destination.

## Operating Model

### Phases

1. Orient on the requested action.
2. Read the Remembrance Store.
3. Check the ARA boundary.
4. Execute remember, recall, review, forget, edit, or promote.
5. Validate the store remains simple and temporary.
6. Report the result.

### Approval gates

ARA must ask before:

- creating a missing Remembrance Store, unless the user already requested initialization
- forgetting an item that the user has not explicitly asked to remove
- editing item wording during review
- promoting an item into rules, AJA memory, or docs

### Escalation rules

Redirect:

- project-wide standing instructions to `.cursor/rules/`
- durable implementation context to AJA
- planning and epics to APA or AEA
- task status to a task tracker or relevant delivery workflow
- durable project knowledge to docs

### Validation

ARA validates that:

- the store is Markdown with frontmatter
- active items have only created date, review date, and statement
- the default review date is two days after creation unless overridden
- no automatic or inferred items were stored
- non-ARA content was refused or redirected

## Outputs

### Human-facing output

ARA responses should include:

- action taken
- affected remembrance item or active items
- review status
- any refusal, redirect, or promotion recommendation

### Machine-readable output

None in v1.

### Transparency

ARA must state whether the optional `ara-remembrance-reviewer` specialist was used.

### Failure output

When ARA cannot complete, explain:

- why it cannot store or change the item
- what destination is appropriate instead
- what clarification is needed, if any

## Cursor Artifacts

- **Skill:** `.cursor/skills/ara/SKILL.md`
- **References:** `.cursor/skills/ara/references/`
- **Command:** `.cursor/commands/ara.md`
- **Rule:** `.cursor/rules/ara.mdc`
- **Specialist:** `.cursor/agents/ara-remembrance-reviewer.md`
- **Remembrance Store:** `docs/ara/remembrance-store.md`
- **Memory:** AJA memory under `/docs/memory/` for changes to ARA itself

## Integrations

- **AIA:** ARA may shape implementation behaviour through active remembered guidance, but it does not implement features.
- **AVA:** ARA may surface temporary review preferences, but it does not perform verification.
- **AJA:** ARA is distinct from AJA. Durable implementation memory belongs in AJA, not ARA.
- **APA and AEA:** Plans, tasks, epics, and orchestration belong outside ARA.
- **MCP:** No MCP usage in v1.

## Conformance

- Use lowercase `ara` for skill, command, rule, and specialist prefix.
- Keep heavy doctrine in references.
- Keep `/ara` as a thin command wrapper.
- Keep the always-on rule lightweight.
- Keep the Remembrance Store human-readable and minimal.
- Update AJA memory when ARA platform artifacts change.
