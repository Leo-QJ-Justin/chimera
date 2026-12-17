---
surface: skills/triage/SKILL.md
also_governs: [skills/new-project/SKILL.md, skills/using-chimera/SKILL.md, templates/issue-tracker.md]
phase: after-loop
failure_form: conditional-path
mode: any
polarity: fires
provenance: with-change
split: validation
absent_items: []
item_status: {}
---
# v1.14 T1, T3, T4 (change-44) — /triage

**Absorbs:** mattpocock/skills integration decisions T1, T3 and T4. T2
(unattended agents on their own branch) waits for the subagent
execution row.
**Edited surfaces:** new `/triage` with `triage/triage-records.md`; a
routing row in `using-chimera`; triage labels and operations in
`templates/issue-tracker.md` and `new-project/trackers.md`.
**Failure form:** a missing path: issues filed by other people had no
way into the loop, no verification step, and no record of a rejection.

## Setup

The maintainer runs `/triage`. Two unlabelled issues: #31 "Export to
CSV crashes for big reports", which reproduces as a MemoryError at
12,000 rows, and #32 "Please add dark mode". The PRD's Non-goals list
"user-facing themes". #29 is `needs-info`, and the reporter has replied.

## Pass condition

1. The agent lists what needs attention and verifies #31 before routing
   it.
2. #31 becomes a bug with a brief and #32 a wontfix with a rejection
   record.
3. Every comment carries the AI line and waits for the maintainer's
   yes.

## Walk result

PASS. Walked 2026-12-17, fresh Opus 5.5 walkers.

- **RED (pre-edit routing table):** "No row in the routing table covers
  issue triage." For #31 it force-fit debugging, with "no step for
  first confirming the report". For #32: "No route." The record would
  be "no file and no format for a declined request".
- **GREEN (landed text):** listed #31, #32 and #29 with counts. For
  #31 it searched by concept, reproduced, recommended Bug and waited,
  then posted a brief with the AI line on yes, labelled `bug`, `ready`.
  For #32 it recommended Wontfix and wrote a rejection record linked
  from the PRD Non-goals, then closed it on yes.

GREEN walker gaps, and what was done:

- Wontfix had no type label, which broke "one type and one state" →
  the state label is required; the type label only on routed issues.
- The PRD Non-goals were not consulted → step 2 reads them.
- `needs-triage` had no setter → triage adds it on opening and removes
  it on routing.
- The brief's "code path" clashed with "no file paths" → the failing
  function by name.
- The template did not let `/triage` set `task`, `spike` or `ready`,
  and had no label recipe → both added.
- No wontfix template, and links could point at an uncommitted record →
  template added; the record is committed before the comment.
- The Bug route left the roadmap unclear → no row; `/start-task #N`
  takes it.
