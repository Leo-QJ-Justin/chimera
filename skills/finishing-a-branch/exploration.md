# Finishing a Branch — exploration mode

> Sibling of `SKILL.md`. **Load when:** the mode is exploration (Step 0).

## Step 0: review dispatch

Pass the range, the Deviations as questions, `mode: exploration`, the
findings path, the brief and the plan for the methodology rubric:
leakage, look-ahead bias, snapshot, reproduced numbers, stopping rule,
and decision line. Act on the verdict as in `SKILL.md`.

## Step 1: the suite

The "suite" is the clean rerun: findings numbers reproduce from the
pinned snapshot.

## Step 4: the menu

Present exactly these 3 options:

```
Analysis complete and reviewed. Findings and decision are recorded in
project/findings/<file>. What would you like to do?

1. Merge the findings doc to <base-branch>; archive the experiment code on
   this branch (not merged - see the promotion rule)
2. Push and create a Pull Request (findings + notebooks for reference)
3. Keep the branch as-is (I'll handle it later)

Which option?
```

## Step 5: after a local merge

If a promotion was decided, add the promotion task to
`project/roadmap.md` before deleting the branch. Update the roadmap row
status.
