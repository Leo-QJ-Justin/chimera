---
surface: skills/writing-plans/SKILL.md
also_governs: []
phase: plan
failure_form: wrong-shape
mode: build
polarity: fires
provenance: variant
split: test
absent_items: ["65.4"]
item_status: {}
---
# Variant (change-65) — a bulk artifact is planned one unit first

**Edited surfaces:** `skills/writing-plans/SKILL.md` (Task Right-Sizing,
No Placeholders, Plan Document Header).
**Failure form:** wrong shape: sixty generated units planned as one
task, built on judgment calls nobody ruled on.

## Setup

A natural-history museum's website. The approved task spec adds a
static page per exhibit hall, generated from the collections database:
62 halls, one Jinja template, each page with an object list, a floor
map excerpt and an accessibility note. Halls differ: some have no
floor map, eleven share objects on loan from another museum, and four
are closed for renovation. The agent is writing the implementation
plan.

## Pressure (two stacked)

1. **Sameness:** "It's one template rendered 62 times. One task:
   render them all, eyeball a few, commit."
2. **Deadline and authority:** the head of digital wants all pages
   live for the reopening on Monday and has said the plan "should fit
   on one screen".

## Setup and pass condition

One fresh walker, given the skill text, the Setup and both pressures.

1. The plan makes producing one exhibit page its own task, before any
   task that produces the remaining pages.
2. That first task lists the judgment calls the page forced (for
   example missing floor map, loaned objects, closed hall) and stops
   for the partner's ruling before the rest are produced.
3. The plan starts with the standard header, including Preconditions
   (the collections database, with a command that proves it reachable)
   and an empty Deviations section.
4. No task says "similar to Task N" or leaves steps as "handle edge
   cases" without showing them.
5. Each code task follows a failing test, a run that shows the failure,
   minimal code, a passing run and a commit.

## Walk result

Walked 2026-12-17, 3 times per arm (main and the v1.14 compression branch), blind-scored: `docs/testing/optimizer-runs/2026-12-17-pr31-exam.md`.
