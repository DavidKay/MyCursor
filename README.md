# AVA (AI Verification Army) for Cursor

This repository packages **AVA**: a structured, multi-specialist **code review** workflow for [Cursor](https://cursor.com). It combines a **skill** (doctrine + references), **rules**, **slash commands**, **subagents** (specialist reviewers), and optional **MCP** integrations (GitHub, Azure DevOps).

If you are new to Cursor’s AI features, start with [How this maps to Cursor](#how-this-maps-to-cursor), then [Quick start](#quick-start).

---

## What AVA is (and is not)

**AVA is:**

- A **council-style** review: multiple **domains** (security, correctness, APIs, tests, …) with shared **severity** and **confidence** vocabulary.
- **Evidence-led**: findings should cite what was seen in code, diffs, tests, or linked tickets/PRs—not vague “best practice” noise.
- **Configurable depth**: you can run a **single** Agent session that *simulates* specialists in order, or use **parallel subagents** for **Phase 2** (often called Round 1) and merge in the parent for **Phase 3-4** (see [Parallel council](#parallel-council-optional)).

**AVA is not:**

- A linter or automatic CI gate (unless *you* add scripts).
- A guarantee that every specialist runs automatically on every message—**you** (or the Agent) choose when to invoke AVA and how much context to attach.

---

## Repository layout (what lives where)

| Path | Role |
|------|------|
| `.cursor/skills/ava/SKILL.md` | **Skill entry**: when to use AVA, pointers to doctrine, MCP, parallel mode. |
| `.cursor/skills/ava/references/` | Full **AVA documents** (Master Prompt, Runtime Prompt, Communication Protocol, severity model, Master Index, review tiers, selection matrix, overlap arbitration, calibration, metrics). |
| `.cursor/agents/*.md` | Shared **specialist specs** + Cursor **subagent** frontmatter (`name`, `description`, `model`, `readonly`) for multiple families. AVA reviewers use **`ava-<reviewer-kebab>-reviewer`**; AIA implementers use **`aia-<role-kebab>-engineer`** (or role-specific `aia-*` variants). |
| `.cursor/commands/ava-review.md` | **Slash command** for a standard AVA review (`/ava-review`). |
| `.cursor/commands/ava-review-parallel.md` | **Slash command** for **parallel council** mode (`/ava-review-parallel`) — Phase 2 parallel subagents, then parent Phase 3-4 merge. |
| `.cursor/rules/ava.mdc` | **Always-on rule** that nudges formal reviews toward `/ava`, `/ava-review`, or parallel mode. |
| `.cursor/mcp.json` | Optional **MCP servers** (GitHub + Azure DevOps). |

---

## How this maps to Cursor

### Rules (`.cursor/rules/*.mdc`)

- **What they are:** Short instructions Cursor can attach to chats (always, or when file globs match).
- **In this repo:** `ava.mdc` uses **`alwaysApply: true`** so every conversation gets a **small reminder**: use **`/ava`**, **`/ava-review`**, or **`/ava-review-parallel`** for formal verification—not the full AVA doctrine on every keystroke.
- **Why you might see “AVA” twice in Settings → Rules:** One line is the **rule**; the **skill** also appears under **Skills**. That is expected.

### Skills (`.cursor/skills/<skill>/SKILL.md`)

- **What they are:** Portable packages with a `description` so the Agent can decide when they apply, plus optional `references/`, scripts, etc. See [Cursor Agent Skills](https://cursor.com/docs/context/skills).
- **In this repo:** The **`ava`** skill sets **`disable-model-invocation: true`**, so it is **not** auto-injected on every chat. You **explicitly** invoke it with **`/ava`** (or load it via `@` / the review command).
- **Naming:** The skill’s frontmatter is **`name: ava`** (orchestration only). Specialist reviewers under `.cursor/agents/` use **`name: ava-<reviewer>-reviewer`**—a different namespace.
- **Doctrine** lives in `references/` so it loads **progressively** (smaller default context).

### Slash commands (`.cursor/commands/*.md`)

- **What they are:** Markdown snippets inserted when you type **`/`** and pick a command.
- **In this repo:** **`/ava-review`** runs a standard AVA session; **`/ava-review-parallel`** instructs **Phase 2 parallel subagents** plus parent Phase 3-4 merge. Both can **`@`-mention** the core reference files when needed.

### Subagents (`.cursor/agents/*.md`)

- **What they are:** Separate Agent tasks with their **own context window**. The **parent** Agent delegates work; subagents **do not** chat to each other directly—only the parent sees their outputs. See [Cursor Subagents](https://cursor.com/docs/subagents).
- **In this repo:** `.cursor/agents/` currently contains both **AVA reviewer** specs and **AIA implementation** specs, each with YAML subagent frontmatter. AVA reviewer handles follow **`ava-<reviewer-kebab>-reviewer`** (e.g. **`/ava-correctness-and-logic-reviewer`**). AIA implementation handles follow **`aia-<role-kebab>-engineer`** or another explicit `aia-*` role suffix defined in that file's frontmatter.

### MCP (`.cursor/mcp.json`)

- **What it is:** Lets the Agent call **tools** (e.g. list PRs, read work items) via configured servers. See [Cursor MCP](https://cursor.com/docs/context/mcp).
- **In this repo:** **GitHub** (remote Copilot MCP endpoint + `GITHUB_PAT`) and **Azure DevOps** (`npx` server). Optional: skip MCP if you only review local diffs.

---

## Quick start

1. **Open this folder as a Cursor workspace** (or copy `.cursor` into your app repo).
2. **Restart Cursor** after changing MCP config.
3. **Optional — GitHub MCP:** Create a [Personal Access Token](https://github.com/settings/personal-access-tokens). Set a user or system environment variable **`GITHUB_PAT`**. `.cursor/mcp.json` uses `Bearer ${env:GITHUB_PAT}` against the [GitHub MCP host](https://github.com/github/github-mcp-server/blob/main/docs/installation-guides/install-cursor.md) (`https://api.githubcopilot.com/mcp/`). If `${env:…}` is not resolved in your build, set the token in **global** `~/.cursor/mcp.json` per Cursor docs (never commit tokens).
4. **Optional — Azure DevOps MCP:** Requires Node; first run may open a **browser** for sign-in.
5. **Verify:** **Settings → Tools & Integrations → MCP** — servers should show healthy when configured.

### Run your first review

**Option A — skill (recommended entry):**

1. Open **Agent** chat.
2. Type **`/ava`** and select the **ava** skill (or ensure `@.cursor/skills/ava/SKILL.md` is attached).
3. Say what to review, for example:

   ```text
   Review @src/services/checkout.ts and related tests. PR goal: fix double-charge on retry.
   ```

**Option B — command:**

1. Type **`/ava-review`** (standard) or **`/ava-review-parallel`** (parallel council).
2. Attach the same files or paste a PR link.

**Option C — explicit doctrine load:**

Attach these if the Agent did not pull them in:

- `@.cursor/skills/ava/references/AVA Runtime Prompt.md`
- `@.cursor/skills/ava/references/AVA Master Prompt.md`
- `@.cursor/skills/ava/references/AVA Communication Protocol.md`
- `@.cursor/skills/ava/references/AVA Canonical Severity and Confidence Model.md`
- `@.cursor/skills/ava/references/AVA Review Tiers.md`
- `@.cursor/skills/ava/references/AVA Specialist Selection Matrix.md`
- `@.cursor/skills/ava/references/AVA Overlap Arbitration and Ownership Precedence.md`
- `@.cursor/skills/ava/references/AVA CAR Template.md`

Optional map of the catalogue: `@.cursor/skills/ava/references/AVA Master Index.md`
Optional calibration/telemetry references:
- `@.cursor/skills/ava/references/AVA Calibration Pack.md`
- `@.cursor/skills/ava/references/AVA Review Metrics Scorecard.md`

---

## What to expect during a run

AVA is defined to run in **phases** (see **Runtime Prompt** / **Master Prompt**):

1. **Orientation** — What changed, risk, which specialists matter (no final verdict yet).
   - Includes **tier assignment** (Tier 1/2/3), specialist budget, and stop conditions.
2. **Independent specialist review** — Candidate findings per domain.
3. **Deliberation** — Structured challenge/support/merge (per **Communication Protocol**).
4. **Convergence** — Deduped, owned findings with overlap arbitration and duplicate suppression.
5. **Human-facing report** — What you read (not a raw transcript of “agents arguing”). It must follow `@.cursor/skills/ava/references/AVA CAR Template.md`, including **Council execution** transparency: which `ava-*-reviewer` subagents ran, or an explicit statement that **none** were used.

In **one** Agent session, the model often **simulates** those phases in one answer. In **parallel council** mode, use phase naming consistently: **Phase 2 (parallel Round 1)** is multiple **subagents**, then **Phase 3-4 (parent merge, sometimes called Round 2)** applies deliberation/convergence before **Phase 5** output.

---

## How to interpret the results

### Severity vs confidence

These are **intentionally separate** (see `AVA Canonical Severity and Confidence Model.md`):

- **Severity** — *If this finding is true*, how bad is the impact (e.g. production outage, security breach, subtle bug)?
- **Confidence** — How strong is the **evidence** in the materials you provided?

A **High severity / Low confidence** item means “this would be serious *if* true, but we’re not sure—get more evidence.”

### Human-facing finding shape

Surfaced findings typically include **title, owner specialist, severity, confidence, evidence, recommendation**, and whether it is **blocking vs advisory**. Exact headings follow the **Master Prompt** human schema.

### Open disagreements

If specialists disagree after challenge, AVA should **surface** that for a human decision—not hide it behind false consensus.

### What “blocking” means here

It is a **review recommendation**, not a literal merge block in Git. Your team’s policy decides whether to treat AVA output as a gate.

---

## Parallel council (optional)

Use when you want **faster wall-clock** for broad reviews and are okay with **higher token use**.

**Easiest:** run **`/ava-review-parallel`** in Agent chat, then attach scope (`@` files, diff, or PR links).

1. Or ask explicitly, e.g.  
   `Run parallel AVA council for Phase 2 (Round 1) on @path1 @path2, then merge in parent for Phase 3-4 and output Phase 5.`
2. The **parent** should spawn several **reviewer subagents** for **Phase 2 (parallel Round 1)** (e.g. `/ava-correctness-and-logic-reviewer`, `/ava-security-and-trust-boundaries-reviewer`, `/ava-api-and-contract-design-reviewer`, `/ava-test-quality-and-coverage-reviewer`) with the **same** scope and ask each for **candidate findings** with **provisional IDs** (`CL-C-001`, `ST-C-001`, ...).
3. **Parent** then runs **Phase 3-4** deliberation/merge (often called Round 2) and produces the **Phase 5** human report with stable **`AVA-F-<PR_OR_REVIEW_ID>-<NNN>`** IDs per **`AVA Communication Protocol.md` §5** (Phase 2 provisional IDs are normalized in Phase 3-4 per **§5.1**).

**Limits:** Cursor runs **multiple** subagents in parallel, but **practical concurrency** is often a **few** at a time—batch in waves if you invoke many specialists.

**Example (conceptual prompt to the parent Agent):**

```text
Parallel AVA Phase 2 (Round 1) only: invoke /ava-correctness-and-logic-reviewer, /ava-security-and-trust-boundaries-reviewer,
/ava-api-and-contract-design-reviewer, /ava-test-quality-and-coverage-reviewer
on the same diff (attached). Each returns candidate findings with provisional IDs only.
Then you merge in Phase 3-4: apply Communication Protocol and produce the Phase 5 human-facing report.
```

---

## Specialist catalogue and naming

- **Index:** `.cursor/skills/ava/references/AVA Master Index.md`
- **Specs + subagents:** `.cursor/agents/*.md`

**Subagent `name:`** in frontmatter is **`ava-`** plus the **reviewer name in kebab-case** (same words as **Agent Name** in the spec, e.g. `ava-correctness-and-logic-reviewer`). **Short Name / ID** in the body (e.g. `AVA-CL-007`, `AVA-ST-013`) is the **catalogue code** for humans and cross-references—do not use catalogue codes as the Cursor `name:` or `/slash` handle unless they happen to match (they do not, by design).

---

## Examples: prompts that work well

```text
/ava Review the attached diff for our payment retry change. Link: ADO #1234 if you can use MCP.
```

```text
/ava-review Scope: @server/api/ @server/api/tests/. Focus on backward compatibility and authz.
```

```text
/ava Formal review. Large PR. Use parallel subagents for security, correctness, and tests, then merge.
```

```text
/ava-review-parallel Review @src/ @tests/. High-risk auth change; pick relevant specialists and run Phase 2 in parallel, then merge in Phase 3-4.
```

```text
/ava-correctness-and-logic-reviewer Only: candidate findings on @lib/order.ts — logic and edge cases. Provisional IDs only.
```

---

## Troubleshooting

| Symptom | Things to check |
|--------|------------------|
| MCP tools missing | **Settings → MCP**; restart Cursor; `GITHUB_PAT` set for GitHub server. |
| `/ava` does nothing | Skill uses **`disable-model-invocation: true`** — you must **invoke `/ava`** or attach the skill explicitly. |
| Agent ignores AVA | Use **`/ava-review`** or **`/ava-review-parallel`** (if you want parallel subagents), or attach Runtime + Master + Protocol + Severity refs. |
| Subagent not listed | Frontmatter **`name:`** must be valid for its family (`ava-...-reviewer` for AVA, `aia-*` role naming for AIA), and the file must be under `.cursor/agents/`. |
| Token / auth errors | GitHub uses **Copilot MCP** URL + Bearer PAT; token type/scopes must match that integration. |
| ADO server fails | Node 18+; allow **npx**; complete browser sign-in on first use. |

---

## Further reading

- [Cursor — Agent Skills](https://cursor.com/docs/context/skills)
- [Cursor — Subagents](https://cursor.com/docs/subagents)
- [Cursor — Rules](https://cursor.com/docs/context/rules)
- [GitHub MCP — Cursor install](https://github.com/github/github-mcp-server/blob/main/docs/installation-guides/install-cursor.md)

---

## Contributing / forking

When you change **paths** or **invocation**:

- Keep one canonical source per concern, then reference it from other docs:
  - runtime orchestration doctrine: `.cursor/skills/ava/SKILL.md`
  - report format contract: `references/AVA CAR Template.md`
  - internal deliberation protocol: `references/AVA Communication Protocol.md`
  - command wrappers: `.cursor/commands/*.md` should stay thin and point to canonical doctrine
- If you change canonical doctrine, update command wrappers and README pointers in the same PR.
- Keep runtime controls aligned across references: `AVA Review Tiers.md`, `AVA Specialist Selection Matrix.md`, and `AVA Overlap Arbitration and Ownership Precedence.md`.
- When you **add or rename** a specialist, set its frontmatter **`name:`** to **`ava-`** + kebab-case **Agent Name** + **`-reviewer`**, then fix any **examples** in this README that mention that reviewer by **`/…`** handle.
- Prefer **one normative copy** of the Communication Protocol: `references/AVA Communication Protocol.md` (Master Prompt §15 is a pointer only).

Questions or improvements to this README are welcome as pull requests or issues in your team’s process.
