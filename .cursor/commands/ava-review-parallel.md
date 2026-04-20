---
name: ava-review-parallel
description: >-
  Run AVA in parallel council mode — Phase 2 specialist subagents in parallel,
  then parent Phase 3-4 merge and Phase 5 human-facing report. Use for broad or high-risk
  reviews when wall-clock speed matters.
---

# AVA — parallel council review

Run **AVA (AI Verification Army)** using **parallel council mode**: the **parent** Agent delegates **Phase 2** (often called Round 1) to multiple **readonly specialist subagents**, then performs **Phase 3-4** (deliberation and convergence) in the parent before producing **Phase 5** (human report)—not a single long simulated council in one reply.

Full detail lives in **`.cursor/skills/ava/SKILL.md`** → **Parallel council mode**. This command is intentionally a thin wrapper; for orchestration doctrine, treat `SKILL.md` + AVA references as canonical.

## Preferred invocation

Attach the **`ava`** skill or ensure doctrine is in context, same as `/ava-review`.

**MCP:** With `.cursor/mcp.json` enabled, use **azure-devops** and **github** when the user references tickets or PRs.

## Required context

If the skill is not auto-attached, include:

- @.cursor/skills/ava/references/AVA Runtime Prompt.md
- @.cursor/skills/ava/references/AVA Master Prompt.md
- @.cursor/skills/ava/references/AVA Communication Protocol.md
- @.cursor/skills/ava/references/AVA Canonical Severity and Confidence Model.md
- @.cursor/skills/ava/references/AVA Review Tiers.md
- @.cursor/skills/ava/references/AVA Specialist Selection Matrix.md
- @.cursor/skills/ava/references/AVA Overlap Arbitration and Ownership Precedence.md
- @.cursor/skills/ava/references/AVA CAR Template.md

Optional: @.cursor/skills/ava/references/AVA Master Index.md
Optional: @.cursor/skills/ava/references/AVA Calibration Pack.md and @.cursor/skills/ava/references/AVA Review Metrics Scorecard.md

**Subagent `name:`:** Each specialist is **`ava-<reviewer-kebab>-reviewer`** in YAML frontmatter under `.cursor/agents/` (not catalogue codes like `AVA-CL-007`). The orchestration skill is separately **`name: ava`**.

### How many subagents? Who picks them?

There is **no fixed number** (not “always five”). **`N`** is chosen in **Phase 1** by the **parent Agent** using the **AVA Master Prompt** / **Runtime Prompt**: which domains the change touches, how large or risky it is, and whether to start broad and narrow later. The **user** can also say explicitly (e.g. “include security + correctness + tests only”).

**Illustrative examples** in `README.md` may show **four** specialists in one prompt; a **demo council** in chat might use **five** for coverage—that is **not** a configured list in this repo. If **`N`** is large, run **waves** (~3–4 concurrent subagents per wave) because Cursor and cost limits make “all 24 at once” impractical.

Apply tier caps from `AVA Review Tiers.md` by default:
- Tier 1: 1-3 specialists
- Tier 2: 3-6 specialists
- Tier 3: up to 10 specialists (typical 4-8), starting with required specialists from the selection matrix

## Execution (mandatory)

1. **Phase 1 — Orientation + Tiering:** What changed, risk, blast radius, and which tier (Tier 1/2/3) applies from **AVA Review Tiers**.
2. **Selection:** choose specialists using **AVA Specialist Selection Matrix** and enforce tier limits (do not exceed limits unless user explicitly asks).
3. **Phase 2 (parallel Round 1):** In the **same parent turn**, issue multiple **subagent / Task** delegations (waves of ~**3-4** if **N** is large). Give each subagent the **identical** scope (paths, diff, links) plus its spec and a pointer to the canonical severity/confidence reference. Require **candidate findings only**, with **provisional IDs** per specialist per **`AVA Communication Protocol.md` §5.1** (e.g. `CL-C-001`, `ST-C-001` for Security / AVA-ST-013, ...).
4. **Phase 3-4 (parent merge; often Round 2):** Merge Phase 2 outputs; run convergence per the **Communication Protocol** and apply **AVA Overlap Arbitration and Ownership Precedence** so near-duplicates are merged or withdrawn.
5. **Convergence pressure:** stop adding waves when a full wave adds no new non-duplicate Medium+ finding.
6. **Phase 5 (final report):** produce output per Runtime + Master prompts using `@.cursor/skills/ava/references/AVA CAR Template.md` as the canonical report contract; classify with Canonical Severity/Confidence; list all Phase 2 `ava-*-reviewer` subagents that ran (and note if any planned specialists did not return output); and require **Location** in every finding (file path + line(s)/range(s), multi-file allowed).
7. **Archive (mandatory):** after conclusion, write a persistent record to `docs/ava-investigations/` using `docs/ava-investigations/ava-investigation-record-template.md`, name the file `YYYY-MM-DD-short-topic.md`, and add it to the index in `docs/ava-investigations/README.md`.

If scope is unclear, ask what to review before delegating subagents.
