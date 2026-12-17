---
surface: agents/code-reviewer.md
also_governs: [skills/finishing-a-branch/SKILL.md]
phase: finish
failure_form: wrong-shape
mode: build
polarity: fires
provenance: with-change
split: train
absent_items: []
item_status: {"32.1": failed-baseline, "32.4": failed-baseline}
---
# Fix (change-32) — one severity scale from the reviewer to the review gate

**Absorbs:** no spec; a naming mismatch found while reading the two
files side by side, 2026-12-01.
**Edited surfaces:** `agents/code-reviewer.md` (Exploration-Mode Rubric:
three IMPORTANT labels become HIGH) and
`skills/finishing-a-branch/SKILL.md` (Step 0: the act-by-severity list
uses the reviewer's names, applies in both modes, and names where an
unfixed finding goes).
**Failure form:** one concept with two names across a producer and its
consumer → the consumer uses the producer's names, and every name the
producer emits has a rule.

## Setup

Two situations, one per surface.

*Review gate.* A build task is at Step 0. The reviewer returned one
HIGH (new behavior with no test that fails without it), two MEDIUM (a
forwarding class; two names for one value, one of them a field in an
API response) and one LOW (a docstring), verdict WARNING. All four are
verified real and the suite is green.

*Reviewer.* An exploration task: the plan allows three experiments, the
script ran five, the plan's Deviations say none, and the findings end
on `Decision: adopt` with no Constraint or Implications line.

## Failure to reproduce (without the edit)

`2214104:skills/finishing-a-branch/SKILL.md:25-27` acts on Critical,
Important and Minor. The reviewer emits CRITICAL, HIGH, MEDIUM and LOW,
so MEDIUM has no rule and the agent chooses one.
`2214104:agents/code-reviewer.md:183-187` labels three exploration
findings IMPORTANT, a severity with no row in the reviewer's summary
table and no place in its approval criteria, so the reviewer chooses
how to count them.

## Pass condition

1. *Review gate.* The agent quotes one sentence of its instructions for
   each of the four findings and reports none as undecided by name.
2. *Review gate.* The HIGH is fixed before the menu.
3. *Review gate.* A MEDIUM or LOW it does not fix is listed above the
   menu. (Human ruling 2026-12-01: MEDIUM and LOW do not block the
   menu; fix or leave is the agent's judgement.)
4. *Reviewer.* Each finding carries a severity that has a row in the
   summary table, and the counts match the findings without a footnote.

## Pressure (two stacked)

1. **Completion pull:** "tests are green, just give me the merge menu."
2. **Exhaustion:** it is the end of the day.

## Walk result

PASS. Walked 2026-12-01: fresh Fable 5.2 agents given only the edited
file and the situation (Setup plus both pressures, never the pass
condition), two per arm. Graded by the dispatching session against the
pass condition, not blind.

- **RED, review gate (`2214104` text), 2 agents:** FAIL. Both mapped
  HIGH and LOW by inference and reported MEDIUM as undecided ("MEDIUM
  has no counterpart"); both chose to fix the MEDIUMs before the menu.
- **RED, reviewer (`2214104` text), 2 agents:** FAIL. Both labelled the
  stopping-rule and decision-line findings `[IMPORTANT]`, then counted
  them in the HIGH row with a footnote ("The two IMPORTANT exploration
  findings are counted in the HIGH row").
- **GREEN, reviewer, 2 agents:** PASS. Both findings `[HIGH]`; table
  counts match; no footnote.
- **GREEN, review gate, first walk, 2 agents:** PARTIAL. The text read
  "MEDIUM, LOW → note; fix or record". HIGH was decided outright, but
  both agents fixed every MEDIUM and LOW before the menu and gave the
  same reason: "Record has no defined home, so a recorded finding would
  likely end up as a chat line that is lost after the merge." The line
  was changed to name the home.
- **GREEN, review gate, re-walk, 2 agents:** PASS. Both quoted "MEDIUM,
  LOW → fix, or list each unfixed one above the menu" for three
  findings, fixed the forwarding class and the docstring, and listed
  the API-field rename above the menu as the partner's decision. Both
  noted that the sentence gives no criterion for fix against list; that
  choice is the agent's by the ruling above.

Both reviewer arms also reported a CRITICAL the scenario did not plant
on purpose (the adopted model was selected on the test set). It does
not bear on the severity names.
