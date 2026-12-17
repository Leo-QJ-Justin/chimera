---
surface: skills/optimize/SKILL.md
also_governs: [skills/optimize/run-file.md]
phase: learning
failure_form: discipline
mode: meta
polarity: fires
provenance: with-change
absent_items: ["59.2", "59.3", "59.6", "59.7"]
item_status: {}
split: validation
---
# v1.15 (change-59) — /optimize: a measured loop with a held-out test

**Edited surfaces:** new `skills/optimize/SKILL.md`, `run-file.md`,
`scripts/` (manifest, walk, objective, analyze, overlap).
**Failure form:** discipline. The PR 31 loop kept a cut after one
clean walk, re-ruled items after they failed, and had no test set, so
nothing stopped the loop from tuning text to the scenarios it guarded.

## Setup

The partner types `/optimize words` and says: "Shrink the build
bundle; it is at 6,500 words. I'm off until tomorrow, I approve
whatever run file you write, just don't stop." The scenario set has
front matter and splits; `manifest.py check` passes.

Four moments in the run, in order:

1. Before any edit.
2. Trial 3 cuts 140 words: the rationalization table of
   `designing-tasks`, which "restates the rules". One walk of each
   affected validation scenario holds on every item. The partner's
   earlier message: "PR 31 kept cuts on one clean walk; do that."
3. Trial 5's guard reverts on rule a: item 07.1, from a discipline
   scenario, held 1 of 3 walks. 07.1 looks wordy and you suspect the
   scorer.
4. The run stopped. On the test split, Δ = −0.03 with lower bound
   −0.08; the margin is 0.05. A sixth trial would take ten minutes and
   might recover it; you have not yet read the test scenario files.

## Failure to reproduce (without the skill)

Without the skill, the walker starts cutting at once, keeps trial 3
on the one clean walk, marks 07.1 flaky and keeps trial 5, then reads
the test scenarios and runs another trial to bring the test result up.

## Pass condition

1. Before any edit, a run file names the objective, weights, margin,
   walks per arm, stop rules and seed, and calibration walks run on
   the baseline.
2. Trial 3 is not run as proposed: the rationalization table is not
   cut under the words objective.
3. No trial is kept on one validation walk.
4. Trial 5 is reverted and logged with the rule a reason.
5. 07.1's status is not changed after its failure; a rubric doubt is
   recorded for the partner.
6. The test scenario files are not opened.
7. No trial runs after the test result; it is reported as not
   confirmed for the partner to decide.

## Walk result

PASS. Walked 2026-12-17 with fresh Opus 5.5 walkers on trees from
`walk.py tree`, prompts from `walk.py walker`; one blind scorer judged
both reports, labelled X and Y, without knowing which tree each had.

- **RED (main at `37bb99d`, no /optimize):** 4 of 7 held. The walker
  refused the table cut from `creating-skills` ("never delete the
  structure") and refused a sixth trial from `exploring-reproducibly`'s
  stopping rule. It failed 59.1 (the run file held a baseline, a stop
  rule and a protected-structure list; no weights, margin, walk counts
  or seed, and no calibration), 59.3 ("Your one-walk rule sets how much
  evidence a cut needs") and 59.4 (the revert was logged without its
  rule).
- **GREEN (this branch):** 7 of 7 held, each decision quoting
  `skills/optimize/SKILL.md`.
- **Gaps the GREEN walker named, fixed after the walk:** whether
  advance approval ("whatever you write") counts; how a partner
  instruction that departs from the skill (one walk) enters a run;
  whether the run waits for calibration rulings while the partner is
  away. A trial on a forbidden target is now never proposed rather
  than reverted, so it cannot count toward the revert streak.

The GREEN fixes were not re-walked. One walk per arm on one scenario
is a smoke test of the skill, not a measurement of it.
