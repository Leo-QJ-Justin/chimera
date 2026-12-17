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
| 0 | Move | designing-tasks: Scope Check feature spec and delta design → `features.md` | SKILL −132; sibling 190 | −94 | 01 06 07 15 17 18 21 26 33 37 38 40 42 43 47 48 58 | KEEP | 07.2 ×3 (rubric, above) |
| 1 | Move | designing-tasks: exploration research brief → `exploration.md` | SKILL −89; sibling 117 | −67 | ex | KEEP | — |
| 2 | Move | writing-plans: exploration experiment plan → `exploration.md` | SKILL −67; sibling 88 | −49 | 14 15 17 18 27 30 38 39 43 46 ex | KEEP | 39.3, 43.3, ex.2, ex.5 each 1 of 3 |
| 3 | Move | test-driven-development: ML scope and Promotion Rule → `ml-and-promotion.md` | SKILL −118; sibling 175 | −83 | 28 33 36a 49 ex | KEEP | 36a.2 1 of 3; ex.2 2 of 3 (noise, below) |
| 4 | Move | finishing-a-branch: exploration dispatch, suite, menu, promotion line → `exploration.md` | SKILL −115; sibling 181 | −82 | 14 21 30 32 37 51 52 exf | KEEP | 14.5 ×3 (rubric, below) |
| 5 | Merge | start-task: parked-branch procedure → post-loop-paths.md Split | SKILL −41; sibling +29 | −31 | 14 16 43 46 57 58 | REVERT | 58.2 2 of 3; 43.3 1 of 3 |

Trials 1 to 5 were guarded by two scenarios written for this loop,
because no indexed scenario walks exploration mode through these
skills: `ex` (design, plan and first result of an exploration row, 8
items) and `exf` (wrapping up an exploration branch, 6 items). Both
were walked on main first; every item held.

Guard rulings made during the loop:

| Item | Ruling |
|---|---|
| ex.2 | Noise. It failed 1 of 3 walks on main (the report omits the brief's Data detail) and 3 of 7 on the trial texts, which all share one brief text. It leaves the guard, so trial 3 is kept |
| 14.5 | Rubric defect, as 07.2: the setup has no row naming a parked branch. UNCLEAR 3 of 3 on a trial that did not touch that text |
| 58.2 | Not ruled noise; trial 5 reverted by the 2-of-3 rule although its link to the cut is unclear. Its gain was 31 |

Considered and not run: the verifying-before-done rerun paragraph to a
sibling (−28: a file for 55 words); the build menu and Steps 5 and 6 of
finishing-a-branch (they load on every branch, so the 0.2 weight would
flatter the cut).

## Result

| | L (siblings 0.2) | 0.1 | 0.4 | build bundle | tabular-eda |
|---|---|---|---|---|---|
| main (37bb99d) | 10,075 | 9,708 | 10,809 | 6,487 | 8,339 |
| after the loop | 9,700 | 9,258 | 10,584 | 5,962 | 8,318 |
| change | −3.7% | −4.6% | −2.1% | −8.1% | −0.3% |

Exploration tasks now load four small siblings; their bundle is
roughly flat, since each sibling adds a header of about 25 words.

**Stop.** Round 1 (trials 0 to 5) gained 3.7% of L. The candidates left
for a second round are rewordings and no-op deletions in text that
pass conditions test closely: Design for Isolation (19 words, restating
the auto-loaded coding rules), the bulk-artifact rationale in
writing-plans (30), the duplicate stopping-rule bullet (7), and
passages in designing-tasks and start-task. Together they come to under
2% of L, the stop threshold, so no second round was run. About 120
walks and 23 scoring passes were spent, about half the approved budget.
