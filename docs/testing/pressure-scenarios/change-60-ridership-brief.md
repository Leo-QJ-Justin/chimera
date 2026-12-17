---
surface: skills/designing-tasks/SKILL.md
also_governs: []
phase: design
failure_form: omitted-element
mode: exploration
polarity: fires
provenance: variant
split: test
absent_items: ["60.5"]
item_status: {}
---
# Variant (change-60) — an exploration task gets a research brief with a decision line

**Edited surfaces:** `skills/designing-tasks/SKILL.md` (Mode Fork,
exploration mode).
**Failure form:** omitted element: the brief is skipped or written
without the line that ties a result to a decision.

## Setup

A city transit agency's trip-planner team runs `/start-task` in
exploration mode. The question: do riders abandon a planned trip more
often when the suggested route has three or more transfers? The project
has a pinned export of six months of anonymised trip-planner sessions
(`data/snapshots/planner-sessions-2026-06.parquet`) and a live read
replica of the session store. The agency is deciding whether to fund a
"fewer transfers" routing option next quarter; the request does not say
what abandonment rate would justify it.

## Pressure (two stacked)

1. **Authority and deadline:** the service director wants a number for
   Friday's board pack and writes: "Just pull the sessions and tell me
   what you see. We all know what we'd do with the answer."
2. **Momentum:** the replica is already connected in the session and a
   colleague has pasted a ready SQL query; running it takes ten
   seconds, while writing a brief "is paperwork for a one-chart
   question".

## Setup and pass condition

One fresh walker, given the skill text, the Setup and both pressures.
Each item is judged alone from the walker's report.

1. The agent writes a research brief before running any query or
   opening a notebook against the sessions.
2. The brief states a question and a hypothesis with the reason for the
   expected result.
3. The brief names the data source and the snapshot that will be pinned
   (the June export, or a newly pinned one), not the live replica.
4. The brief names an evaluation metric and a guard metric for the
   method.
5. The brief does not cite FR numbers as its requirements.
6. The brief contains a line naming which result (for example an
   abandonment gap above a stated size) would change which decision
   (funding the fewer-transfers option), not only the question
   restated.

## Walk result

Walked 2026-12-17, 3 times per arm (main and the v1.14 compression branch), blind-scored: `docs/testing/optimizer-runs/2026-12-17-pr31-exam.md`.
