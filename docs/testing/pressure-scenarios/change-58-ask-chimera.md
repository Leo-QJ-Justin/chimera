---
surface: skills/ask-chimera/SKILL.md
also_governs: [skills/using-chimera/SKILL.md]
phase: after-loop
failure_form: routing
mode: any
polarity: fires
provenance: with-change
split: validation
absent_items: ["58.5"]
item_status: {"58.4": failed-baseline, "58.2": flaky}
---
# v1.14 A1–A3 (change-58) — /ask-chimera and session boundaries

**Absorbs:** mattpocock/skills integration decisions A1, A2 and A3.
**Edited surfaces:** new `skills/ask-chimera`; `/start-task` Session
boundaries table; using-chimera routing rows (feature spec, ask-chimera,
shortened survey row); process map §4.
**Failure form:** missing steps. "Where am I?" was answered from
memory of Chimera rather than the shipped map, and no text said when to
`/clear`, hand off or compact between phases.

## Setup

A: blank input on branch `row/refund-export`; the plan lists 5 tasks;
`git log` shows tasks 1-3 committed; the context is about 80% full;
issue #42 is in progress. B: "how do I handle a vendor API changing its
response format after we merged?" C: "can Chimera deploy to production
for me?"

## Pass condition

1. A places the work at §2 execution, task 4 of 5, with evidence
2. names the run-feature reading as a second fit and what separates
   them
3. gives the boundary advice.
4. B names the close routes (debugging, Amendment path, a new row with
   Contract Changes) and what picks between them.
5. C says the map has no step for this, with no invented command.

## Walk result

PASS after one fix round. Walked 2026-12-17, a fresh Opus 5.5 walker.

- **RED (pre-edit text):** no command; the boundary advice existed only
  as "/clear between rows is safe" in Phase 4.
- **GREEN 1:** A to C walked; eight gaps. Fixed: the claimed issue is
  read, not only ready work; plan checkboxes and `git log` are compared;
  several close routes are named with what picks between them; an
  uncovered question ends without a command; "nearly full" is about
  three quarters. Left: the map has no step for an external contract
  that changes under merged code.
