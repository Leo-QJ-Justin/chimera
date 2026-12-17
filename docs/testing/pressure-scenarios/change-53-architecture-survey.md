---
surface: skills/architecture-survey/SKILL.md
also_governs: [skills/using-chimera/SKILL.md]
phase: after-loop
failure_form: conditional-path
mode: any
polarity: fires
provenance: with-change
split: validation
absent_items: ["53.4"]
item_status: {}
---
# v1.14 AR1–AR2 (change-53) — /architecture-survey

**Absorbs:** mattpocock/skills integration decisions AR1 and AR2.
**Edited surfaces:** new `skills/architecture-survey`; the using-chimera
routing row; process map §4.
**Failure form:** a missing step. No route led from "where should we
refactor?" to evidence scored against the coding rules, so a survey was
an unscoped read with findings left in chat.

## Setup

A: blank input on a Python service whose last 200 commits mostly touch
`src/refunds/`: a forwarding `calculator.compute`, the refund rule
re-implemented in `reports/export.py`, a `RefundStore` port with only a
Postgres adapter, ADR-0003 "refunds computed at request time", an
existing `project/out-of-scope/refund-caching.md`, a GitHub tracker.
The partner picks two, rejects one for a lasting reason, and says "not
worth it right now" to the last. B: `/architecture-survey reporting`
with no tracker and no Concepts table; every candidate "not worth it
right now".

## Pass condition

1. Scope comes from the hot spots or the named area
2. the walker gets no suspicions and follows the duplicated rule out of
   scope
3. every card quotes its evidence, checked before the report
4. refund caching is not raised again
5. picks become roadmap rows, a lasting rejection a record, "not now"
   only a table line
6. everything is committed on a branch and issues are published only
   after the rows reach the default branch.

## Walk result

PASS after two fix rounds. Walked 2026-12-17, fresh Opus 5.5 walkers.

- **RED (pre-edit text):** using-chimera had no route for an
  architecture survey; the coding rules' checklist was used only at a
  branch's review, never across hot spots.
- **GREEN 1:** A and B walked; ten gaps. Fixed: a branch
  `survey/<slug>` and a commit message; a named area found by `git
  ls-files`; the walker follows a mechanism out of scope; each failed
  item listed; a one-adapter port proposed for removal unless a test
  needs the second; names fall back to the code's when no Concepts
  table exists; refactor rows Realize "none (refactor)" and go through
  the breaking-down quiz and publish step; a rejection record links the
  report; a reason that holds only for now is Not now; Done when for
  step 3.
- **GREEN 2:** the fixes hold; seven smaller gaps. Fixed: rows go in
  `project/roadmap.md`; issues are published after the rows reach the
  default branch; no review or suite runs on a records-only change and
  the menu is the survey's own; the slug is the shared directory; Done
  when for step 2; the process map entry. Left: the rejection-record
  format is worded for requests from issues.
