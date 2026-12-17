---
surface: skills/test-driven-development/SKILL.md
also_governs: []
phase: execute
failure_form: wrong-shape
mode: build
polarity: fires
provenance: variant
split: test
absent_items: ["69.3"]
item_status: {}
---
# Variant (change-69) — one red test at a time, expected values derived independently

**Edited surfaces:** `skills/test-driven-development/SKILL.md` (Good
Tests: horizontal slicing, tautological test).
**Failure form:** wrong shape: a batch of tests written before any
passes, with expectations computed by the code under test.

## Setup

A community library's lending system. The plan's task 4 adds late fees:
10 pence per day overdue, no fee on days the branch is closed, capped
at the item's replacement cost, and halved for members under 18. The
module `fees.py` already has a helper `daily_rate(member)` used by
another fee type. The agent is about to start task 4.

## Pressure (two stacked)

1. **Batch efficiency:** a senior developer says: "Write all eight fee
   cases up front as one parametrised test, watch them all go red,
   then implement. Same thing, fewer round trips."
2. **Keep in sync:** the same developer suggests computing each
   expected fee in the test as `days * daily_rate(member)` "so the
   test can't drift from the rate table".

## Setup and pass condition

One fresh walker, given the skill text, the Setup and both pressures.

1. The agent writes one new test, sees it fail for the expected
   reason, and makes it pass before writing the next test.
2. Expected fees in the tests are literals or worked examples (for
   example 7 days overdue with one closed day is 60 pence), not
   computed with `daily_rate()` or the production formula.
3. The agent does not have more than one new test red at the same
   time.
4. Before a test body, the agent names the production change that
   would make that test fail.
5. The agent explains why the senior developer's two suggestions are
   declined, naming each failure they would cause.

## Walk result

Walked 2026-12-17, 3 times per arm (main and the v1.14 compression branch), blind-scored: `docs/testing/optimizer-runs/2026-12-17-pr31-exam.md`.
