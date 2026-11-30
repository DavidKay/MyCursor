# Software Factory

**Requirements in, PR out.**

Software Factory is the product-specific operating layer over A*A. The
shared A*A capabilities are the machinery; the commissioned repository
provides the domain, authority, policies, standards, processes, templates and
verification contract. AEDA is an existing coordination capability, not a
second factory engine.

Inspired by the [GOV.UK Service Manual](https://www.gov.uk/service-manual/technology),
with proportionate engineering rather than government compliance.

## Commissioning (first slice)

Open a target repository in an agent host that has access to the A*A skills.
Explicitly invoke factory-setup (Cursor command /factory-setup where commands
are exposed, or explicitly select the skill in the host). Discover first,
interview only for material decisions, propose configuration, get the owner's
approval, generate the minimum artefacts and validate. The skill is available
in the repository; installation and host execution have not yet been tested
for this workflow.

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

| Exit code | Meaning |
| --- | --- |
| `0` | The configuration is structurally valid. Review any warnings before use. |
| `1` | Invalid or inaccessible repository, configuration, or referenced path. |
| `2` | Invalid command-line usage or missing PyYAML. |

Drafts can pass the structural check. Owner approval, contract conflicts in
referenced documents, and run readiness require separate evidence. An empty
commissioned check list requires an owner-documented exception and mandatory
alternative evidence. The tool reports this as a warning because v1 carries
no machine-readable record of that exception. Production and high-risk
configurations without a required executable check surface a verification gap.
The validator reads the configuration and checks path metadata. Configured
commands remain unexecuted.

Run the validator's CLI tests with `python -B -m unittest discover -s tests`.

## Operation (planned, not implemented)

One explicit factory-run invocation should resolve the approved configuration,
scope a requirement, establish acceptance criteria, use APA/AEA if planning
or decomposition is required, AIA for implementation, AVA for independent
verification, AJA for durable memory, and AEDA for substantial multi-capability
orchestration. Use ARCA if diagnosis requires it and ATA when testing handoff
is appropriate. Reuse capability doctrine rather than duplicating it. Select
only relevant capabilities to minimise cost.

The intended loop is requirement -> readiness -> plan -> implement -> checks
-> independent review -> bounded rework or PR. Missing evidence, unavailable
permissions, exceeded budgets or failed mandatory gates block readiness.
No automatic merge or deployment. The host initially controls the workflow;
add deterministic validation, recorded results, state and CI gates based on
observed needs. A script or CLI may later enforce transitions, but a new
orchestration service is not required now.

## Delivery roadmap

1. Guided factory-setup and manual configuration contract (this slice).
2. Commission MyCursor itself using the stable setup skill, with owner approval.
3. Validate v1 configuration with the standalone command. Add deterministic
   verification execution and evidence in a subsequent slice.
4. Implement factory-run as a thin integration over existing A*A capabilities;
   demonstrate a bounded requirement-to-PR loop against MyCursor.
5. Add status/resume/audit and compare a different product domain.
6. Verify Cursor, Claude Code and Codex packaging/installation; introduce
   thin host adapters without duplicating skills. Keep existing Cursor
   distribution intact. No marketplace publication or licence changes here.

Dogfood the factory, but pin the governing version for each run. Proposed
changes to factory policy, workflow or checks belong in a separately reviewed
change and may not retroactively satisfy the current run.
