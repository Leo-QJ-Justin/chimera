# Run file

Load when writing the run file at /optimize step 1. Copy the block to
`docs/testing/optimizer-runs/YYYY-MM-DD-<slug>.md` and fill every field;
a field left blank is a question for your partner, not a default.

## Objectives

| Objective | Lower is better? | Measured by | Guarded by |
|---|---|---|---|
| `words` | yes | L from `objective.py` and a weights file: one line per file, weight = share of tasks that load it | validation pass rate, non-inferior within the margin |
| `pass-rate` | no | mean scenario score on validation, from `analyze.py report` | the same score on train must not fall; test read once |

A new objective adds a row here and the script that measures it; it
needs a measure with no walker in it, or a walk-based measure on a
split the guard does not use.

## Template

```markdown
# Optimize run: <slug>

Branch: optimize/<slug>   Baseline revision: <sha>   Seed: <int>

## Pre-registration (approved <date>)

- Objective: words | pass-rate
- Weights: docs/testing/optimizer-runs/<weights file>; sensitivity
  variants: <e.g. siblings 0.1 and 0.4>
- Files in scope: <paths>; out of scope: <paths>
- Operators: move, merge, delete, reword
- Walks per arm: train screen 1, validation 3, test 3
- Margin: <0.05 unless argued>
- Stop: round gain under 2% of L; 3 reverts in a row; <N> trials
- Walker and scorer model: <model id>
- Split: from scenario front matter, `manifest.py composition` pasted
  below

## Calibration

- Walks: validation 3 each, train 1 each, on <sha>
- Items ruled at calibration: <id: status, by whom>
- Flaky: <ids with rates>
- Estimated false revert rate: <x>; detection rate at the margin: <y>

## Trials

| # | Operator | File | ΔL | Scenarios walked | Verdict | Reasons |
|---|---|---|---|---|---|---|

## Rubric notes

<scored items you would score differently, per trial>

## Result

| | L | L (variants) | Test Δ | Lower bound | False revert rate | Val − test gap |
|---|---|---|---|---|---|---|

- Stop rule that fired: <which>
- Overlap hits and the reviewer's answer: <list or none>
- Verdict: confirmed | not confirmed
```
