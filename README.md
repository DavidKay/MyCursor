Copy this snippet into your AGENTS.md file:

# A*A Platform

IMPORTANT: This repository now contains the A*A platform.

**YOU MUST READ THE FILES BELOW AND ACKNOWLEDGE TO THE USER YOU HAVE LOADED THE A*A PLATFORM**

- [docs/a-star-a-platform/index.md](docs/a-star-a-platform/index.md) for the entry point
- [docs/a-star-a-platform/overview.md](docs/a-star-a-platform/overview.md) for the deeper reference

## Department orchestration

Use **AEDA (Autonomous Engineering Department Army)** for end-to-end,
multi-capability engineering orchestration. AEDA loads its complete doctrine at
activation, coordinates planning, implementation, independent verification,
testing, platform reporting, and pull-request preparation, then stops for human
review.

A*A artifacts intentionally live under `.agents/` for portability across AI
agent hosts rather than being tied to `.cursor/`.

## Software Factory — requirements in, PR out

Software Factory is an opt-in operating layer over the existing A*A capabilities.
Use the [factory-setup skill](.agents/skills/factory-setup/SKILL.md) to commission
a repository-specific .factory/ contract after owner approval. See the
[Software Factory design and roadmap](docs/a-star-a-platform/software-factory.md).
Use [factory-run](.agents/skills/factory-run/SKILL.md) for one bounded
requirement in a commissioned repository. Existing A*A workflows remain
available independently.
