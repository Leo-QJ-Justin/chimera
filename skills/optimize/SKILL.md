---
name: optimize
description: Optimize skill or instruction text against a measured objective, keeping an edit only when scenario walks show the behavior held, with a held-out test at the end
argument-hint: "[objective: words | pass-rate] [files to edit | blank for the build bundle]"
disable-model-invocation: true
---

# /optimize

**Input**: $ARGUMENTS — where the host does not substitute this token, the
input is the text typed after the command.

An edit to instruction text is an experiment: it changes a cost or a
behavior, and a scenario walk measures whether the behavior held. This
command runs those experiments in a loop, one edit per trial, and reads
a held-out test set once at the end. It changes text only through
kept trials, and every trial is logged, kept or reverted.

Use it when a bundle must shrink (objective `words`) or a rule keeps
failing its scenarios (objective `pass-rate`). Writing a new skill is
`chimera:creating-skills`, not this.

## Terms

| Term | One of these per | Meaning |
|---|---|---|
| scenario | rule under test | A file in the scenario directory: front matter tags, Setup, numbered pass condition. **The unit of analysis** |
| item | line of a pass condition | `06.2` is item 2 of scenario 06 |
| walk | fresh agent run | One walker reads one text version and one Setup |
| observation | item per walk | HOLD, FAIL or UNCLEAR, from a blind scorer |
| arm | text version in a comparison | `baseline` or `candidate` |
| split | scenario | `train` (proposer and screen), `validation` (guard), `test` (read once) |
| run | invocation | One run file, one branch, one objective |

Scripts are in this skill's `scripts/` directory; run them from the
repository root. `manifest.py check` must pass before step 1.

## 1. Pre-register

Create the branch `optimize/<slug>` and write the run file
`docs/testing/optimizer-runs/YYYY-MM-DD-<slug>.md` from
`run-file.md` in this skill (**Load** it now). It fixes, before trial 1:
objective, weights file, edit operators, files in scope, margin, walks
per arm, stop rules, trial budget, seed. Present it to your partner;
nothing below starts without approval. Advance approval ("whatever you
write") counts for fields that follow this skill; a field that departs
from it (fewer walks, a wider margin, a protected passage in scope)
needs your partner's words naming that field. A change to the run file
after approval starts a new run.

**Done when** the run file is approved and committed.

## 2. Calibrate

Walk every validation scenario 3 times and every train scenario once
on the baseline text (procedure: *One walk*, below). Then:

```bash
python3 skills/optimize/scripts/analyze.py calibrate obs/calibration.csv --seed <seed>
```

Put each item it lists as never held to your partner as a status
question (unreachable, env-dependent, failed-baseline), one numbered
list with a recommendation each; write the answers into the scenario
front matter. Record the flaky items, the estimated false revert rate
and the detection rate in the run file. An estimated false revert rate
above 0.2 or a detection rate below 0.5 goes to your partner with the
walk count that would fix it.

Statuses change here or by a ruling of your partner recorded in the run
file, never after a trial fails. With your partner away, the run goes
on: an unruled item keeps its status, and its question waits in the
run file for the hand-back.

**Done when** the run file carries the calibration figures.

## One walk

1. Export the text version once per arm:
   `walk.py tree <revision> <dir>` (pruned of `docs/testing/`, `tests/`,
   `CHANGELOG.md`).
2. Dispatch a fresh subagent with `walk.py walker <scenario> <dir>`.
   It never sees the pass condition.
3. Dispatch a second fresh subagent with `walk.py scorer <scenario>
   <report>`. Shuffle reports from both arms first; the scorer never
   learns the arm.
4. Append one row per item to the observations CSV:
   `arm,scenario,item,walk,verdict`.

Read 1 in 10 scored items against its report yourself; a verdict you
would score differently goes in the run file, and three in one trial
stop the run for a rubric fix.

## 3. Propose one edit

Rank candidate edits by weight × words removed (`objective.py` prints
both); try the highest first. Operators: **move** a passage to a
Load-when sibling, **merge** duplicates, **delete** a no-op, **reword**
a passage over 40 words. For `pass-rate`, propose from the failing
train walks' reports. One edit per trial, never a whole-file rewrite.

Never propose, under `words`, a cut to an Iron Law, a rationalization
table, a red flags list, or a sentence a pass condition quotes; drop
such candidates before ranking. Read train scenarios
only; validation and test scenario files stay closed to you as
proposer.

A moved passage's new file gets a weights line before L is measured;
`objective.py` exits 1 on an unweighted sibling.

Commit the edit as one commit: `refactor(<file>): <edit> (optimize
<slug>, trial N)`.

## 4. Screen

Affected scenarios: those whose `surface` or `also_governs` names an
edited file, plus any whose item text quotes the edited passage
(`grep`). Walk each affected train scenario once on the candidate and
run `analyze.py guard`. A REVERT ends the trial.

## 5. Guard

Walk each affected validation scenario 3 times on the candidate, then:

```bash
python3 skills/optimize/scripts/analyze.py guard obs/trial-N.csv --margin <m> --seed <seed>
```

It reverts on rule a (a discipline item, or one that held on every
baseline walk, fails two thirds of its walks) or rule b (the paired
scenario difference's lower bound is below minus the margin).

- KEEP: lower the edited files' ceilings in `tests/check-skill-budgets.py`
  to their new size, commit.
- REVERT: `git revert` the trial commit.

Log the trial in the run file's Trials table either way: edit, ΔL,
scenarios, verdict, the reasons printed.

## 6. Stop

Stop at the first of: a round of trials gains under 2% of L; 3 reverts
in a row; the trial budget spent. Name which one fired.

## 7. Test once

Export the baseline revision and the final revision. Walk every test
scenario 3 times per arm in one session window, and every validation
scenario a kept trial affected 3 times on the final revision. Score
blind, then run `analyze.py report` on the test observations, and on
the validation ones against calibration, for the generalization gap. Run `overlap.py <baseline>
HEAD` and put each hit to the reviewer as a question. Record L under
each weights variant the run file names.

The run file's Result section states: Δ with its lower bound, the
calibration's false revert rate, the validation-minus-test gap, and L before and
after. A test lower bound below minus the margin is reported as **not
confirmed**, and your partner decides what merges. The loop never
resumes on test results.

Then `chimera:finishing-a-branch`, which reviews the edits and updates
the process map and changelog if a flow moved.

**Done when** the run file's Result section is filled and the branch is
integrated per your partner's choice.

## Red Flags

| Thought | Reality |
|---|---|
| "One walk held, keep it" | Validation needs its walk count; one walk is the screen. |
| "That item is noise, drop it" | A status changes in calibration or by a recorded ruling, never after it fails. |
| "The test result is close, one more trial" | The test set is read once. Another trial makes it validation. |
| "Let me check what the test scenarios ask" | Reading them makes the test set seen. Stay on train. |
| "Rewrite the whole file, it's cleaner" | Whole-file rewrites lose detail the guard cannot see. One edit per trial. |
