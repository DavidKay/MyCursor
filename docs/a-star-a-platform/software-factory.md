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
base before invoking factory-run. MyCursor is the shared platform and is no
longer a commissioned product. Real product commissioning and full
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

Run the standalone check from your A*A checkout with Python 3.10 or later
and PyYAML available in that environment. Pass the target repository root as
a relative or absolute path to read its `.factory/factory.yaml`.

```text
python scripts/validate_factory.py "C:/path to/another-product"
```

The validator checks required fields, YAML types and unique keys, check IDs,
argument arrays, paths and delivery authority rules. Paths inside the configuration
must be repository-relative. Both slash styles are accepted as separators.
The validator resolves symlinks and junctions before checking containment.
The parser rejects YAML merge keys and unknown fields. All contract sections
are explicit; no schema version field or compatibility modes.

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

### Canonical contract

The [configuration contract](../../.agents/skills/factory-setup/references/Factory%20Configuration%20Contract.md#canonical-fields)
defines the only supported schema. The validator checks structure and
referenced files, never runs a contract command, and warns about unproven or
stale proof, missing executable verification, empty CI, missing tracker and
lower independence. Warnings are not proof of approval or operational readiness.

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
force. No separate enforcement configuration or compatibility runner.

### Running a requirement

`factory-run` resolves the ticket from the contract's tracker, checks it is ready,
uses six phases (Prepare, Implement, Verify, Review, Deliver, Conclude).
Run approved checks, classify risk and review at the approved floor. Publish one draft, wait only for mandatory CI
and record evidence for its exact candidate SHA. Keep the eight READY conditions.
Load specialised references only on their triggers; no extra skills or
orchestration layer. READY never authorises a merge. A smoke test (a throwaway
`factory-run`, owner-approved) proves only its exercised route, not functional
coverage or all risk classes, and is recorded in the `proven` section by a separate reviewed change. Harness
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
or, where authorised, create a draft labelled [BLOCKED]. High-risk changes always require independent review; risk-based review also
requires it for standard changes. The high-risk profile requires all classes;
required review and checks must cover the final change. When the candidate changes
how a required check works, readiness still depends on trusted evidence for
the original criteria. The contract and host govern delivery permissions.

This is an interactive skill. Persistent execution, resumability and wider
host distribution are later work.

## Operational proof

MyCursor's earlier experiment is historical. The platform no longer carries
a product contract, and platform development does not use factory-run on itself.
The current Factory requires a separately approved real product pilot before
claiming reliability, portability or credit savings. See the
[single-contract review and proof plan](../memory/changes/2026-12/2026-12-02-factory-single-contract-review.md)
for concrete scenarios and comparative measurements. Do not add further
orchestration, runners or CI providers until observed evidence justifies them.

Pin the governing platform revision for each product run. Proposed
changes to factory policy, workflow or checks belong in a separately reviewed
change and may not retroactively satisfy the current run.
