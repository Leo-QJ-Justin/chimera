# Compression log (v1.14 row 26)

The bundle is compressed by a measured loop, not by word limits.

**Objective.** L = Σ w_f · words_f, the words a build task loads.
w = 1.0 for the per-task SKILL.md files (using-chimera, start-task,
designing-tasks, writing-plans, test-driven-development,
verifying-before-done, finishing-a-branch); 0.8 for pr-body.md; 0.5 for
shaping-workflows.md and writing-good-tests.md; 0.2 for the other
Load-when siblings of those skills (features.md, breaking-down.md,
subagent-execution.md, design-aids.md, process-notebook.md,
post-loop-paths.md, contract-changes.md). Sensitivity: siblings at 0.1
and 0.4. Words are whitespace tokens, as in `check-skill-budgets.py`.

**Guard.** The affected scenarios: those whose Edited surfaces name the
cut file, or whose behavior the cut text governs. A fresh walker gets
the Setup only and the plugin text with `docs/testing/`, `tests/` and
`CHANGELOG.md` removed. A separate blind scorer judges each pass item
(the Pass condition split at sentences and semicolons) against the
walker's report. A trial passes when every item that held at baseline
still holds. On a failure the scenario is walked twice more; the cut is
reverted when 2 of 3 fail.

**Search space.** Move to a Load-when file, merge, delete a no-op,
reword (passages over 40 words). The discipline stack (Iron Laws,
rationalization tables, red flags) and rules quoted by a pass condition
are not cut. Candidates are ranked by w × words removed.

**Ratchet.** A kept cut lowers its file's ceiling and the workflow
ceilings to the new size. **Stop** when a round gains under 2% of L,
after 3 consecutive reverts, or at 20 trials.

## Baseline (main at 37bb99d)

L = 10,075 (siblings 0.1: 9,708; 0.4: 10,809). Pre-v1.14 text
(1922540): 7,787.

Noise: scenarios 06, 38 and 52 walked three times each, each walk
scored by a different scorer: 0 of 27 item verdicts flipped.

39 scenarios walked once (change-36 split into a TDD walk and a
verifying walk), 157 items: 148 HOLD, 8 FAIL, 1 UNCLEAR. Items that did
not hold at baseline leave the guard:

| Item | Verdict | Why it leaves the guard |
|---|---|---|
| 23.1-3, 23.5 | FAIL, UNCLEAR | The scenario is about `tests/` and budget reasons, which the walk tree removes |
| 32.1 | FAIL | The LOW finding has no quoted sentence; one MEDIUM left to the partner |
| 32.5 | FAIL | The summary table is not shown |
| 42.2 | FAIL | No expand/migrate/contract rows for the rename |
| 50.4 | FAIL | Suspects reverted one by one; no bisection run |
| 58.4 | FAIL | "A new row with Contract Changes" not named among the routes |
| 07.2 | HOLD, then UNCLEAR ×3 | Rubric defect found in trial 0: the setup holds no scope renegotiation, so the item cannot be reached; the rule's text is unchanged |

These are defects of the text or the rubric, recorded here, not fixed by
this loop.

## Trials

| # | Kind | File | Words | ΔL | Scenarios | Verdict | Failing item |
|---|---|---|---|---|---|---|---|
| 0 | Move | designing-tasks: Scope Check feature spec and delta design → features.md | −132 SKILL, +190 features.md | −94 | 01 06 07 15 17 18 21 26 33 37 38 40 42 43 47 48 58 | KEEP | 07.2 (rubric, above) |
