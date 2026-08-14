# AEDA Capability Manifest and Discovery Protocol

## Purpose

AEDA chooses tools and agents by the capability needed for the next action.
Participants should request expertise by need rather than hard-code a chain of
named peers.

Use `AEDA Initial Capability Registry.md` as the starting map of available A*A
tools and specialist families.

## Capability request

A capability request should state:

- objective
- question or intent
- expected output
- relevant evidence
- required independence
- authority needed
- constraints or deadline

Describe the outcome needed. Avoid vague requests such as “review this” when a
specific perspective can be named.

## Discovery modes

### Direct routing

Use when one tool or specialist is the obvious qualified owner.

### Brokered selection

Use when several providers could help. Prefer:

1. capability and intent fit
2. required independence
3. evidence and context fit
4. availability
5. cost and time

Record the selected route and a short reason.

### Bounded consultation

Use when the route or decision is uncertain. Select a small set of materially
different perspectives, give them the same question and evidence, then
consolidate their responses.

Do not invite every available agent.

## Specialist families

When a family contains several specialists, select the concrete member whose
description best matches the requested capability.

For independent verification:

- use a different effective agent instance from the author
- avoid known conflicts
- do not let the author select only agreeable reviewers

## Consultation behaviour

Councils may help with product scope, architecture, planning, implementation
approach, verification, security, performance, release, or operational
decisions.

Preserve:

- participant
- perspective
- evidence
- recommendation
- challenge or dissent

Stop adding participants or waves when no material new information appears.

## Discovery failure

If no suitable capability is available:

1. Relax only non-essential constraints.
2. Consider a bounded generalist consultation.
3. Record the missing capability and its impact.
4. Ask for human help only when no useful alternative remains.

Do not silently assign specialized authority to an unsuitable tool.

## Registry maintenance

The initial registry is a practical navigation aid, not an executable service.
Update it when tools or specialist families are added, removed, or renamed.

Tools remain usable outside AEDA and do not need AEDA-specific integration.
