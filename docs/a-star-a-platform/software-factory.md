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

## Run approved checks

Run the configured required commands and applicable tests directly through the
host, using its permissions and execution controls. Record the commands and
outcomes in the PR; rerun affected checks after changes. A failed, unavailable
or skipped mandatory check is not a pass. Git and the PR identify the base,
candidate and diff; use a worktree when useful to isolate unrelated work.

## Run one bounded requirement

Open a commissioned repository in Codex with the trusted A*A skills and
verification scripts available. Select [factory-run](../../.agents/skills/factory-run/SKILL.md)
explicitly, for example:

```text
Use $factory-run to fix the broken settings link on the help page.
```

If Codex lists the skill under the A*A namespace, select
`$a-star:factory-run` from the skills picker.

Supply enough context to identify the intended change and its outcome. The
skill uses the approved pinned contract, the host's existing A*A capabilities,
and the standalone configuration validator above. It reaches a PR for
human review or reports the unmet gate. Required independent review and
verification must cover the final change. When the candidate changes
how a required check works, readiness still depends on trusted evidence for
the original criteria. The contract and host govern delivery permissions.

This is an interactive skill. Persistent execution, resumability and wider
host distribution are later work.

## Delivery roadmap

1. Guided factory-setup and manual configuration contract (this slice).
2. Commission MyCursor itself using the stable setup skill, with owner approval.
3. Validate configuration deterministically and record proportionate checks.
4. Use factory-run as the explicit entry point over existing A*A capabilities.
5. Deliver a small MyCursor requirement as the first operational run.
6. Consider status/resume/audit only when a practical need emerges.
7. Verify Cursor, Claude Code and Codex packaging/installation; introduce
   thin host adapters without duplicating skills. Keep existing Cursor
   distribution intact. No marketplace publication or licence changes here.

Dogfood the factory, but pin the governing version for each run. Proposed
changes to factory policy, workflow or checks belong in a separately reviewed
change and may not retroactively satisfy the current run.
