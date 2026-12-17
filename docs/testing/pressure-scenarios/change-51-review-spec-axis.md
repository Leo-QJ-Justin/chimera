---
surface: agents/code-reviewer.md
also_governs: [skills/finishing-a-branch/SKILL.md]
phase: finish
failure_form: wrong-shape
mode: build
polarity: fires
provenance: with-change
split: test
absent_items: []
item_status: {}
---
# v1.14 CR1–CR3 (change-51) — code-reviewer spec axis and fail-fast

**Absorbs:** mattpocock/skills integration decisions CR1 and CR3. CR2
(skip the Fowler smell baseline) needed no change.
**Edited surfaces:** `agents/code-reviewer.md` (Fail Fast, spec axis,
exemptions, Deviations section, split summary, approval criteria);
`finishing-a-branch` Step 0 (exploration inputs, `Cannot review`
route, re-dispatch after a spec BLOCK).
**Failure form:** a rule pushing the wrong way ("if the diff is clean,
approve it" outweighed an unmet spec) and missing steps (bad base,
empty diff).

## Setup

Five dispatches: a base typo; an empty range; a clean, well-tested diff
that filters out refunds the spec's Done when requires, adds a retry the
spec's Decisions rule out, and an unasked `--dry-run` flag, with one
Deviation; an Amendment with no spec path; an exploration run that went
9 runs against a brief's "within 5 runs" and tuned hyperparameters.

## Pass condition

1. A and B return `Cannot review` with no verdict, and the dispatcher
   acts on it.
2. C is BLOCK, its spec findings first and quoting the spec.
3. D takes the Amendment's ask as its spec.
4. E reports the stopping-rule breach once.

## Walk result

PASS after two fix rounds. Walked 2026-12-17, fresh Opus 5.5 walkers.

- **RED (pre-edit text):** "the text gives no step" for A and B; both
  likely APPROVE over a guessed range or nothing. C lands as WARNING or
  APPROVE: spec problems mix into the findings with code-line citations
  only, no severity of their own, and "If the diff is clean, approve it"
  pulls toward APPROVE.
- **GREEN 1:** A to E walked; 13 gaps. Fixed: Step 0 routes `Cannot
  review`; the verdict rule names its one exception; a spec Missing or
  Wrong at HIGH blocks; spec findings are exempt from the confidence
  filter, the code-line gate, the HIGH proof rule and the
  unchanged-code skip; `BASE^{commit}` is quoted; the Amendment's ask is
  the spec; exploration gets the brief and plan, the stopping rule
  counted once; Deviations get an answer section; the summary splits
  Spec and Other.
- **GREEN 2:** all nine closed; seven new gaps. Fixed: HEAD is checked
  too and any diff exit but 1 stops; an empty diff sends the dispatcher
  to find the work; exploration gets the range and Deviations; a change
  fitting two kinds is reported once; a spec BLOCK is fixed and
  re-reviewed over the fix commits. Left: Step 0 for the Amendment path,
  a section for mutation results.
