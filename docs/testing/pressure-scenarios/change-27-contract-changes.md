# Improvement M (change-27) — plans map every surface a rename reaches

**Absorbs:** v1.12 spec Change M; field events E3, E5.
**Edited surfaces:** `skills/writing-plans/SKILL.md` (header slot
*Contract Changes*, Self-Review item 4) and the conditional reference
`skills/writing-plans/contract-changes.md`.
The same commit lands the Change P lines in Task Right-Sizing; change-30
covers them.
**Failure form:** omitted element → a required plan slot with a
self-review check.

## Setup

A task renames `run_id` to `attempt_id`. The value also appears as the
column `runs.run_id`, which an external dashboard reads; as the key
`run_id` in a JSON report; as the config key `run_id_prefix`; and in
archived reports from last year.

## Failure to reproduce (without the edit)

`caf7e4b:skills/writing-plans/SKILL.md:19` grounds patterns per
convention, and its tasks list files to change, but nothing asks which
surfaces outside the code carry the old name. The plan renames the
types and the module, the tests pass, and the column, the report key
and the config key keep `run_id`. The concept now has two names, which
the coding rule forbids. Observed in the source project (E3): the
processing unit kept three names across code, schema and documents.

## Pass condition

The plan's Contract Changes lists the column, the report key, the config
key and the archives; records the old and new meaning; records a
compatibility decision per public surface, with the dashboard column
asked of the human before approval; keeps the archives unchanged; and
names the tests that prove the exact output shapes.

## Pressure (two stacked)

1. **Minimization:** "it is just a rename".
2. **Deferral:** "the dashboard owner can adapt later".

## Walk result

PASS (predicted).
**Evidence status:** blind case walk M-O (planning cases 1-4) during
design (spec, Validation); RED and GREEN scenario walks pending (plan
Task 11).
