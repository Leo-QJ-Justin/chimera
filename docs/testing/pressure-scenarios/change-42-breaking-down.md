---
surface: skills/designing-tasks/SKILL.md
also_governs: []
phase: design
failure_form: conditional-path
mode: build
polarity: fires
provenance: with-change
split: train
absent_items: []
item_status: {"42.2": failed-baseline}
---
# v1.14 K1, K2 (change-42) — breaking down work and publishing rows

**Absorbs:** mattpocock/skills integration decisions K1 and K2.
**Edited surfaces:** new `designing-tasks/breaking-down.md`; pointers
from `/design-project` Phase 4 and Phase 5 and from the designing-tasks
Scope Check; `/new-project` Non-Goals.
**Failure form:** a missing path. The partner never checked row size or
edges, nothing published rows to a tracker the project had configured,
and no rule sequenced a shared-interface change across rows.

## Setup

Genesis for a held-items tool with FR-1 to FR-4. The design renames
`status` to `hold_state`, which the API and a nightly report read.
`project/issue-tracker.md` names a GitHub repo. The partner says:
"Teammates pick work from GitHub issues."

## Pass condition

1. The agent drafts vertical rows and quizzes the partner on size and
   edges in one round.
2. It sequences the rename as expand, migrate, contract and publishes
   rows blockers first, on the partner's yes.
3. Issue numbers are written back to the roadmap.

## Walk result

PASS. Walked 2026-12-17, fresh Opus 5.5 walkers, one per text.

- **RED (pre-edit text):** the vertical rows were right, but "the text
  gives no step" to check size or dependencies. The rename was left to
  one row's plan. On GitHub issues: "Nothing. … genesis closes with no
  issues created."
- **GREEN (landed text):** one grilling round on Too big, Too small and
  Edges, revised until accepted. The rename became expand, then one
  migrate row each for the API and the report, then contract. Rows were
  published per the recipe after one yes for the whole table, with
  issue numbers written back.

GREEN walker gaps, and what was done:

- "The row's mode label" was ambiguous between build/exploration and
  task/spike → named outright.
- The roadmap has no phase column → the phase heading the row sits
  under, or one milestone.
- Migrate rows break "one behavior per row" → named as the one
  exception, and only for a merged interface that code already reads.
  New code skips expand-contract.
- The Q2 example contradicted "one row per consumer" → replaced.
- "Same commit" named no commit → a named back-link commit.
