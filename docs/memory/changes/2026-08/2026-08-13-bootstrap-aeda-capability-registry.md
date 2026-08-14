# 2026-08-13 — Bootstrap AEDA capability registry

## Date

2026-08-13

## Status

Accepted — incorporated into stabilized AEDA v1 contract baseline

## Affected areas

- `/docs/memory/areas/platform-tooling.md`

## Intent

Make shipped A*A tools and specialist families deterministically discoverable by capability without introducing peer coupling or claiming an executable AEDA runtime.

## What changed

- Defined AEDA registry ownership, deterministic bootstrap, lifecycle and health semantics, a provider-neutral lookup/mutation port, and collision/version precedence.
- Added a canonical initial seed covering all shipped A*A tools and typed AEA, APA, AIA, AVA, AJA, and ARA specialist-family records.
- Added stable security, performance, operability, domain, release, and customer-outcome capability ids.
- Marked product signal triage, portfolio prioritization, release management, and customer outcome validation explicitly unavailable.
- Bound AEDA runtime discovery and managed participation envelopes to an immutable registry snapshot.
- Resolved the registry portion of `AVA-F-AEDA-001`: bootstrap and collision behavior are deterministic, while typed family resolution returns eligible and rejected members plus one selected member under the owning tool's versioned selector policy.

## Why it changed

Capability requests could describe a need, but AEDA had no canonical registry owner, bootstrap source, lookup contract, or initial provider records. Existing tools therefore could not be resolved deterministically.

## Files, modules, or boundaries affected

- `.agents/skills/aeda/SKILL.md`
- `.agents/skills/aeda/references/AEDA Capability Manifest and Discovery Protocol.md`
- `.agents/skills/aeda/references/AEDA Initial Capability Registry.md`
- `.agents/skills/aeda/references/AEDA Department Participation Contract.md`
- `.agents/skills/aeda/references/AEDA Provider Adapter Contract.md`
- `.agents/skills/aeda/references/AEDA Runtime Prompt.md`
- `.agents/skills/aeda/references/AEDA Tool Contract.md`
- `docs/a-star-a-platform/overview.md`
- `docs/memory/areas/platform-tooling.md`
- `docs/memory/changes/2026-08/2026-08-13-add-aeda-department-orchestration.md`

## Behaviour and design notes

AEDA owns the normalized per-run registry snapshot, while tools and specialist families own their manifests. Manual seed records keep current artifacts discoverable; explicit frontmatter can supersede the same owner's seeded record under version rules. Provider adapters may overlay expiring health only.

Capability lookup is exact and snapshot-bound. Specialist-family records are typed: the registry applies the owning tool's selector to ordered member records and cannot dispatch a bare family id. Explicitly unavailable records prevent adjacent providers from being treated as product, portfolio, release-execution, or measured customer-outcome capabilities.

## Risks and limitations

AEDA v1 still ships doctrine and contracts only. The registry port, bootstrap algorithm, typed family dispatcher, health overlays, revisions, and tombstones have no executable implementation or persistent registry service in this repository.

The manual seed must be updated when shipped tools or specialist families change until provider-owned frontmatter manifests are adopted.

Registry scenarios remain part of the typed conformance pack, which now contains 81 scenarios after five execution-economics scenarios were added. Their contract/static fixtures do not certify an executable registry, engine, provider adapter, or department runtime.

## Follow-up work

- Implement and exercise the registry port and typed specialist-family dispatch in a future runtime without changing these provider-neutral semantics.
- Keep the manual seed and selector/member records aligned when shipped tools or specialist families change.
- Produce executable conformance evidence before making runtime or adapter certification claims.

## Related memory

Area memory:

- `/docs/memory/areas/platform-tooling.md`

Decision records:

- None

Related change entries:

- `/docs/memory/changes/2026-08/2026-08-13-add-aeda-department-orchestration.md`
