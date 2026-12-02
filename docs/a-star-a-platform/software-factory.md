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
argument arrays, paths and delivery authority rules. Paths inside the configuration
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
referenced documents, and run readiness require separate evidence. An empty local check list is structurally valid when approved mandatory CI
checks supply the required evidence. Without mandatory executable checks,
commissioning requires an owner-documented exception and mandatory
alternative evidence. The validator warns about absent required checks;
it cannot establish functional coverage or verify owner approval.
The validator reads the configuration and checks path metadata. Configured
commands remain unexecuted.

### Schema version 2

New contracts use `schema_version: 2`; version 1 contracts stay valid and are
validated exactly as before (migration is never automatic). Version 2 adds
required sections for CI checks, risk classes, intake, verifier
harnesses, acceptance tests, CI waiting and proof of operation; the field list
is in the [configuration contract](../../.agents/skills/factory-setup/references/Factory%20Configuration%20Contract.md#schema-version-2).
The validator checks the contract and referenced files only. It never runs a
contract command. It also warns, without changing the exit code, about an
unproven commissioned factory, a stale proof, missing executable verification,
empty CI checks, tracker `none` and a subagent-only verifier preference.

### Validation tools

The Factory coordinates validation; the product owns its implementation.
Prefer existing build/test/lint/static analysis, dependency and security checks
and CI. Register approved executable argument vectors and working directories
under `verification.checks` and approved CI check names under
`verification.ci_checks`; document success and applicability rules in the
verification standard. Custom repository checks can use any suitable language.
No prescribed PowerShell runner, special rule directories or fixture format.
Record material policy coverage, judgement-only requirements and gaps during
commissioning. Existing mandatory checks and independent review remain in
force. The experimental enforcement section has been removed in-place from v2;
it is rejected rather than ignored. No v3 or compatibility runner.

### Running a v2 requirement

`factory-run` resolves the ticket from the contract's tracker, checks it is ready,
uses six phases (Prepare, Implement, Verify, Review, Deliver, Conclude).
Run approved checks, classify risk and review at the approved floor. Publish one draft, wait only for mandatory CI
and record evidence for its exact candidate SHA. Keep the eight READY conditions.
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
Checks must run against the committed candidate. If check definitions,
configuration or test selection change, retain original approved criteria and
evidence; block if equivalence cannot be established. A candidate cannot
certify itself with weakened checks.

Run the validators' tests with `python -B -m unittest discover -s tests`.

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
   tool-agnostic validation, intake, risk classes, verifier harnesses,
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
