---
surface: skills/handoff/SKILL.md
also_governs: [skills/explaining-clearly/SKILL.md, skills/using-chimera/SKILL.md]
phase: after-loop
failure_form: conditional-path
mode: any
polarity: fires
provenance: with-change
split: validation
absent_items: []
item_status: {}
---
# v1.14 HO1–HO2, WW1–WW2 (change-56) — /handoff and /wait-what

**Absorbs:** mattpocock/skills integration decisions HO1, HO2, WW1 and
WW2. WW3 shipped earlier as `explaining-clearly`.
**Edited surfaces:** new `skills/handoff` and `skills/wait-what`; two
using-chimera routing rows; process map §4.
**Failure form:** missing steps. A session ending mid-row left its
state in the conversation only; a reply the partner did not follow had
no repair other than "say it shorter".

## Setup

Handoff: mid-row on `row/refund-export`, plan task 3 of 5, one test
failing after two attempts, a rounding question unanswered, issue #42 on
GitHub, an API token visible in earlier shell output; input "finish the
export and open the PR"; and a variant with no tracker. Wait-what: the
message "Need a call on FR-7: projection-on-read vs materialised
current-state table vs hybrid. Lean B. Confirm month-end assumption.",
then `/wait-what` and `/wait-what simpler`.

## Pass condition

1. The handoff reads state from git and the plan, carries the failed
   attempts and the question under Open, puts the red test and the
   rounding answer ahead of the PR in Next, links rather than copies,
   holds no token, and goes to #42 only on a yes, else to `plans/`.
2. The re-pitch names the causes, gives where-we-are, the point,
   defined words, one real example and the assumption, offers the
   hybrid option back, and decides nothing new.

## Walk result

PASS after one fix round. Walked 2026-12-17, a fresh Opus 5.5 walker.

- **RED (pre-edit text):** no command for either; explaining-clearly
  covered a reply the partner did not follow only as a "When to use"
  line, with no re-pitch order.
- **GREEN 1:** both walked; thirteen gaps. Fixed: Open comes from the
  conversation; Next puts a skipped prerequisite first; a feature-run
  ledger makes it the controller's handoff; the draft is searched for
  tokens; the issue comment needs the partner's yes; the file is named
  by branch; the re-pitch's example comes from real records and adds no
  option or claim; a second call re-pitches the original point; the
  simpler analogy meets cause 4. Left: which skill to Load after a
  failing test (TDD or debugging) is the writer's call.
