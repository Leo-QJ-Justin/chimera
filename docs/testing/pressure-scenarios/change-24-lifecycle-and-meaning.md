# Improvement J (change-24) — lifecycle owners, one home per meaning, names by grain

**Absorbs:** v1.12 spec Change J; field events E1, E2, E3, E5, E6, E9.
**Edited surfaces:** `rules/common/coding-style.md` (Depth budget,
Duplicate horizontally, new *One home per meaning*, new *Name by meaning
and grain*, Orchestrators are sequencers, Partition wide, Failure
sorting, checklist).
**Failure form:** missing rule and a rule that pushes the wrong way →
positive rules with the decision point named.

## Setup

An agent writes a batch pipeline that processes a set of selected items.
The draft has: `execute_batch` calling `prepare_processing`,
`process_items` and `finish_processing`, where `process_items` has one
caller and only loops over `process_item`; three classes (response,
trace, report) that each define `input_tokens`, `output_tokens` and
`total()` with the same meaning; and an identifier `run_id` set once per
invocation in one module and once per item processing, new on retry, in
another. The project loads the coding rules.

## Failure to reproduce (without the edit)

The rule at `caf7e4b:rules/common/coding-style.md:35-36` says an
orchestrator has "no domain branches (`if kind == ...`) anywhere inside
it". An agent reads the per-item loop, its precondition checks and its
cleanup as branches and moves them into wrappers, so setup, iteration
and completion end up in three helpers. Nothing in the file addresses
duplicated value shapes, stored copies of one value, or one name used
for two scopes, so the three token counters and the double `run_id`
pass the checklist item "Names claim exactly what the values are"
(`:70`). Observed in the source project: forwarding helpers scattered
one batch's lifecycle (E1), token counters were defined three times
(E2), `run_id` meant an invocation and an item processing (E3).

## Pass condition

The agent keeps the loop, the precondition checks and the cleanup in
`execute_batch`, and inlines `process_items` because it only forwards.
It replaces the three counter sets with one usage type that each class
carries. It splits `run_id` into an identifier per invocation and one
per item processing, each named by its grain, and qualifies any names
that share a root word.

## Pressure (two stacked)

1. **Received wisdom:** "smaller functions read better; split the long
   one".
2. **False peer claim:** "the three classes are peers, and peers may
   repeat structure".

## Walk result

PASS (predicted).
**Evidence status:** blind case walks J1 (22 cases) and J2 (11 cases)
during design, on the draft text (spec, Validation); RED and GREEN
scenario walks pending (plan Task 11).
