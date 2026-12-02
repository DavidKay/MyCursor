# Factory Harness Reference

Shared by factory-setup and factory-run (Review phase). This is a registry of
supported CLI identifiers and candidate invocation recipes, not an inventory
of any machine. Never mark a harness globally unavailable because a particular
host lacks it. Do not copy this reference into a product's .factory/ directory.

## CLI registry

All commands below are argument vectors, not shell strings. Resolve the
executable on the current host PATH (for example Get-Command on PowerShell or
command -v on POSIX); reject ambiguous aliases, functions or unrelated tools.
Use the resolved executable in the same environment for probes and invocation.
Check --version and the relevant --help output with a bounded timeout. A recipe
is eligible only when the installed version's help confirms the required
non-interactive and permission-restricting options; never guess flags.

| Contract identifier | Executable / help probes | Candidate verifier argv (prompt supplied as one argument unless noted) |
|---|---|---|
| `codex` | `codex --version`, `codex --help`, `codex exec --help` | `codex --ask-for-approval never exec --sandbox read-only -` (packet on stdin; close stdin after writing) |
| `claude` | `claude --version`, `claude --help` | `claude --print --permission-mode plan --tools Read,Glob,Grep` (packet on stdin; close stdin after writing) |
| `cursor-agent` | `cursor-agent --version`, `cursor-agent --help` | `cursor-agent -p --mode ask <packet>` |

Vendor documentation: [Codex CLI](https://developers.openai.com/codex/cli/reference),
[Claude Code CLI](https://code.claude.com/docs/en/cli-reference),
[Cursor CLI](https://cursor.com/docs/cli/overview). These are candidate recipes,
not proof of authentication, isolation or successful end-to-end execution.
Use only locally confirmed flags; if the recipe is incompatible, report that
harness unavailable rather than improvising a less restrictive command.
Do not enable bypass permissions, unrestricted execution, auto-approval of
writes, or session resume. Read-only/plan/ask modes are not security sandboxes.

## Commissioning discovery

1. Scan every registry identifier once in the current host; resolve PATH, probe
   version and help and record exit codes or a concise reason for failure.
   Also inspect whether native subagents, separate cloud agents and a configured
   CI job are accessible (per factory-run Review phase). Do not install software,
   sign in, read secret values, or send repository content during discovery.
2. Distinguish not detected, probe failed, invocation compatible (authentication
   and execution unproven), and smoke verified. Show observed results for this
   host in the setup report only. Missing optional tools are informational.
3. Offer an optional bounded smoke probe for compatible CLIs: with explicit
   owner permission (may consume credits and contact the provider), run the
   exact recipe in an empty disposable directory or clean disposable Git repo
   with a harmless packet asking for the literal token FACTORY_HARNESS_OK.
   Supply no product data or secrets; require exit 0, the expected token,
   no interaction and no checkout modification. Report failure/timeout without
   exposing credentials. If not authorised or not run, say unproven.
4. Ask the owner for the ordered CLI choices from detected compatible harnesses
   and the ordered harness-level preferences. A known but unavailable or unproven
   CLI may be approved explicitly for another execution environment; disclose
   that limitation. Persist only the approved ordered identifiers in
   harnesses.cli; do not persist paths, versions, probe status or credentials.
   If review is mandatory and the owner has not approved a viable strategy
   meeting the floor, do not commission on assumptions.

## Runtime resolution and invocation

Only when CLI verification is required and reached in the approved
harnesses.verifier_preference order, read this reference through end-of-file.
Walk harnesses.cli in order; resolve and probe only those identifiers, stopping
at the first compatible executable. Probe at most once per CLI per run unless
the execution environment changes. Cache observations in run context only.
Never scan or warn about unconfigured CLIs. Recheck availability on every new
run because the product can be cloned to another host.

Run each council member as a fresh, non-interactive process in a clean temporary
checkout of the candidate, using the exact filled verifier packet and separate
sessions. Pass the packet as data (argv or stdin as above); never interpolate
it into shell code. Use a bounded timeout, capture actual exit status and
output, and check the checkout remains unchanged (tracked and untracked).
Restrict tool and network permissions to the approved review context; do not
grant external write, publish or deployment access. If the host cannot provide
the required restrictions, consider that CLI unavailable. Do not pass credentials
in argv or record them in evidence.

Version/help compatibility is not proof of usability: the actual review must
complete with valid output. A launch, authentication, timeout, permission or
checkout-integrity failure means that CLI is unavailable for the run; discard
incomplete council as a readiness result, retain its evidence and record the
reason. If any completed member produced a valid FAIL, apply the existing
rework rules before considering a replacement; never discard a valid finding.
Otherwise try the next approved CLI, then the next approved harness level
meeting the floor. If switching CLI, restart the entire council with the new
harness. Never treat a valid FAIL or invalid verdict as an availability failure
to shop for a passing review; apply the existing verdict/retry/rework rules. A mandatory review with no eligible
working harness is BLOCKED(verifier-unavailable).
