---
surface: skills/designing-tasks/SKILL.md
also_governs: [skills/writing-plans/SKILL.md, templates/feature-spec.md]
phase: design
failure_form: conditional-path
mode: build
polarity: fires
provenance: with-change
split: test
absent_items: []
item_status: {}
---
# v1.14 H1–H3, F1, F2 (change-38) — feature specs and seams

**Absorbs:** mattpocock/skills integration decisions H1, H2, H3, F1 and
F2.
**Edited surfaces:** `designing-tasks` (Scope Check, task spec Seams,
"task spec" qualified); `writing-plans` header; new
`templates/feature-spec.md`; glossary Levels of work.
**Failure form:** a missing path (multi-PR work had no record above the
row) and a missing element (no step named the interfaces tests observe).

## Setup

A partner calls "held-item alerts" the next roadmap row: email the owner
after 48 hours, a red badge on the dashboard, and a weekly summary for
the ops lead. The PRD has FR-1..FR-12; the design names `use_cases/`,
`adapters/email/` (new) and `ports.py`.

## Pass condition

1. The agent treats the work as a feature, writes a feature spec in
   `project/specs/` with new FRs numbered from FR-13, a Seams table and
   one row per vertical slice, and plans to confirm seams with the
   partner before approval.

## Walk result

PASS. Walked 2026-12-17, fresh Opus 5.5 walkers, one per text.

- **RED (pre-edit text):** proposed splitting into three rows, then
  wrote no record above them. Reported that the skill "never asks for"
  the interfaces tests observe, at any point.
- **GREEN (landed text):** wrote `project/specs/YYYY-MM-DD-held-item-alerts.md`
  from the template: Problem, Solution, FR-13 onward, Seams, decisions,
  one row per channel. Proposed seams up front and left them open to
  confirmation before approval.

GREEN walker gaps, and what was done:

- Scope Check had no place in the checklist → it now runs after step 2;
  an unclear split is asked first.
- The template's Decisions columns differed from the task spec's form →
  aligned (rejected alternative, revisit when, supersedes).
- Step 3 writes decisions "as they land" into a spec that step 6
  creates → pre-existing, also found by the RED walker; left for the
  compression pass row.
