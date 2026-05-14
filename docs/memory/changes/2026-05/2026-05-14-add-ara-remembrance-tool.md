# 2026-05-14 — Add ARA remembrance tool

## Date

2026-05-14

## Status

Accepted

## Affected areas

- `/docs/memory/areas/platform-tooling.md`

## Intent

Add ARA (AI Remembering Army) as a narrow A*A tool for explicit, short-lived developer-requested conversational remembrance. The goal is to preserve temporary agent guidance across nearby conversations without turning it into project memory, rules, documentation, task tracking, or automatic memory extraction.

## What changed

ARA was added as a new Cursor skill under `.cursor/skills/ara/`.

The implementation added:

- an ARA skill entry point with opt-in loading
- runtime, tool contract, Remembrance Store, and output template references
- a minimal `/ara` command wrapper
- an `ara.mdc` lightweight rule
- an optional `ara-remembrance-reviewer` specialist
- a starter Remembrance Store at `docs/ara/remembrance-store.md`
- README and repository overview documentation for ARA
- platform tooling memory for future agents

## Why it changed

Developers sometimes need an agent to remember temporary conversational guidance, such as branch-local assumptions or collaboration preferences, across nearby chats. Storing that in project rules or AJA memory would overstate its durability and affect the wrong audience.

## Files, modules, or boundaries affected

- `.cursor/skills/ara/SKILL.md`
- `.cursor/skills/ara/references/`
- `.cursor/commands/ara.md`
- `.cursor/rules/ara.mdc`
- `.cursor/agents/ara-remembrance-reviewer.md`
- `docs/ara/remembrance-store.md`
- `README.md`
- `REPO_OVERVIEW.md`
- `docs/memory/areas/platform-tooling.md`

## Behaviour notes

ARA stores only developer-requested remembrances. It must not infer memories automatically.

The Remembrance Store is Markdown with frontmatter. Active items should remain minimal: created date, review date, and statement. The default review cadence is two days.

The always-on ARA rule should make agents read `docs/ara/remembrance-store.md` before substantive workspace work so relevant active remembrances are applied across nearby conversations. Full ARA doctrine remains opt-in for managing the store.

ARA asks the developer whether due items should be kept, edited, forgotten, or promoted. Promotion moves durable guidance to the correct destination, such as `.cursor/rules/`, AJA memory, or docs.

## Design notes

ARA is intentionally separate from AJA:

- ARA is temporary, developer-requested conversational remembrance.
- AJA is durable implementation memory under `/docs/memory/`.

ARA follows the platform conventions for opt-in skill loading, progressive references, thin commands, lightweight rules, explicit integrations, specialist transparency, documentation updates, and AJA memory for meaningful platform changes.

## Risks and limitations

ARA v1 does not include an automated scheduler. Periodic review is performed by the ARA workflow when invoked or when a developer explicitly asks the agent to remember, recall, or review items.

The main risk is scope drift: ARA could become a junk drawer if agents store project facts, task status, implementation notes, or inferred memories. Future agents should enforce the "one job only" boundary.

## Follow-up work

- Consider whether a lightweight reminder mechanism is needed after ARA usage stabilizes.
- Avoid adding complex metadata unless a repeated practical need appears.

## Related memory

Area memory:

- `/docs/memory/areas/platform-tooling.md`

Decision records:

- None

Related change entries:

- `/docs/memory/changes/2026-05/2026-05-12-add-aoa-tool-onboarding.md`
