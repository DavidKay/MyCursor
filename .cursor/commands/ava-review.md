# AVA — full verification review

Run a structured **AVA (AI Verification Army)** review of the code change, PR, or files the user indicates.

## Preferred invocation

Use the **project skill `ava`** (type `/ava` in Agent chat, or ensure `.cursor/skills/ava/SKILL.md` and its `references/` are in context). That matches Cursor’s Agent Skills layout and progressive loading.

This command is intentionally a thin wrapper. Treat `.cursor/skills/ava/SKILL.md` plus `references/` as canonical doctrine.

**MCP:** With `.cursor/mcp.json` enabled, use **azure-devops** and **github** tools to load Azure Boards work items and GitHub PR context when the user references tickets or PRs.

## Required context

If the skill is not auto-attached, include these reference files:

- @.cursor/skills/ava/references/AVA Runtime Prompt.md
- @.cursor/skills/ava/references/AVA Master Prompt.md
- @.cursor/skills/ava/references/AVA Communication Protocol.md
- @.cursor/skills/ava/references/AVA Canonical Severity and Confidence Model.md
- @.cursor/skills/ava/references/AVA Review Tiers.md
- @.cursor/skills/ava/references/AVA Specialist Selection Matrix.md
- @.cursor/skills/ava/references/AVA Overlap Arbitration and Ownership Precedence.md
- @.cursor/skills/ava/references/AVA CAR Template.md

Optional orientation: @.cursor/skills/ava/references/AVA Master Index.md
Optional calibration and telemetry:
- @.cursor/skills/ava/references/AVA Calibration Pack.md
- @.cursor/skills/ava/references/AVA Review Metrics Scorecard.md

Specialist behaviour is defined under `.cursor/agents/`. Pull in **only** the specialist specs that match the change (risk, domains touched, blast radius). Do not load every specialist for trivial edits; invoke broadly for large or high-risk changes, per the Master Prompt.

**Subagent `name:` (Cursor):** Each agent file’s YAML frontmatter uses **`name: ava-<reviewer-kebab>-reviewer`**, derived from the spec’s **Agent Name** (e.g. `ava-architecture-and-boundaries-reviewer`). That is the delegation / **`/…`** handle—not catalogue codes like `AVA-AB-002`. The **AVA skill** is separately **`name: ava`** in `.cursor/skills/ava/SKILL.md` (orchestration), not a specialist reviewer.

## Execution

1. Follow the **AVA Runtime Prompt** for session flow, phases, and final output shape.
2. Obey the **Master Prompt** for evidence, quality bar, and human-facing reporting rules.
3. Use the **Communication Protocol** for all internal specialist deliberation (schemas, merge/withdraw/challenge rules).
4. Assign a tier first using **AVA Review Tiers** and choose specialists deterministically using **AVA Specialist Selection Matrix**.
5. Apply **Overlap Arbitration and Ownership Precedence** during convergence; near-duplicate findings must not survive final output.
6. Classify every finding with the **Canonical Severity and Confidence Model**.
7. In the **human-facing final output**, use `@.cursor/skills/ava/references/AVA CAR Template.md` as the canonical report contract for section order, field order, and council execution transparency.
8. In every finding, include **Location** with file path and line number(s)/range(s); include multiple locations where the finding spans files.
9. After the investigation is concluded, archive a persistent record in `docs/ava-investigations/` using `docs/ava-investigations/ava-investigation-record-template.md` and filename format `YYYY-MM-DD-short-topic.md`, then add it to `docs/ava-investigations/README.md` index.

If scope is unclear, ask what to review (paths, diff, or PR) before proceeding.

**Parallel council:** When the user wants **Phase 2 in parallel + parent Phase 3-4 merge**, use **`/ava-review-parallel`** so the workflow is explicit. (That command duplicates only the parallel orchestration steps; doctrine and `@` references stay the same.)
