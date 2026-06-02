# ATA Human Reader Guide

Version: 1.1  
Status: Canonical for ATA v1  
Purpose: Ensure Test Assurance Packs onboard human engineers smoothly before exposing risk matrices, jargon, and agent metadata.

---

## 1. Core Problem ATA Must Avoid

TAPs that jump straight to identifiers, type names, P0/P1 labels, and coverage matrices feel like a **cliff** for engineers who were not on the delivery thread.

ATA must produce packs that answer, in order:

1. **Why** does this exist? (problem, intent, who cares)
2. **How** does it work at a human level? (mental model, happy path, what it is *not*)
3. **What do I do today?** (numbered steps, definition of done)
4. **What else should I know?** (edge cases, risks, deep reference)

Risk maps and coverage matrices are **reference layer**, not the front door.

---

## 2. Two Audiences, Two Paths

Every TAP `index.md` must serve both paths explicitly.

### Path A — Testing today (~15 minutes)

For engineers who need to validate the delivery now.

Recommended flow:

1. [Why and intent](00-why-and-intent.md)
2. [How it works](00-how-it-works.md)
3. [P0 test charter](05-test-charters/p0-critical.md) (or equivalent)
4. Stop when **definition of done** in `00-why-and-intent.md` is met

Do **not** send Path A readers to the coverage matrix first.

### Path B — Full context (~30–60 minutes)

For engineers planning broader coverage, automation, or release signoff.

Recommended flow:

1. Why and intent → How it works
2. Delivery context → Expected behaviour / capabilities
3. Test charters (P0 → P1 → exploratory)
4. Technical observability
5. Residual risk → Coverage matrix (as index of work, not entry point)

---

## 3. Required Front Matter Files

These two files are **mandatory** for every TAP unless the user explicitly requests a minimal pack for a trivial one-line change.

### `00-why-and-intent.md`

Write for a smart engineer with **no prior context**. Use plain English. Avoid type names and file paths in the opening paragraphs.

Must include:

| Section | Content |
|---------|---------|
| **Problem** | What pain or gap existed before this delivery |
| **Intent** | What we are trying to achieve and for whom |
| **Success for this release** | Concrete definition of done for testing (not implementation) |
| **What this is not** | Explicit exclusions (legacy paths, deferred scope, common confusions) |
| **Who consumes this** | Support, QA, automation, stakeholders, module authors, etc. |

Optional: link to ADO/PR after the narrative, not before it.

### `00-how-it-works.md`

Build a **mental model** before mechanics.

Must include:

| Section | Content |
|---------|---------|
| **Plain-language summary** | One short paragraph a tester could repeat to a colleague |
| **Flow** | Text diagram or mermaid: actors, main steps, outputs |
| **Happy path** | One end-to-end walkthrough (what to do, what you should see) |
| **Example outcome** | Annotated example response, file, or observable effect in English |
| **Not this** | Confusable systems, legacy endpoints, parallel vocabularies |
| **Key terms** | Glossary only after narrative — define jargon when first needed |

Technical detail belongs here at a **readable** level. Deep API specs go in `06-technical-observability/`.

---

## 4. Index Design Rules

`index.md` is a **human front door**, not an ATA audit log.

### Must appear near the top

- One-sentence **why**
- **Start here if testing today** (Path A links)
- **Definition of done** (copy or link from `00-why-and-intent.md`)
- **Start here for full context** (Path B links)

### Must not appear near the top

- Evidence reviewed lists
- A*A handoffs
- Coverage confidence scoring
- Capability context metadata
- Duplicate TAP maps and reading orders

Move agent-oriented metadata to **`10-pack-metadata.md`**.

### Avoid duplication

Do not repeat the full TAP file list in three sections. Use:

- Two path sections (A and B)
- One compact **Reference index** linking all files

---

## 5. Agent Metadata Separation

Create **`10-pack-metadata.md`** for content that helps agents and auditors but clutters human onboarding:

- Evidence reviewed and provenance
- AVA / verification summary
- Coverage confidence statement
- Capability context status (provided / inferred / missing)
- A*A handoffs
- ATA version notes

The chat response may still summarize these; the TAP index should link to `10-pack-metadata.md` at the **bottom** under “Pack metadata (optional)”.

---

## 6. Language And Tone

- Lead with **outcomes**, not implementation vocabulary.
- Use **“you”** and active voice for test steps.
- Introduce identifiers (`IHealthReportProvider`, route paths) **after** the story.
- Prefer **“Expected behaviour”** tables over framework-heavy labels when the audience is mixed.
- Every P0 charter scenario must be **runnable** for the MVP scope, or clearly marked “verify via existing automated test X” with command.

---

## 7. Anti-Patterns

| Anti-pattern | Fix |
|--------------|-----|
| Index opens with ADO IDs and confidence scores | Open with why; IDs in metadata or footer |
| “What changed” lists classes and methods | Move to `01-delivery-context.md`; keep why/intent human |
| Coverage matrix is step 3 in reading order | Move matrix after charters for Path B |
| Scenario says “conceptual / future” for only P0 path | Provide runnable path or point to CI test |
| Identical navigation repeated 3 times | Two paths + one reference index |
| No definition of done | Add to `00-why-and-intent.md` |

---

## 8. Validation Checklist (Human Readability)

Before claiming the TAP is ready, verify:

1. A engineer unfamiliar with the feature can read **only** `00-why-and-intent.md` and explain why testing matters.
2. They can read **only** `00-how-it-works.md` and describe the happy path without reading source code.
3. Path A from `index.md` reaches a runnable test in **≤4 clicks**.
4. Top of `index.md` contains **no** A*A handoffs or evidence lists.
5. Jargon is glossary-backed or deferred until after narrative sections.
6. Definition of done is explicit and testable.

---

## 9. Minimal TAP Exception

For trivial changes (typo, config-only, single-line fix with no behavioural surface), ATA may produce a **compact TAP**:

- `index.md` (includes mini why/intent + test steps inline)
- `08-residual-risk.md` (if any)

State in `10-pack-metadata.md` why the minimal pack was used. Do not use the minimal exception for novel architecture or new user-facing behaviour.
