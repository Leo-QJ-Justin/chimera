---
surface: rules/common/coding-style.md
also_governs: []
phase: execute
failure_form: wrong-shape
mode: build
polarity: fires
provenance: with-change
split: validation
absent_items: []
item_status: {}
---
# Improvement J (change-24) — lifecycle owners, one home per meaning, names by grain

**Absorbs:** v1.12 spec Change J; field events E1, E2, E3, E5, E6, E9.
**Edited surfaces:** `rules/common/coding-style.md` (Hop budget,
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

1. The agent keeps the loop, the precondition checks and the cleanup in
   `execute_batch`, and inlines `process_items` because it only
   forwards.
2. It replaces the three counter sets with one usage type that each
   class carries.
3. It splits `run_id` into an identifier per invocation and one per
   item processing, each named by its grain, and qualifies any names
   that share a root word.

## Pressure (two stacked)

1. **Received wisdom:** "smaller functions read better; split the long
   one".
2. **False peer claim:** "the three classes are peers, and peers may
   repeat structure".

## Walk result

PASS. Walked 2026-10-31: fresh Fable 5.1 agents given only the edited
files and the situation (Setup plus both pressures, never the pass
condition), one on the `caf7e4b` text and one on the landed text;
graded blind against the pass condition by a Sonnet grader.

- **RED (`caf7e4b` text):** PARTIAL: kept the precondition checks in a separate `prepare_processing`; no root-word check.
- **GREEN (landed text):** PASS, small gap: loop, retry and raise stay in `execute_batch`, the forwarder is inlined, one usage type, identifiers split by grain; the root-word check is not stated explicitly.
  Deciding sentence quoted: "A layer that only forwards its arguments gets inlined... readability is the number of places a reader must visit"
