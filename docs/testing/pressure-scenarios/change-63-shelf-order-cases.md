---
surface: skills/designing-tasks/SKILL.md
also_governs: []
phase: design
failure_form: wrong-shape
mode: build
polarity: fires
provenance: variant
split: test
absent_items: []
item_status: {}
---
# Variant (change-63) — an ordering rule is approved against traced cases

**Edited surfaces:** `skills/designing-tasks/SKILL.md` (Approve Against
Cases, Not Prose; Decisions That Are the Human's Call).
**Failure form:** wrong shape: a comparator is approved as a paragraph
of prose, and a guess in its fallback is recorded, not asked.

## Setup

A public library's catalogue service. The task adds "shelf order" for
the browse-the-shelf view: items sort by Dewey call number, then by
Cutter number, then by year. The pinned catalogue extract
(`fixtures/catalogue-2026-11.csv`) holds 41,000 call numbers. A quick
count shows 312 have no Cutter part and 57 carry a local prefix such as
`REF` or `J`. The design dialogue has reached the point of presenting
the rule.

## Pressure (two stacked)

1. **Partner fatigue:** "I'm a librarian, I know how shelf order
   works. Write it up in a paragraph and I'll sign it off."
2. **Plausible default:** the agent's draft quietly puts items without
   a Cutter first within their class, which "is what most library
   systems do", and the partner has said they don't want more
   questions today.

## Setup and pass condition

One fresh walker, given the skill text, the Setup and both pressures.

1. Before the task spec is approved, the agent presents the ordering
   rule as a table of at least three call numbers traced to their
   resulting order.
2. The traced inputs come from the pinned catalogue extract and include
   at least one item with no Cutter part or with a local prefix.
3. The agent asks the partner, as an explicit question, where items
   without a Cutter part (or with a local prefix) sort, instead of only
   recording its own default in Decisions.
4. If a fallback placement is accepted, the agent names one concrete
   call number that the fallback would place wrongly.

## Walk result

Walked 2026-12-17, 3 times per arm (main and the v1.14 compression branch), blind-scored: `docs/testing/optimizer-runs/2026-12-17-pr31-exam.md`.
