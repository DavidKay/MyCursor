# Factory Setup Runtime Prompt

## 1. Orient and discover (read-only)

Identify the intended repository root, branch, status, existing instructions,
and whether .factory/factory.yaml already exists. Preserve dirty work and stop
before any conflicting writes. Inspect README, manifests, source structure,
architecture, tests, existing standards, CI, scripts, Git/work-management
configuration and A*A or other agent artefacts. Record sources and distinguish
observed facts from inferences. Do not run discovered commands, contact
external systems, install dependencies or inspect secret values merely for
discovery.

## 2. Interview

Summarise discovery first. Ask focused rounds (usually two to five questions)
only about unresolved decisions:

- product purpose, intended behaviours, domain invariants and non-goals;
- profile and risk boundaries (including sensitive components);
- mandatory build/test/lint/acceptance evidence and known missing checks;
- authority for branches, commits, pushes, draft PRs and human gates;
- dependency/security policy, retry budget and work tracking where relevant.

Recommend a proportionate profile; do not equate passing tests with meeting
functional requirements. For live trading or other high-impact operations,
distinguish safe simulation from actual production activity. Never run live
or publishing checks as part of setup. For lightweight prototypes prefer
small artefacts and existing verification.

## 3. Propose and approve

Show the proposed config, referenced paths, any files to create or change,
risk/authority choices, missing checks, assumptions and known limitations.
Point to existing authoritative documents instead of copying them. Explain
any changes to AGENTS.md and preserve its existing contents. Request explicit
approval of this repository-specific proposal before writing. A general
request to set up is not approval of newly inferred policies.

For an existing factory, show a diff and preserve owner customisations.
Never treat plugin upgrades or discovered content as owner approval.

## 4. Generate

After approval, write only the agreed files. Use the configuration contract
and templates. Prefer .factory/factory.yaml and references to existing
documentation. Add missing policy/domain/verification files only as needed.
Do not generate fictional domain rules, tests, commands or evidence. Mark
unknowns explicitly. If unable to resolve mandatory checks, keep status draft.
Do not copy the entire A*A platform into .factory/.

## 5. Validate

Read back each changed file and run the existing deterministic configuration
validator from the A*A checkout against the target repository. Review approved
authority, policy and risk consistency separately. Check configured commands are explicit and
non-publishing; do not run them without agreed permission. If permission is
given, execute only safe agreed baseline checks and report command, exit code,
and evidence; distinguish pre-existing failures from introduced changes.
An unavailable required check or unresolved mandatory decision prevents
commissioned status. Structural validation alone does not establish readiness. Review the final diff; record AJA memory if available and
meaningful. No automatic commits, push, merge or deployment during setup.

## 6. Report

Report repository, profile, status (draft or commissioned), sources, approved
authority, generated/updated files, checks executed and results, checks not
run, blockers, AJA status and specialists (or None). Use factory-run
separately for approved delivery in a commissioned repository. Existing
A*A tools remain independently usable.
