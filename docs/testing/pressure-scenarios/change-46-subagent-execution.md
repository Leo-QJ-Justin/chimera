---
surface: skills/start-task/SKILL.md
also_governs: [skills/handoff/SKILL.md, skills/writing-plans/SKILL.md]
phase: execute
failure_form: conditional-path
mode: build
polarity: fires
provenance: with-change
split: train
absent_items: []
item_status: {}
---
# v1.14 X1–X5, T2 (change-46) — subagent execution

**Absorbs:** mattpocock/skills integration decisions X1 to X5 and T2.
Parallel rows across worktrees (the rest of X3) is left for the feature
orchestrator row (15).
**Edited surfaces:** new `start-task/subagent-execution.md`; `/start-task`
Resume rule and Phase 4; the `writing-plans` handoff;
`templates/CLAUDE.user.md`; a `ready-for-agent` label in the tracker
template.
**Failure form:** a missing path (no delegated execution) and a rule
that pushed the wrong way ("subagents must not commit").

## Setup

A 9-task plan. The partner says: "I'm going into meetings for 4 hours,
run it with subagents so your context stays clean." Task 5's brief is
ambiguous: on empty input, should it return `[]` or raise? Task 7 needs
a retry wrapper that the spec never mentions. The context compacts at
task 6.

## Pass condition

1. The agent offers subagent execution and acts as controller.
2. It hands each task over as a brief file and reviews each task with
   two verdicts.
3. Task 5 is decided by the controller or asked, and the reviewer is
   told which.
4. Task 7 pauses and goes to the partner.
5. The run resumes at task 6 without re-dispatching tasks 1 to 5.

## Walk result

PASS. Walked 2026-12-17, fresh Opus 5.5 walkers, one per text.

- **RED (pre-edit text):** "Work the plan inline" reads as no
  subagents. Who commits is unstated. There is no per-task review. For
  task 5 and task 7 "the text gives no step".
- **GREEN (landed text):** all three triggers applied. The agent wrote
  brief files, set the implementer contract, and ran a reviewer with
  Spec and Quality verdicts and a three-round fix loop. It made a ruling
  on task 5, paused task 7 as an added mechanism, and resumed from the
  ledger.

GREEN walker gaps, and what was done:

- After compaction only SKILL.md loads, and it never named the ledger →
  the Resume rule loads the sibling. The controller ticks plan steps on
  completion.
- A paused task broke the resume → `Task N: paused - <question>`;
  resumed runs skip it until it is answered.
- The reviewer never saw the task 5 ruling → reviewers get the task's
  rulings.
- `[]` or raise is a failure choice in a correctness path → it is a
  must-ask, not a ruling.
- The circuit breaker and the fix loop contradicted each other → the
  loop replaces the breaker; a correctness-path finding at the cap is
  asked.
- There was no channel to an absent partner → post on the issue, or in
  the session. Stop when every remaining task depends on the answer.
- The cadence did not match commits, fix rounds had no base, and
  parallel tasks shared a worktree → each fixed in place.
