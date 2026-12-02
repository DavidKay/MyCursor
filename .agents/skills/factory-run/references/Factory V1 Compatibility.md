# Factory V1 Compatibility

A v1 contract stays valid and the validator treats it exactly as before.
`factory-run` applies these defaults and lists them in the evidence record as
`v1_defaults_applied`: `ci_checks` `[]` (CI not evaluated); `risk` default class
`standard`, no path rules, no overrides; no enforcement; `intake.tracker` `none`
(requirement text supplied inline); `harnesses` preference `[subagent]`, floor
`subagent` for standard and high-risk and `none` for lightweight, counts 0, 1, 1;
acceptance tests `not-applicable`; no CI wait; `proven` `unproven`.

Use explicit approved repository risk criteria where objectively applicable;
otherwise standard. Never infer lightweight from diff size. Governance
changes are high-risk. No runner invocation. Approved policies can require
stricter review; if mandatory review has no viable floor/count, block rather
than pass an empty council. Do not migrate the contract during delivery.
