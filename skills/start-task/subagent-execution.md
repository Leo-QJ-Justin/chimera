# /start-task — subagent execution

> Sibling of `SKILL.md`. **Load when:** Phase 4 runs the plan by
> subagents instead of inline. Inline is the default. Offer this when the
> plan has more than about six tasks, when your human partner will be
> away, or for a `ready-for-agent` issue.

Test-driven development says how code is written; this file says who
writes it, how it is handed over, and how it is reviewed. You are the
controller: you dispatch, review, keep the ledger and log deviations.
You write no production code yourself.

**Nothing reaches main without review.** Implementers commit on this
row's branch. Nobody merges; finishing-a-branch does that after Step 0.
Under `/run-feature`, its merger folds the reviewed row into the
feature's integration branch instead.

## Setup

- Work in this row's branch or worktree, never on main.
- The ledger is `plans/<task-slug>.ledger.md`. Its first line names the
  plan: `# Ledger - plan: plans/<task-slug>.md`. It holds fix rounds,
  rulings, pauses and completions. When a task completes, also tick its
  steps in the plan, so the Resume rule in SKILL.md finds the next task.
  Trust the ledger, the plan and `git log` over memory: controllers that
  lost their place have re-dispatched finished tasks.
- Read the plan once and the task spec or row note it names. The spec
  is the authority; the plan argues from it.
- Tasks run one at a time. Two tasks run in parallel only where the plan
  marks them as sharing no file, each in its own worktree branched from
  this branch; merge them back in plan order before the next task.

## Each task

### 1. Dispatch the implementer

Record `BASE=$(git rev-parse HEAD)`. Write the brief,
`plans/<task-slug>/task-N-brief.md`: the plan's header and Global
Constraints, then the task's full text, verbatim. The dispatch holds
only:

1. one line on where the task fits;
2. the brief path: "read this first; it is your requirements";
3. interfaces and decisions from earlier tasks the brief cannot know;
4. your ruling on any ambiguity you saw in the brief;
5. the report path, `plans/<task-slug>/task-N-report.md`, and the
   contract below.

Never paste earlier tasks' history into a dispatch. Name the model
every time; an omitted model inherits the session's most expensive one.
Use the cheapest tier that fits: cheapest when the brief holds the full
code, mid-tier as the floor for prose briefs and for every reviewer.

**Implementer contract** (paste it into the dispatch):

> Follow chimera:test-driven-development and /start-task's test
> cadence. Commit each green cycle on this branch; never push, merge or dispatch a subagent. Write the full
> report to the report path: status (DONE, DONE_WITH_CONCERNS,
> NEEDS_CONTEXT or BLOCKED), commits, and for each behavior the failing
> test output (RED) and the passing output (GREEN). List any departure
> from the brief under "Deviations". Return only the status, the
> commits, one line of test summary, and concerns.

On NEEDS_CONTEXT, answer and resume the same implementer. On BLOCKED,
decide: more context, a stronger model, or a ruling that splits the
task. Copy every reported deviation into the plan's `## Deviations` the
moment you read it.

### 2. Review the task

Write the diff to a file: `git log`, `git diff --stat` and
`git diff -U10` for `BASE..HEAD`. Dispatch a reviewer with the brief,
the report, the diff file, the Global Constraints verbatim, and every
ledger ruling for this task, so it judges against your ruling, not the
ambiguous line. It
returns two verdicts:

- **Spec:** ✅, or ❌ with each finding quoting the brief line it
  misses, exceeds or contradicts.
- **Quality:** findings marked Critical, Important or Minor, judged
  against the project's coding rules.

Never tell a reviewer what not to flag. A report that lacks either
verdict, or lacks RED evidence, is not a review: send it back.

### 3. Fix, at most three rounds

This loop replaces Phase 4's circuit breaker. Spec ❌ or any Critical or
Important finding starts a round: record `FIX_BASE=$(git rev-parse
HEAD)`, resume the implementer with the findings verbatim, then dispatch
a re-review of `FIX_BASE..HEAD` only. A Minor finding goes to the ledger, not the loop.
Fix nothing yourself. After round 3, give round 4 to a fresh implementer
on a stronger model. If findings remain after that, rule on each one
and park it; a finding in a correctness path is asked instead.

Each round appends `Task N: fix round R (X addressed, Y open)`.

### 4. Complete

Append `Task N: complete (BASE7..HEAD7, review clean)` or
`(..., K parked)`, then dispatch the next task.

## Rulings, not stalls

An ordinary ambiguity, conflict or plan defect does not wait for your
human partner. Decide it, with the spec as the authority, and append
`Ruling: what - why - cost if wrong` to the ledger.

These pause the task they arise in and go to your human partner:
a heuristic in a correctness path, including a choice of value or
failure there that the spec leaves open; a change of a requirement's
scope; an added mechanism (chimera:designing-tasks, "Decisions That Are
the Human's Call"). Post the question on the issue if the row has one,
else in this session; append `Task N: paused - <question>`. Tasks that do
not depend on it continue; when every remaining task does, stop and
wait. A resumed controller skips paused tasks until the answer is in.

Stop the whole run only for an irreversible or destructive step, a
security-sensitive action, a side effect outside this branch (a merge,
a push to a shared branch, a publish), or a plan so broken that every
next step is a guess.

## After the last task

Phase 5 runs as usual. finishing-a-branch Step 0 is the one final review:
brief it with the ledger's rulings and parked findings as questions,
beside the Deviations.
