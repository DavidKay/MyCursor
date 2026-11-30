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

## Run approved checks and verify evidence

Run the trusted `scripts/run_factory_checks.py` from a reviewed A*A revision
with Git, Python 3.10 or later, and PyYAML. Pass the absolute path to trusted
Git with `--git`. Use a clean Git checkout at the candidate commit. Supply the full owner-approved baseline and candidate
commit IDs. The runner reads the contract from the pinned baseline and
materialises exact committed files in a fresh temporary snapshot for each
check. Checkout filters, untracked files, and Git archive export attributes
do not enter the snapshot. Checkout checks compare the index and file bytes,
allowing CRLF conversion only for text paths where Git's attributes or
configuration permit it. Snapshots support portable regular-file trees.
They exclude Git metadata, symlinks, and submodules.

Use `--check` for each check explicitly approved and applicable to this
exact candidate. Before selecting a check, review the configured command,
its candidate code and dependencies for non-publishing behaviour. Bind each
executable by absolute path outside the candidate using `--tool NAME=PATH`.
On Windows, bind a native `.exe`. Use a trusted runtime with the dependencies
already available outside the user-site package directory. The child gets a
limited environment and a temporary home. Save the evidence outside the
candidate checkout.

```sh
python scripts/run_factory_checks.py run /path/to/candidate --git /path/to/trusted/git --baseline "$baseline" --candidate "$candidate" --check platform-validation --tool python=/path/to/trusted/python --timeout 60 > /path/to/evidence.json
python scripts/run_factory_checks.py verify /path/to/candidate /path/to/evidence.json --git /path/to/trusted/git --baseline "$baseline" --candidate "$candidate"
```

Windows PowerShell 5.1 writes UTF-16LE with `>`. On the `run` command, use
`| Out-File -FilePath 'C:/path/to/evidence.json' -Encoding utf8` in place of
the redirect, then pass the same path to `verify`. The verifier accepts
UTF-8 with or without a byte-order mark.

The JSON records the exact revisions, baseline configuration digest, UTC
timestamps, outcomes, exit codes, and the executable name and digest of the
approved argv, plus the bound executable's filename and SHA-256. The raw
argv stays in the pinned baseline. Output is streamed
and fully redacted. The evidence retains just its byte count and collection
status. Results distinguish `pass`, `fail`, `unavailable`, `timeout` and
`not-run`. A required check must pass for either command to return 0. Exit 1
blocks the mandatory-check gate. Exit 2 reports invalid CLI usage or missing
runner PyYAML.

Evidence applies to the specified candidate and baseline only. Re-run checks
after either changes. The `verify` command checks trusted local evidence
against current pins and the governing check list. It cannot authenticate
who ran the checks or establish review, approval, or overall PR readiness.

Checks run without a command shell. Timeouts use a Windows Job Object or a
POSIX process group. These mechanisms bound ordinary process trees. Run
approved checks in a separately isolated, credential-free environment if
they require access controls for the network or host filesystem. The runner
does not sandbox code, enforce a network policy, or replace CI and branch
protection. Use trusted local Git metadata and a trusted runner.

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
and the standalone validator and evidence runner above. It reaches a PR for
human review or reports the unmet gate. Required independent review and
verification must match the exact final commit. When the candidate changes
how a required check works, readiness still depends on trusted evidence for
the original criteria. The contract and host govern delivery permissions.

This is an interactive skill. Persistent execution, resumability and wider
host distribution are later work.

## Delivery roadmap

1. Guided factory-setup and manual configuration contract (this slice).
2. Commission MyCursor itself using the stable setup skill, with owner approval.
3. Validate v1 configuration and record revision-bound evidence with the
   standalone commands.
4. Use factory-run as the explicit entry point over existing A*A capabilities.
5. Deliver a small MyCursor requirement as the first operational run.
6. Add status/resume/audit and compare a different product domain.
7. Verify Cursor, Claude Code and Codex packaging/installation; introduce
   thin host adapters without duplicating skills. Keep existing Cursor
   distribution intact. No marketplace publication or licence changes here.

Dogfood the factory, but pin the governing version for each run. Proposed
changes to factory policy, workflow or checks belong in a separately reviewed
change and may not retroactively satisfy the current run.
