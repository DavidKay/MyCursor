# Factory CI Checks

Use only for mandatory CI checks or selected CI verifier. Resolve approved
name, source, app_id and workflow identity. Mandatory success only: skipped,
neutral, cancelled or other completed non-success are FAILED, never passes.
A policy-conditional CI check becomes mandatory when applicable. Do not use
check name alone to certify changed governing workflows.

## Candidate and producer evidence

After authorised publication, confirm PR head equals CANDIDATE; otherwise
BLOCKED(ci-cannot-run). Query
`gh api repos/<owner>/<repo>/commits/<sha>/check-runs --paginate`.
Match exact name, candidate head_sha and approved app.id. An absent check is
PENDING; wrong producer is not evidence. Require the approved producer's
current authoritative attempt; ambiguous matching runs block.

For GitHub Actions, require the approved workflow path. Resolve the actual
workflow run and its attempt via authenticated Actions run/jobs metadata,
not display names or a guessed URL. Correlate the job's check_run_url/ID with
the selected check run, workflow path and source repository. Verify the
workflow really executes required checks against the committed candidate,
including checkout ref and execution/coverage evidence where necessary.
A synthetic merge SHA is not the candidate; a run with a matching head_sha
does not by itself prove its job checked out that SHA. The commissioning
evidence must establish draft trigger and exact checkout semantics. If any
identity or execution evidence is unreadable, ambiguous or missing, BLOCKED
(ci-unreadable); do not silently accept another workflow or external result.
External producers use approved app ID, null workflow and observed
candidate/validation evidence; do not treat GitHub Actions as external.
A changed governing workflow requires original-baseline coverage.

Record name, app ID, workflow, check ID/URL, actual candidate and conclusion.
PASSED only for completed success with approved success criteria; FAILED
for completed non-success; PENDING for absent/incomplete. Missing evidence
cannot become PASSED. No optional polling.

## Wait and rework

Use approved ci_wait mode; event if supported, else poll and record fallback.
Poll at configured interval, stop on failure or all mandatory passed; pending
at timeout is BLOCKED(ci-timeout), or verifier-ci-missing for selected
verifier. Unreadable evidence is BLOCKED(ci-unreadable). Rework only actual
failures within approved budget. Reuse matching terminal evidence on the
same SHA unless superseded; never reuse another SHA or choose a passing old
attempt. Report pending honestly if host cannot wait. At most one waiting
update and one result update.
