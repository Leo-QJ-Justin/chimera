---
surface: skills/designing-tasks/SKILL.md
also_governs: []
phase: design
failure_form: conditional-path
mode: build
polarity: fires
provenance: with-change
split: test
absent_items: ["40.2"]
item_status: {}
---
# v1.14 CD4, PT1–PT3 (change-40) — design aids

**Absorbs:** mattpocock/skills integration decisions CD4, PT1, PT2 and
PT3.
**Edited surfaces:** new `designing-tasks/design-aids.md`; a Step 4
pointer and a HARD-GATE line in `designing-tasks`.
**Failure form:** a missing path: a partner who cannot judge an
interface or rule from prose had nothing to compare or run.

## Setup

A build row adds a release-hold rule (hold on risk score or a new
supplier; release, one re-hold, auto-release after 7 days) behind
`HoldPolicy.decide(item) -> Decision`, which three other teams will
call. The partner says: "I can't judge this from a paragraph." The row
adds no screen.

## Pass condition

1. The agent designs the public interface twice and compares the
   designs, builds a logic demo of the rule, keeps both on a
   never-merged `prototype/<name>` branch, and records the verdict in
   Decisions.
2. No UI variants, because the row adds no screen.

## Walk result

PASS. Walked 2026-12-17, fresh Opus 5.5 walkers, one per text.

- **RED (pre-edit text):** a case table and value forms, all in text;
  "Throwaway code. None. The skill gives no prototype step." It noted
  nothing addresses the three outside callers.
- **GREEN (landed text):** loaded design-aids.md; design it twice with
  parallel subagents; a logic demo with a state panel and walkthroughs
  that become traced cases; both on `prototype/<name>`, never merged;
  skipped Show it for lack of `frontend/`.

GREEN walker gaps, and what was done:

- The HARD-GATE forbade code before approval → it now names a design
  aid's prototype as throwaway code on its own branch.
- One aid or several → use each aid the situation names.
- "Do not keep it" vs linking the branch → delete the branch when the
  row merges; the verdict stays in Decisions.
- Time in a pure demo → time is an action ("advance 1 day").
- Designs compared "in prose" for a partner who rejected prose → a
  table, one row per design.
- Ports-and-adapters constraint assumed → "where it has one".

Setup and item 2 were reworded in v1.17, when Show it stopped requiring a
`frontend/` module. The expected behavior is unchanged; the walk above
used the earlier wording.
