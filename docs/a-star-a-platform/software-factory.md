# Software Factory

**Requirements in, PR out.**

Software Factory is the product-specific operating layer over A*A. The
shared A*A capabilities are the machinery; the commissioned repository
provides the domain, authority, policies, standards, processes, templates, patterns and
verification contract. AEDA is an existing coordination capability, not a
second factory engine.

Inspired by the [GOV.UK Service Manual](https://www.gov.uk/service-manual/technology),
with proportionate engineering rather than government compliance.

## Commissioning

Open a target repository in an agent host that has access to the A*A skills.
Explicitly invoke factory-setup (Cursor command /factory-setup where commands
are exposed, or explicitly select the skill in the host). Discover, present
one evidence-led proposal with recommended defaults and only material
questions, then obtain approval and commission. No mandatory interview rounds.
Generate the minimum artefacts and validate. Assess processes,
templates and patterns explicitly; empty optional sections require a deliberate
owner-approved decision. On new commissioning, recommend the four default
processes (feature development, defect resolution, refactoring and dependency
management) and four templates (PR, feature requirement, defect report and ADR).
Reuse suitable existing repository documents or native templates; copy only
approved missing defaults to `.factory/processes/` and `.factory/templates/`.
The [starter catalogue](../../.agents/skills/factory-setup/references/Factory%20Setup%20Templates.md)
describes their purpose and source. Teams own and may refine the resulting
files without extra skills. Factory-run loads relevant guidance, not extra
deliverables or gates. Existing commissioned configurations do not change
automatically. Establish affected-component functional checks, not
just repository convention checks. Commit the approved contract on the delivery
base before invoking factory-run. MyCursor has been commissioned; second-product commissioning and full
cross-harness installation remain unverified.

See the [skill](../../.agents/skills/factory-setup/SKILL.md) and
[configuration contract](../../.agents/skills/factory-setup/references/Factory%20Configuration%20Contract.md).
The factory references existing domain and engineering documentation wherever
possible. It never copies the whole platform into the target product.

Example structure (only create what is needed):

```text
TargetRepository/
  AGENTS.md                 # existing entry point; preserve instructions
  .factory/
    factory.yaml           # approved product configuration
    domain/                # only if existing docs are insufficient
    policies/
    standards/
    processes/
    templates/
    patterns/
    verification/
```

## Validate a factory configuration

Run the standalone check (schema version 1 or 2) from your A*A checkout with Python 3.10 or later
and PyYAML available in that environment. Pass the target repository root as
a relative or absolute path to read its `.factory/factory.yaml`.

```text
python scripts/validate_factory.py .
python scripts/validate_factory.py "C:/path to/another-product"
```

The validator checks required fields, YAML types and unique keys, check IDs,
argument arrays, paths and v1 authority rules. Paths inside the configuration
must be repository-relative. Both slash styles are accepted as separators.
The validator resolves symlinks and junctions before checking containment.
The v1 parser reports YAML merge keys and unknown fields as unsupported.
The optional patterns list defaults to empty for existing v1 contracts; update
the validator before using this field.

| Exit code | Meaning |
| --- | --- |
| `0` | The configuration is structurally valid. Review any warnings before use. |
| `1` | Invalid or inaccessible repository, configuration, or referenced path. |
| `2` | Invalid command-line usage or missing PyYAML. |

Drafts can pass the structural check but factory-run requires an approved
commissioned baseline. Owner approval, contract conflicts in
referenced documents, and run readiness require separate evidence. An empty
commissioned check list requires an owner-documented exception and mandatory
alternative evidence. The tool reports this as a warning because v1 carries
no machine-readable record of that exception. Production and high-risk
configurations without a required executable check surface a verification gap.
The validator reads the configuration and checks path metadata. Configured
commands remain unexecuted.

### Schema version 2

New contracts use `schema_version: 2`; version 1 contracts stay valid and are
validated exactly as before (migration is never automatic). Version 2 adds
required sections for CI checks, risk classes, enforcement, intake, verifier
harnesses, acceptance tests, CI waiting and proof of operation; the field list
is in the [configuration contract](../../.agents/skills/factory-setup/references/Factory%20Configuration%20Contract.md#schema-version-2).
The validator checks the contract and referenced files only. It never runs a
contract command or a rule script. It also warns, without changing the exit
code, about blocking rules with no CI wiring (strength `local`), an unproven
commissioned factory, a stale proof, empty CI checks, tracker `none` and a
subagent-only verifier preference.

### Enforcement rules

Prefer existing tests, linters and CI. New custom mechanical rules are
opt-in for material gaps, not an exhaustive commissioning exercise. Existing
approved rules remain in force. When opted in, mechanically decidable policy
statements become PowerShell 7 rule scripts under
`.factory/enforce/rules/blocking/` or `.../advisory/`, each with pass and fail
fixtures. One fixed runner, `.agents/skills/factory-setup/assets/Invoke-FactoryEnforcement.ps1`,
is copied verbatim into the target repository. It runs every rule over the files
changed between a base and candidate SHA and prints one JSON object (exit 0 no
blocking failure, 1 a blocking rule failed, 2 error; an error is never a pass).
`-SelfTest` runs the fixtures to catch a rule that always passes. Strength is
reported, not claimed: `advisory`, `local` (blocking, not wired to CI) or `ci`
(blocking and wired to a required CI check). Statements that need judgement are
listed as `unenforced`, as are documents not covered by custom rules when
generation is declined. This does not waive policies or checks. The v2
schema still requires the verbatim runner file with an empty rule set, but
setup and delivery need not execute it in that case. See the
[conditional rule-generation reference](../../.agents/skills/factory-setup/references/Factory%20Enforcement%20Rules.md).
Git hooks are not used.

### Running a v2 requirement

`factory-run` resolves the ticket from the contract's tracker, checks it is ready,
uses six phases (Prepare, Implement, Verify, Review, Deliver, Conclude).
Run approved checks, invoke the runner only for configured rules, classify risk
and review at the approved floor. Publish one draft, wait only for mandatory CI
and record evidence for its exact candidate SHA. Keep the nine READY conditions.
Load specialised references only on their triggers; no extra skills or
orchestration layer. READY never authorises a merge. A smoke test (a throwaway
`factory-run`, owner-approved) proves a commissioned factory works end to end and
is recorded in the `proven` section by a separate reviewed change. Harness
availability is machine specific: setup discovers known CLIs using the shared
[Factory Harness Reference](../../.agents/skills/factory-setup/references/Factory%20Harness%20Reference.md)
and records the owner's ordered choices in `harnesses.cli`. Run resolves only
approved choices on the current host and falls back only within the approved
preferences and independence floor. Missing unconfigured tools are irrelevant.
Probe compatibility is not end-to-end proof; the actual verifier must succeed.

The independent verifier response validator checks the complete frozen
acceptance-criterion list and recomputes verdicts; malformed or incomplete
responses cannot pass. A CI-based verifier requires authorised publication
before waiting and evidence for the exact candidate and required lenses.
Conditional mandatory checks apply even when their YAML flag is false.
The enforcement runner requires the candidate checkout to match its SHA and
rejects changes to the approved enforcement tree. Existing copied runners
receive the same preflight guard from factory-run; no automatic replacement.
A governance change to enforcement may produce a blocked draft for separate
human review rather than a false READY claim.

Run the validator's CLI and runner tests with `python -B -m unittest discover -s tests`
(the runner tests need `pwsh` 7+ and `git`; they are skipped without them).

## Run approved checks

Run every configured required command and applicable policy-mandated test
through the host. Record actual command exit codes and PASS, FAIL, BLOCKED or
NOT APPLICABLE outcomes as defined by the factory-run skill. Only optional
out-of-scope checks can be NOT APPLICABLE. A restore failure or absent result
blocks readiness; future CI and passing narrower tests are not substitutes.
Identify functional checks before implementation and rerun affected checks
for the final candidate. Git and the PR identify the base,
candidate and diff; use a worktree when useful to isolate unrelated work.

## Run one bounded requirement

Open a commissioned repository in Codex with the trusted A*A skills and
verification scripts available. Select [factory-run](../../.agents/skills/factory-run/SKILL.md)
explicitly (Cursor: /factory-run where exposed), for example:

```text
Use $factory-run to fix the broken settings link on the help page.
```

If Codex lists the skill under the A*A namespace, select
`$a-star:factory-run` from the skills picker.

Supply enough context to identify the intended change and its outcome. The
skill validates the approved commissioned base, reads the domain specification
and applicable architecture, policies and standards, and uses the host's
existing capabilities. Its lifecycle and gates are in one skill; conditional references carry specialised procedures.
Only passing mandatory gates permit a READY claim; otherwise report BLOCKED
or, where authorised, create a draft labelled [BLOCKED]. Risk-based independent review is mandatory for standard and high-risk changes;
required review and checks must cover the final change. When the candidate changes
how a required check works, readiness still depends on trusted evidence for
the original criteria. The contract and host govern delivery permissions.

This is an interactive skill. Persistent execution, resumability and wider
host distribution are later work.

## Delivery roadmap

1. Implemented: commissioning, MyCursor configuration, deterministic validation,
   host-led factory-run and the first operational run (SF-005, before SF-006 simplification).
2. Implemented (unproven in a real repository): Software Factory v2 - schema 2,
   enforcement rules and runner, intake, risk classes, verifier harnesses,
   acceptance-test request, CI waiting, evidence record and smoke test. Next:
   recommission with v2 in a real repository and run the smoke test.
3. Next: commission a second product and demonstrate delivery and practical cost
   improvements with the simplified workflow. Use native usage reporting when available.
4. Before wider distribution: verify Cursor, Claude Code and Codex installation
   and execution. Keep existing distribution intact.
5. Defer status, resume, audit and further reusable definitions until justified.

Dogfood the factory, but pin the governing version for each run. Proposed
changes to factory policy, workflow or checks belong in a separately reviewed
change and may not retroactively satisfy the current run.
