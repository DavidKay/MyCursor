# AVA Investigations Archive

This folder is the persistent archive for completed AVA investigations.

Use it to keep a durable, searchable record of what happened, what was decided, and what follow-up was required.

## Purpose

- Preserve investigation outcomes as repository memory.
- Make repeated incidents faster to diagnose.
- Keep investigation records consistent across independent runs.

## Required Template

Every archived investigation record must be created from `docs/ava-investigations/ava-investigation-record-template.md`.

Do not change section names or section order in individual investigation files.

## File Naming Convention

Use this format for investigation files:

`YYYY-MM-DD-short-topic.md`

Examples:

- `2026-04-20-payment-timeout-regression.md`
- `2026-04-22-webhook-retry-storm.md`

## Record Lifecycle

When an AVA investigation concludes:

1. Create a new file in this folder using `ava-investigation-record-template.md`.
2. Fill all required metadata fields and sections.
3. Add a new entry to the index below.

No backfill is required. Apply this process to new investigations going forward.

## Investigation Index

Add the newest item at the top.

- `YYYY-MM-DD` - `[Short investigation title](./YYYY-MM-DD-short-topic.md)` - `Outcome status`

