# Factory Runtime Enforcement

Only for existing approved custom rules. No rule generation during delivery.
V1 and empty v2 rule lists do not run PowerShell; configured required CI
checks still apply. Use approved base rules, not candidate replacements.

In clean isolated candidate checkout verify HEAD equals CANDIDATE and
`git diff --quiet <BASE> <CANDIDATE> -- .factory/enforce` exit 0.
Reject untracked/ignored enforcement files. Preflight applies to older
copied runner versions too. If changed/missing governance artefacts, block
(enforcement-failed), allow only separately reviewed governance draft; never
execute replacements as original rules or relabel candidate as base.

Run approved command:
`pwsh .factory/enforce/Invoke-FactoryEnforcement.ps1 -Mode agent-preflight -BaseSha <BASE> -CandidateSha <CANDIDATE>`.
Require exit 0 and exact base/candidate JSON with one result per approved
rule ID/mode, no missing, duplicate or unexpected results. Blocking rules
must pass; advisory findings remain advisory. Recheck HEAD and cleanliness
after execution. A changed required CI workflow does not prove original
baseline by name alone. Any missing/invalid required evidence or runner
failure blocks readiness (enforcement-failed).

Strength: advisory; blocking with ci_ref null = local; blocking with ci_ref
set = ci. Only matching successful CI evidence warrants "enforced by CI";
never call local/advisory guaranteed. Record actual runner results, strength
and applicable CI outcome per Evidence Record.
