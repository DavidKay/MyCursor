# Factory Setup Templates

Prefer existing product documentation. Only generate the subset approved
during commissioning. Use the example YAML in the configuration contract as
a starting point, with discovered and approved values.

## Domain specification (if absent)

- Purpose and intended users
- Domain terms, boundaries and invariants
- Core behaviours and observable acceptance expectations
- Non-goals and constraints
- Sources and unresolved questions

## Engineering policy (if absent)

- Owner-approved risk profile and sensitive boundaries
- Permitted and prohibited changes
- Security/dependency constraints
- Human approval and authority boundaries
- Required verification and treatment of missing evidence

## Verification standard (if absent)

- Check ID, purpose, command, working directory, environment and success criteria
- Approved execution source (local or CI), actual exit code and required evidence
- Required functional acceptance evidence and affected-component test selection
- Independent review conditions
- Failure/rework and escalation limits
- Evidence location and known gaps

## Engineering process (if needed)

- Trigger and scope (e.g. bug resolution or dependency change)
- Requirement readiness and commissioned base prerequisite
- Relevant steps (e.g. reproduce, establish cause, fix, regress)
- Applicable checks, review and completion criteria

## Output template (if needed)

- Trigger and existing tool/work-platform conventions
- Required fields (e.g. PR requirement, change, checks/results, review, gaps)
- Reuse existing templates instead of introducing another reporting format

## Reusable pattern (if needed)

- Problem, applicability and constraints
- Existing implementation reference or recommended solution
- Alternatives, trade-offs and relevant verification

## Setup report

Repository / revision; discovery sources; profile and reasons; approved
contract and authority; included/omitted dimensions and reasons; changed paths; checks actually executed and results;
unverified checks; unresolved decisions; status; AJA memory; specialists or None.
