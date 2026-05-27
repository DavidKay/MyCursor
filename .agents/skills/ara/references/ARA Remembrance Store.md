# ARA Remembrance Store

ARA stores active remembrances in a simple Markdown file with frontmatter:

- default path: `docs/ara/remembrance-store.md`
- format: Markdown with YAML frontmatter
- ownership: developer-requested, short-lived conversational remembrance

The store is intentionally small. Do not replace it with a database, object graph, complex schema, vector store, or inferred memory system.

## Store Frontmatter

Use this frontmatter:

```yaml
---
ara_store_version: 1
last_reviewed: YYYY-MM-DD
default_review_after_days: 2
---
```

## Store Body

Use this structure:

```markdown
# ARA Remembrance Store

This file contains short-lived remembered items explicitly requested by the developer.

ARA applies active remembered items until they are reviewed, forgotten, or promoted elsewhere.

## Active

### R-YYYY-MM-DD-NNN

Created: YYYY-MM-DD
Review: YYYY-MM-DD

Remember ...
```

## Remembered Item Contract

A remembered item has only:

- created date
- review date
- statement

Do not add scope, confidence, classification, task status, detailed source metadata, or lifecycle state fields in v1.

## ID Format

Use:

```text
R-YYYY-MM-DD-NNN
```

Examples:

- `R-2026-05-14-001`
- `R-2026-05-14-002`

Increment `NNN` for multiple remembrances created on the same day.

## Review Date

Default the review date to two days after the created date.

If the developer specifies a different review date, use the developer's date.

## Active Items

Anything under `## Active` is considered active and may shape agent behaviour during ARA-aware work.

If an active item's `Review` date is today or earlier, ARA should ask the developer whether to keep, edit, forget, or promote it.

## Forgetting

Forgetting normally removes the item from `## Active`.

ARA does not require an audit trail for forgotten items. If the developer wants one, add a brief section such as `## Removed`, but do not turn it into a detailed history.

## Promotion

Promotion moves an item out of ARA:

- project-wide standing instruction: `.cursor/rules/`
- durable implementation context: `/docs/memory/` through AJA
- durable project knowledge: docs
- planning or delivery state: APA, AEA, or task tracker

After promotion, remove the active ARA item unless the developer asks to keep it temporarily.

## Missing Store Behaviour

If `docs/ara/remembrance-store.md` is missing, ask before creating it unless the user explicitly asked to initialize or create ARA storage.
