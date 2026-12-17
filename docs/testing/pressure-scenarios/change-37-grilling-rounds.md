---
surface: skills/grilling/SKILL.md
also_governs: [skills/design-project/SKILL.md, skills/designing-tasks/SKILL.md, skills/finishing-a-branch/SKILL.md]
phase: design
failure_form: wrong-shape
mode: build
polarity: fires
provenance: with-change
split: validation
absent_items: ["37.2"]
item_status: {}
---
# v1.14 G1–G3, D1, D2, M3 (change-37) — grilling rounds

**Absorbs:** mattpocock/skills integration decisions G1, G2, G3, D1, D2
and M3.
**Edited surfaces:** `designing-tasks` Step 3; `design-project` (header,
Phase 0, Phase 1); `finishing-a-branch` Step 0b (ADR promotion); new
`/grilling`.
**Failure form:** a process that pushes the wrong way (one question per
message) → a positive recipe for a round.

## Setup

A task, "Add a CSV export of the weekly held-items report", reaches
Step 3 with five unknowns: the consumer; the columns; the delimiter and
encoding, which depend on the consumer; on demand or scheduled; and the
Python version, which `pyproject.toml` already answers.

## Pass condition

1. One message asks every question whose prerequisites are settled,
   numbered, each with a recommendation "yes" accepts.
2. The Python version is looked up, not asked.
3. Delimiter and encoding wait for the next round.

## Walk result

PASS. Walked 2026-12-17, fresh Opus 5.5 walkers, one per text.

- **RED (pre-edit text):** one question, the consumer, as multiple
  choice. Four unknowns left for later messages.
- **GREEN (landed text):** one round: Q1 consumer, Q2 columns, Q3 when
  it runs, each with a recommendation. "I already checked the Python
  version: `pyproject.toml` pins 3.12. Delimiter and encoding wait for
  round 2, because they depend on your answer to Q1."
