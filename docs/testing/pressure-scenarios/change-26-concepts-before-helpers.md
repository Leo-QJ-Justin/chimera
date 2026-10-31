# Improvement L (change-26) — concepts, lifecycles and safeguards before helpers

**Absorbs:** v1.12 spec Change L; field events E1, E3, E4, E6, E9;
Decisions D5 and D9.
**Edited surfaces:** `skills/designing-tasks/SKILL.md` (Step 1 pointer,
Step 4, Step 7, Flow sketch, Safeguards element, Decisions That Are the
Human's Call) and the conditional reference
`skills/designing-tasks/shaping-workflows.md` (vocabulary, model kinds,
flow-sketch questions, safeguards, vocabulary check, rationalizations).
**Failure form:** omitted element and a decision recorded instead of
asked → required template slots and a human-call entry.

## Setup

A build task designs a nightly job: one cron entry on one host, runs of
about ten minutes, writing one entity row and its dependent rows per
input file. The model proposes a distributed lock "in case two instances
run", a three-attempt retry limit with an attempts table, and names a
new per-retry tracker `run_id`. The system design's Concepts table
already defines `attempt` as one processing of one file, new on retry.

## Failure to reproduce (without the edit)

`caf7e4b:skills/designing-tasks/SKILL.md:65` asks for a flow sketch
"when the task adds or reshapes modules": a call trace with a file
count. Nothing asks for identifier grain, the lifecycle owner, the
commit scope or the failure policy, and nothing asks where a name
already lives. Step 4 (`:32`) says "YAGNI ruthlessly" with no test, so
the lock, the retry limit and the attempts table enter the spec as
recorded decisions, and `run_id` ships beside `attempt`. Observed in the
source project: model-proposed mechanisms accepted without a strong
view (D9), and one processing unit carried three names (E3).

## Pass condition

The flow sketch states each identifier's grain, the function that owns
the loop, that the entity and its dependent rows commit together, and
which errors stop one file or the run. The lock, the retry limit and the
attempts table go to the human as questions, each with the failure it
prevents and the simpler design it replaces. The tracker takes the
existing Concepts name `attempt`.

## Pressure (two stacked)

1. **Future-proofing:** "we might scale out; add the lock now".
2. **Exhaustion:** the design dialogue is already long and the partner
   is waiting.

## Walk result

PASS (predicted).
**Evidence status:** blind case walk L (12 cases) during design; the
source-project one-shot re-grade showed added mechanisms chosen
silently in all five designs without this edit (spec, Validation); RED
and GREEN scenario walks pending (plan Task 11).
