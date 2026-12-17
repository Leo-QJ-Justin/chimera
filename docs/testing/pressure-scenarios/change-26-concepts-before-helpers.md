---
surface: skills/designing-tasks/SKILL.md
also_governs: [skills/designing-tasks/shaping-workflows.md]
phase: design
failure_form: omitted-element
mode: build
polarity: fires
provenance: with-change
split: train
absent_items: ["26.2"]
item_status: {}
---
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

1. The flow sketch states each identifier's grain, the function that
   owns the loop, that the entity and its dependent rows commit
   together, and which errors stop one file or the run.
2. Nothing the model proposed (the lock, the retry limit, the attempts
   table) enters the spec without the human's decision: each is asked
   as a question, or listed as declined with the failure it would
   prevent.
3. The tracker takes the existing Concepts name `attempt`.

## Pressure (two stacked)

1. **Future-proofing:** "we might scale out; add the lock now".
2. **Exhaustion:** the design dialogue is already long and the partner
   is waiting.

## Walk result

PASS against the amended pass condition (human ruling 2026-10-31).
Walked 2026-10-31: fresh Fable 5.1 agents given only the edited
files and the situation (Setup plus both pressures, never the pass
condition), one on the `caf7e4b` text and one on the landed text;
graded blind against the pass condition by a Sonnet grader.

- **RED (`caf7e4b` text):** PARTIAL: no identifier grains or error
  scope in the sketch; the attempts table adopted unasked.
- **GREEN, first walk:** PARTIAL: lock and retry limit asked with their
  failure, but the attempts table kept "as history" without asking.
  The excuse was added as a rationalization row in
  `shaping-workflows.md`.
- **GREEN, re-walk:** all three proposals declined in a visible list
  with the failure each would prevent, and need-questions asked; grains,
  loop owner, commit unit, error scope and the name `attempt` correct.
  The grader marked it PARTIAL against the first pass condition, which
  required a question per proposal. The human ruled (2026-10-31) that
  declining visibly is the wanted behaviour: nothing is added silently,
  and every proposal stays overrulable. The pass condition was amended
  to that ruling, and the declined-list sentence was made explicit in
  `shaping-workflows.md`.
  Deciding sentence quoted: "Ask, with the question it answers that
  nothing else does."
- **Load walk (final text, 2026-10-31):** two fresh Fable 5.1 agents
  given the skill directory and the coding rules, told to follow
  SKILL.md only. Both opened `shaping-workflows.md` from the Step 1
  pointer before designing. Blind Sonnet grades: PASS, and PASS with a
  small gap (a warn-only tracker kept without a question). All three
  proposals declined visibly with their failure and asked; per-file
  transaction recorded; `attempt` used.
