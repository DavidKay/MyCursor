# Factory Setup Runtime Prompt

## 1. Orient and discover (read-only)

Identify the intended repository root, branch, status, existing instructions,
and whether .factory/factory.yaml already exists. Preserve dirty work and stop
before any conflicting writes. Inspect README, manifests, source structure,
architecture, tests, existing policies, standards, engineering processes,
PR/work-item templates, reusable patterns, CI, scripts, Git/work-management
configuration and A*A or other agent artefacts. Record sources and distinguish
observed facts from inferences. Do not run discovered commands, contact
external systems, install dependencies or inspect secret values merely for
discovery.

## 2. Interview

Summarise discovery first. Ask focused rounds (usually two to five questions)
only about unresolved decisions:

- product purpose, intended behaviours, domain invariants, architecture and non-goals;
- profile, policies, standards and risk boundaries (including sensitive components);
- engineering processes and output templates: assess the eight defaults in
  the Factory Setup Templates reference using the discovery procedure below;
  assess reusable implementation patterns separately;
- mandatory build/test/lint/acceptance evidence, affected-component test selection,
  commands and environments, and known missing checks;
- authority for branches, commits, pushes, draft PRs and human gates;
- dependency/security policy, retry budget and work tracking where relevant.

For every configuration dimension, identify existing sources, recommend
proportionate additions for material gaps, or explain why none are needed.
Ask only about unresolved material decisions; reuse owner-approved conventions.
For production/high-risk products, distinguish structural/convention checks
from functional verification; establish how to select and run mandatory tests
for affected modules and their dependencies. Do not assume one suite covers all
components. If no reliable selection rule exists, agree a fallback or a blocker.

### Processes and templates (R1)

Discover existing equivalents before recommending new documents. Inspect
registered `processes` and `templates`, repository instructions, engineering
docs, contribution guides, ADR directories, and common native template
locations (case-insensitive names where appropriate): root or `docs/` PR
templates, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/PULL_REQUEST_TEMPLATE/`,
`.github/ISSUE_TEMPLATE/` (including issue forms), `.azuredevops/`,
`.gitlab/merge_request_templates/` and `.gitlab/issue_templates/`. Also
consider owner-provided conventions in the work tracker; do not query external
systems merely for this discovery. An ADR example may inform a starter but is
not necessarily a reusable template. Do not treat a template or process name
alone as proof of equivalence; inspect content and purpose.

Use the eight-purpose catalogue in the Factory Setup Templates reference.
For each purpose propose one of: reuse (reference an adequate existing
repository file), generate (copy the missing starter into `.factory/`), or
omit (owner-approved reason). A single existing document can cover several
purposes; register its path once. If alternatives conflict, ask the owner to
select the authoritative one; never silently replace or duplicate an existing
native template. If an external template has no repository file, ask whether
to supply a portable local equivalent or explicitly omit it.

Present one compact grouped proposal, not eight separate interviews. On fresh
commissioning, recommend all missing defaults, including when no documented
process exists; absence alone is not a reason to omit. Preserve existing
commissioned choices on review and offer missing defaults for explicit owner
approval rather than silently changing them. Follow sections 3–5 for the
approved file contents, contract references, validation and report. No new
skills, publishing operations, extra quality gates or required documents per
run are introduced by this catalogue.

Recommend a proportionate profile; do not equate passing tests with meeting
functional requirements. For live trading or other high-impact operations,
distinguish safe simulation from actual production activity. Never run live
or publishing checks as part of setup. For lightweight prototypes prefer
small artefacts and existing verification.

## 3. Propose and approve

Show the proposed config, referenced paths, any files to create or change,
risk/authority choices, missing checks, assumptions and known limitations.
Include each dimension in the proposal, explicitly justifying empty lists or
null architecture. Owner approval covers those omissions too. Record approved
omissions and their reasons in configuration comments or existing product
documentation; no separate checklist artefact is required.
Point to existing authoritative documents instead of copying them. Explain
any changes to AGENTS.md and preserve its existing contents. Request explicit
approval of this repository-specific proposal before writing. A general
request to set up is not approval of newly inferred policies.

For an existing factory, show a diff and preserve owner customisations.
Never treat plugin upgrades or discovered content as owner approval.

## 4. Generate

After approval, write only the agreed files. Use the configuration contract
and templates. Prefer .factory/factory.yaml and references to existing
documentation. Add missing domain, architecture, policy, standard, process,
template or pattern files only as agreed and needed.
Do not generate fictional domain rules, tests, commands or evidence. Mark
unknowns explicitly. If unable to resolve mandatory checks, keep status draft.
Do not copy the entire A*A platform into .factory/.

## 5. Validate

Read back each changed file and run the existing deterministic configuration
validator from the A*A checkout against the target repository. Review approved
authority, policy and risk consistency separately. Check configured commands are explicit and
non-publishing; do not run them without agreed permission. If permission is
given, execute only safe agreed baseline checks and report command, actual exit
code and evidence; distinguish pre-existing failures from introduced changes.
A failed, skipped or unavailable required baseline check or unresolved mandatory
decision prevents commissioned status. Do not classify restore or environment
failures as passes; document an approved alternative execution source if needed. Verify that optional omissions were approved and that
functional test selection is actionable. Commissioning must be approved and
committed on the intended delivery base before a separate factory-run begins. Structural validation alone does not establish readiness. Review the final diff; record AJA memory if available and
meaningful. No automatic commits, push, merge or deployment during setup.

## 6. Report

Report repository, profile, status (draft or commissioned), sources, approved
authority, included or deliberately omitted dimensions, generated/updated files,
checks executed and results, checks not run, blockers, AJA status and specialists
(or None). Use factory-run
separately for approved delivery in a commissioned repository. Existing
A*A tools remain independently usable.

## 7. Schema version 2 commissioning

New contracts use schema version 2 (configuration contract). Sections 1–6 still
apply. Approval of the proposal covers running proposed rule scripts read-only
(7.2) and nothing else.

### 7.1 Rounds (cover all, in order; skip questions discovery answers)

For each round: discover, summarise what was found with sources, ask only what
is unresolved, record the decision. Wording may vary; meaning must not.

**R1 Product and governance.** As sections 1 to 3: specification, architecture,
profile, policies, standards, processes and templates (use the discovery and
default proposal above), patterns, mandatory checks, authority, rework budget.

**R2 Intake.** Discover from `AGENTS.md`, README, `.github`, ticket-ID patterns in
`git log -50 --format=%s` and `git branch -r`, and which tracker MCP servers or
CLIs the host exposes. Ask: (1) which tracker holds the requirements: Linear,
Azure DevOps, GitHub Issues or none (a missing tool on this machine is not an
answer; the choice is the owner's); (2) the scope (Linear team key, ADO project,
GitHub `owner/repo`); (3) the ticket-ID format, then derive `id_template` and show
a worked example (`123` to `<result>`) for approval; (4) the exact risk-label text
for lightweight, standard and high-risk, or none; (5) whether, after a run, the
factory comments the PR link, comments the evidence summary, or moves ticket
status (ask exact in-progress and in-review names); (6) Slack channel or none;
(7) an extra definition-of-ready document or none. If the tracker is none, ask for
and record the reason.

**R3 Risk.** Discover sensitive paths from policy documents, `.github/workflows`,
signing, installer and security directories and dependency baselines. Ask the owner
to confirm or change the proposed path-to-class table, showing for each glob the
matching file count from `git ls-files -- ":(glob)<glob>"`; the class when no rule
matches (recommend `standard`); and who may lower a class (GitHub logins, or nobody).

**R4 Enforcement.** Procedure 7.2. Ask the owner to approve each proposed rule with
the policy statement text and ID, what the script detects, which files it reads,
`blocking` or `advisory`, and one passing and one failing example. Ask separately
whether CI should run the runner and under which check name.

**R5 Harnesses.** Read the [Factory Harness Reference](Factory%20Harness%20Reference.md)
through end-of-file and run its commissioning discovery on this machine. Show
observed compatibility and smoke status; a missing optional tool is not a
warning. Explain that this is a snapshot of the current host, not repository
policy. Offer the owner the detected compatible CLI choices in preference order;
allow an unavailable known CLI for another host only by explicit approval and
disclose the limitation. Ask the harness-level preference order (recommend
`[ci-job if registered, cloud-agent, cli-process, subagent]` filtered to what
the owner accepts); for `ci-job` the workflow, check name and lenses; and per
class the minimum independence (or none) and verifier count 0 to 3. Preserve
existing choices on recommissioning unless the owner approves a change.
Persist only approved ordered identifiers in `harnesses.cli`, not executable
paths, versions or probe results. State the consequence: a class that requires
review cannot have floor `none` or count 0. Recommended defaults, stated as
recommendations only: lightweight `none`/0, standard `subagent`/1, high-risk
`cli-process`/3.

**R6 Acceptance tests.** Ask whether changes should ship with tests written by
someone other than the implementer (`required`, `requested`, `not-applicable`) and
the globs where they live (discover test directories first); for not-applicable ask
for the reason.

**R7 CI checks and waiting.** Discover workflow files and the job names they produce.
Ask which check names must pass before READY, whether `skipped` is acceptable for
each (default no), and event or polling wait with interval seconds (60 to 3600) and
maximum seconds. Recommend `event`, 300, 5400, stated as recommendations. With no CI
checks record `ci_checks_reason`.

**R8 Proof.** Ask whether to run the smoke test now or later, after the contract is
committed on the delivery base (default later). Setup never runs it.

### 7.2 Generating enforcement rules

1. Inventory every statement in `policies`, `standards` and any document the owner
   names; keep the document's own ID, else `<file-stem>-<n>` in order of appearance.
2. Classify each statement `mechanical` (two engineers would always agree on
   pass/fail from the changed file contents alone) or `judgement`. A statement that
   is a repository setting (for example no commits to main) or needs a threshold the
   owner has not stated in writing is `unenforced` with its reason; never invent a
   threshold or a proxy.
2a. For each mechanical statement, before proposing a rule, count how many
   tracked files already violate it. If the count is zero, write a plain rule.
   If the count is greater than zero, do not write a plain rule. Show the owner
   the count and offer: (i) a rule with a grandfather list, which fails only
   when a changed file violates and the file is not listed; (ii) record the
   statement as `unenforced` with the count as the reason; (iii) first reduce
   the count to zero through an approved change outside setup. For (i): the
   grandfather list is a text file under `.factory/enforce/grandfather/`, one
   repository-relative path per line, `#` starts a comment; a missing list file
   MUST make the rule return status `error` (exit 2), never `pass`; the rule
   MUST ignore `.factory/enforce/fixtures/`; the list is created from the
   current violators at setup time and may only shrink afterwards; adding a
   path to it is a governance change. Record the count and list size in the
   setup report.
3. Propose one rule per mechanical statement, traceable to an approved document
   (`policy`, `policy_refs`); the owner approves each rule and its mode.
4. Generate each approved rule to the script contract in the templates reference,
   plus fixtures (at least one passing and one failing file) under
   `.factory/enforce/fixtures/<id>/`. Copy the runner asset
   `assets/Invoke-FactoryEnforcement.ps1` verbatim to `.factory/enforce/`; never edit it.
5. Read back every generated script completely before running anything.
6. Self-test with `Invoke-FactoryEnforcement.ps1 -Mode agent-preflight -SelfTest`; it
   MUST exit 0. A failing rule is fixed or removed with owner agreement, never ignored.
7. CI wiring only if the owner opted in at R4 and only for GitHub Actions: show the
   exact workflow content and obtain per-file approval; the job name equals
   `enforcement.ci_check_name`. For other CI providers ask the owner for the wiring
   and generate nothing. Marking the check required in repository settings is an owner
   action; never attempt it.
8. List every statement not turned into a rule under `enforcement.unenforced`.

### 7.3 Proposal, recommissioning and commissioning gate

The proposal contains the complete proposed v2 `factory.yaml`; full content of
every new file and a diff of every changed file; the rule table; the owner-action
list; every deviation from recommended defaults; and the dimensions left empty with
reasons. A general request to set up is not approval. For an existing factory show a
diff and preserve owner customisations; a v1 contract becomes v2 only through an
explicit approved proposal whose diff shows the new sections.

Set `status: commissioned` only if: the validator exits 0 (report warnings); the
runner self-test exits 0 (when rules exist); every `required: true` check was run
with owner permission and passed (or the documented v1 exception applies); owner
approval exists and is quoted in the report; and no mandatory decision is
unresolved. Otherwise stay `draft`. `proven.state` is `unproven` at this point.

### 7.4 Owner actions (list in the report; never perform)

Mark each CI check that should gate merges as a required status check; commit the
commissioned contract on the delivery base; ensure an approved validator meeting the required independence floor is usable
on each delivery host (install/authenticate an approved CLI if needed); give the
factory-run host tracker access.
