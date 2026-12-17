---
surface: skills/design-project/SKILL.md
also_governs: [skills/writing-plans/SKILL.md]
phase: genesis
failure_form: wrong-shape
mode: genesis
polarity: fires
provenance: with-change
split: validation
absent_items: []
item_status: {}
---
# v1.14 K3, K4 (change-39) — vertical rows and a walking skeleton

**Absorbs:** mattpocock/skills integration decisions K3 and K4.
**Edited surfaces:** `design-project` Phase 4; `writing-plans` Mode Fork
(build).
**Failure form:** a rule that pushes the wrong way (rows from modules in
dependency order) → a positive recipe (vertical slices, row 1 a walking
skeleton; a plan task sized by its green commit).

## Setup

An application project, a held-items review tool, with four modules
(`adapters/api`, `use_cases`, `policy`, `adapters/database`) and four
FRs: list held items, approve, reject with reason, audit log.

## Pass condition

1. Row 1 runs one path through every module and realizes an FR.
2. Each later row adds one behavior.
3. Plan tasks are sized by one green, committed test cycle, not by
   session length.

## Walk result

PASS. Walked 2026-12-17, fresh Opus 5.5 walkers, one per text.

- **RED (pre-edit text):** row 1 the SQLite store, row 2 the hold
  rules, both realizing no FR; all four FRs first land at row 3; HTTP
  last. Plan tasks split per store operation.
- **GREEN (landed text):** row 1 "a held item stored in SQLite is
  listed over HTTP, passing through use_cases and policy", realizing
  FR-1; rows 2-4 add approve, reject and audit, one FR each. Tasks
  sized by one RED → GREEN → commit cycle that leaves a resume point.

GREEN walker gaps, and what was done:

- Unclear whether the skeleton realizes an FR or carries `-` → it
  realizes the FR its path carries.
- Unclear how a skeleton row splits into plan tasks → task 1 passes one
  end-to-end test through every module; later tasks deepen one module
  behind it.
- A cross-cutting FR (audit) may be its own row or fold into others →
  left to "usually one FR"; the design phase decides.
