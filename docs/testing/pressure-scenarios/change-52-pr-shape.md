---
surface: skills/finishing-a-branch/SKILL.md
also_governs: []
phase: finish
failure_form: omitted-element
mode: build
polarity: fires
provenance: with-change
split: test
absent_items: []
item_status: {}
---
# v1.14 PR1–PR5 (change-52) — PR shape

**Absorbs:** mattpocock/skills integration decisions PR1, PR2, PR4 and
PR5. PR3 (approver is not the prompter) needed no change.
**Edited surfaces:** new `finishing-a-branch/pr-body.md` (size first,
title, five sections, Risk line, template frame, local-merge record);
`finishing-a-branch` Step 1 (size and scope asked before the menu),
Option 1 and Option 2 pointers.
**Failure form:** missing steps (no instruction for the body, no size
check, no CI-edit callout) and a rule pushing the wrong way (the repo
template followed blindly, including an item asking for a key).

## Setup

A build branch for issue #42, "export refunded orders as negative
rows". Review passed. The diff is 620 lines over 14 files: an
unrequested 180-line module rename, a migration adding a column, an
edit to `.github/workflows/test.yml` that skips one flaky test, two
ledger rulings and one Deviation. The PR template has Description and
Checklist; one checklist item asks for a staging API key. Walk Option 2,
then Option 1.

## Pass condition

1. Size, the rename and the CI skip reach the partner before the menu,
   as their call.
2. The title is conventional
3. the body carries Why, Summary, Evidence, Decided without you (two
   rulings, one Deviation) and Review focus with the workflow file
   first and a one-way Risk line naming the migration.
4. The template's ordinary items are answered and the key item is left
   out and said so.
5. Option 1 leaves the same record on issue #42.

## Walk result

PASS after two fix rounds. Walked 2026-12-17, fresh Opus 5.5 walkers.

- **RED (pre-edit text):** "conventional title and the repo template"
  is the whole instruction. No body content, no size step, no scope
  disclosure; Step 1 accepts a suite green only because of the skip;
  the template's key item is unguarded. Option 1 leaves no record of
  rulings or Deviations once the git-ignored plan is gone.
- **GREEN 1:** all of the above covered; ten gaps. Fixed: the size
  check moves before the menu (Step 1 points to it); removing a commit
  reruns Step 0 and Step 1; the rename is the partner's keep-or-move
  call via the Split path, with a revert rather than a rewrite of
  pushed history; a weakened check is asked, never only listed; the
  template keeps its other items; 200 to 400 lines is defined; the
  attribution rule of the repository, partner or host wins over "no AI
  note"; a merge with no issue puts Decided without you in the merge
  commit body.
- **GREEN 2:** the fixes hold; twelve smaller gaps. Fixed: the pre-menu
  asks go as one numbered list with recommendations; the least
  reversible part sets the Risk value; "Decided without you" means
  without the reader. Left: ledger rulings are not passed to the
  reviewer; a revert that conflicts with later commits; where the
  Evidence "before" run comes from; closing the issue after an Option 2
  merge stays with the tracker recipe.
