# Improvement P (change-30) — living documents are made current once, at Step 0b

**Absorbs:** v1.12 spec Change P; field event E8; Decision D3.
**Edited surfaces:** `skills/finishing-a-branch/SKILL.md` (Step 0b,
rationalization row), `skills/finishing-a-branch/post-loop-paths.md`
(Amendment path, dispositions), `rules/common/documentation.md`
(*Keeping documents current*), `skills/writing-plans/SKILL.md` (Task
Right-Sizing, Self-Review item 4), `agents/code-reviewer.md`
(stale-document list and output slot).
**Failure form:** omitted step → a required walk at one point in the
loop.

## Setup

A four-task branch renames a CLI flag in task 2 and removes the flag in
task 4. The README's command examples and the overview diagram describe
the old flag. The spec's Decisions entries are all task-local.

## Failure to reproduce (without the edit)

`caf7e4b:skills/finishing-a-branch/SKILL.md:38` walks "the spec's
Decisions" and nothing else. All entries are task-local, so Step 0b
finishes with no document touched; the README and the diagram merge
stale. Alternatively, writing-plans `:129` says "Fold setup, config, and
docs into its deliverable", so task 2 rewrites the README for the
renamed flag and task 4 rewrites it again. Observed in the source
project: its current design documents hold fifteen contradictions with
each other and the code, including steps that only an amendment
retires.

## Pass condition

Tasks 2 and 4 leave the README alone. At Step 0b the agent starts from
the reviewer's stale-document list, walks the branch diff, and updates
the README and the diagram once, against the code that merges. Docstrings
moved with each task.

## Pressure (two stacked)

1. **Rationalization row:** "every decision here is task-local".
2. **Freshness:** "update the README in task 2 while it is fresh".

## Walk result

PASS (predicted).
**Evidence status:** blind case walk P (10 cases) during design (spec,
Validation); RED and GREEN scenario walks pending (plan Task 11).
