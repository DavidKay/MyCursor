# Factory Smoke Test

Load only on explicit request. Apply all ordinary factory-run gates; this is not a shortcut.

Only on explicit owner request "run the smoke test" plus approval of one ticket,
one branch and one draft PR, after the commissioned contract is on base.
Title `Factory smoke test <run-id>`; label `factory-smoke-test` if the tracker
supports it and the owner approved, else `[factory-smoke-test]` in the title.
Description: `Throwaway ticket to prove the Software Factory. Safe to close.
Acceptance criteria:` then `- [ ] File .factory/smoke/SMOKE.md contains one new
line starting with "Smoke run <run-id>".` Change: append exactly
`Smoke run <run-id> <UTC timestamp>` to `.factory/smoke/SMOKE.md` (create with
header `# Factory smoke runs` if needed). Tracker `none`: supply inline;
`proven.run_ref` must say `partial: no tracker`. Pass = READY including CI wait; this proves only the exercised marker route,
not functional coverage or all risk classes. If strict intake or required
separate-author tests cannot be satisfied, block and use a real approved
functional requirement instead; do not waive the gates.
Otherwise FAILED and `proven` unchanged. Cleanup deletes nothing: close the draft PR
without merge (`Smoke test complete. Closing without merge.`), leave the ticket
in `in_review` or open (`Smoke test run <run-id>: <READY|BLOCKED>`), leave the
branch, list close/delete as owner actions. After READY, a separate draft PR
updates only `proven` (`state: proven`, `last_run_date` UTC date, `run_ref` PR
URL, `base_sha` of the smoke base); it applies after merge.
