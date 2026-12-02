# Factory CI Checks

Only for mandatory CI checks or selected CI verifier. Resolve exact approved
check names and accepted conclusions (including conditional checks with
required:false that are applicable). Selected CI verifier requires success
even if its ordinary accepted-conclusion list is broader. Enforcement CI
check remains mandatory. Do not use check name alone to certify a changed
governing workflow; require original-baseline evidence.

After authorised non-force publication of the candidate/draft, verify PR
head SHA equals CANDIDATE. If cannot publish, BLOCKED(ci-cannot-run).
Use configured ci_wait: event subscription if supported; else poll, record
`ci_wait_mode_used: poll (event unavailable)`. At poll_interval_seconds:
`gh api repos/<owner>/<repo>/commits/<sha>/check-runs --paginate`.
Match exact names, candidate SHA and approved source; read name, status,
conclusion. PASSED = completed with accepted conclusion; FAILED = completed
otherwise; PENDING = absent or incomplete. Unreadable BLOCKED(ci-unreadable).
Wait only for mandatory checks needed at this phase; no optional polling.
Stop on mandatory failure or all mandatory passed; timeout at
max_wait_seconds with pending => BLOCKED(ci-timeout), or verifier-ci-missing
for pending selected verifier. Apply bounded rework only with actual failure
evidence. No future or other SHA results. Do not infer result from a successful
push. For repeated/superseded check runs use the current authoritative result;
if ambiguous, block rather than choosing a passing attempt.

Reuse matching terminal evidence from earlier phases on the same SHA; never
poll twice for the same observed terminal result unless superseded/changed.
Optional checks are recorded only from available results. At most one waiting
update and one result update; no continuous status narration. Waiting is
not human approval. If host cannot wait, report pending/BLOCKED honestly.
