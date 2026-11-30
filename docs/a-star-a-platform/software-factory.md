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
are exposed, or explicitly select the skill in the host). Discover first,
interview only for material decisions, propose configuration, get the owner's
approval, generate the minimum artefacts and validate. Assess processes,
templates and patterns explicitly; empty optional sections require a deliberate
owner-approved decision. Establish affected-component functional checks, not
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

Run the standalone v1 check from your A*A checkout with Python 3.10 or later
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

Run the validator's CLI tests with `python -B -m unittest discover -s tests`.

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
existing capabilities. Its complete execution doctrine is in the single skill.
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
2. Next: commission a second product and demonstrate delivery and practical cost
   improvements with the simplified workflow. Use native usage reporting when available.
3. Before wider distribution: verify Cursor, Claude Code and Codex installation
   and execution. Keep existing distribution intact.
4. Defer status, resume, audit and further reusable definitions until justified.

Dogfood the factory, but pin the governing version for each run. Proposed
changes to factory policy, workflow or checks belong in a separately reviewed
change and may not retroactively satisfy the current run.
