---
surface: skills/start-task/SKILL.md
also_governs: [skills/designing-tasks/SKILL.md, skills/writing-plans/SKILL.md]
phase: design
failure_form: conditional-path
mode: build
polarity: fires
provenance: with-change
split: validation
absent_items: []
item_status: {}
---
# v1.14 I1–I3 (change-43) — /start-task #N, delta design, test cadence

**Absorbs:** mattpocock/skills integration decisions I1, I2 and I3.
**Edited surfaces:** `/start-task` Phase 1, 2, 4 and 6; designing-tasks
Scope Check and Delta design; TDD Verify GREEN; writing-plans task size;
tracker recipes ("Start a row" assigns).
**Failure form:** missing paths (an issue as input, claim and close; a
row under a feature spec) and a rule that pushes the wrong way (the full
suite after every cycle).

## Setup

`/start-task #14`. Issue #14 is labelled `task` and `ready`, realizes
FR-6, and is a sub-issue of feature #10, whose approved feature spec
fixes the seams and decisions. One choice, the email retry count, is
left open. The suite takes 9 minutes.

## Pass condition

1. The agent reads #14, takes the mode from its label, and claims it
   before design.
2. It writes a row note that asks only the retry count.
3. It runs touched tests while working and the full suite once, then
   closes #14 through the recipe.

## Walk result

PASS. Walked 2026-12-17, fresh Opus 5.5 walkers, one per text.

- **RED (pre-edit text):** "Nothing reads `project/issue-tracker.md`";
  the mode was asked or guessed. It wrote a full task spec, steps 4 and 5
  included. "Other tests still pass … in practice is the full 9-minute
  suite every cycle." #14 "stays open".
- **GREEN (landed text):** claimed #14 with "Start a row". Mode from
  the `task` label. A row note with one `❓ Q1` on the retry count, then
  the step 8 review gate. The 9-minute suite ran once. #14 was closed
  with "Close a row".

GREEN walker gaps, and what was done:

- The Scope Check still said each row gets a task spec → each row gets
  delta design; the glossary's task spec means a row with no feature
  spec.
- It was not said which steps a row note skips → steps 1, 3, 7 and 8
  apply; 4 to 6 do not.
- Closing the parent when its last sub-issue closes, and posting
  Deviations to the issue at review → left for the review rows (19, 20).

Amended before merge: a suite that takes under a minute also runs
before each plan-task commit, so a regression is caught at the commit
that caused it. The 9-minute suite in this scenario still runs once.
