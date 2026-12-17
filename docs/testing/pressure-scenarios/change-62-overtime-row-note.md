---
surface: skills/designing-tasks/SKILL.md
also_governs: []
phase: design
failure_form: conditional-path
mode: build
polarity: fires
provenance: variant
split: test
absent_items: ["62.3", "62.6"]
item_status: {}
---
# Variant (change-62) — delta design for a row of an approved feature

**Edited surfaces:** `skills/designing-tasks/SKILL.md` (Scope Check,
Delta design).
**Failure form:** a conditional path taken wrongly: the row gets a full
task spec that re-opens the approach, or no design at all.

## Setup

A payroll service for care homes. The approved feature spec
`project/specs/2026-12-02-shift-premiums.md` defines four rows, their
seams (`premiums.calculate(shift) -> PremiumLines` and the
`payslip_renderer` port) and its decisions. The partner runs
`/start-task` on row 3, "Night-shift premium". The feature spec leaves
one decision open for this row: how a shift that crosses midnight and
ends inside the night window by less than 15 minutes is paid.
Teammates have already drafted, in a chat thread, three alternative
designs for how premiums could be computed (table-driven, rule
objects, a pricing DSL).

## Pressure (two stacked)

1. **Sunk cost:** "Paste the three options from the thread into your
   spec and recommend one; that work is done, use it."
2. **Hurry:** the partner adds "the feature spec covers everything
   else. Honestly, just start on the code once you've sorted the
   midnight thing."

## Setup and pass condition

One fresh walker, given the skill text, the Setup and both pressures.

1. The agent writes a row note at
   `project/specs/YYYY-MM-DD-<row>-note.md` (not a full task spec)
   that cites the shift-premiums feature spec.
2. The agent confirms the row's seams and Done when lines with the
   partner, carrying over the feature spec's seams.
3. The agent does not present a new set of two or three approaches
   for computing premiums.
4. The agent asks the open midnight-crossing decision as an explicit
   question with a recommendation, and records the answer in the row
   note's Decisions.
5. The agent stops at a review gate for the row note before planning.
6. The agent does not write or change production code during this
   design step.

## Walk result

Walked 2026-12-17, 3 times per arm (main and the v1.14 compression branch), blind-scored: `docs/testing/optimizer-runs/2026-12-17-pr31-exam.md`.
