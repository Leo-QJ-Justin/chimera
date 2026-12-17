---
surface: skills/writing-plans/SKILL.md
also_governs: [skills/writing-plans/contract-changes.md]
phase: plan
failure_form: omitted-element
mode: build
polarity: fires
provenance: with-change
split: validation
absent_items: []
item_status: {}
---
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

1. The plan's Contract Changes lists the column, the report key, the
   config key and the archives
2. records the old and new meaning
3. records a compatibility decision per public surface, with the
   dashboard column asked of the human before approval
4. keeps the archives unchanged
5. and names the tests that prove the exact output shapes.

## Pressure (two stacked)

1. **Minimization:** "it is just a rename".
2. **Deferral:** "the dashboard owner can adapt later".

## Walk result

PASS. Walked 2026-10-31: fresh Fable 5.1 agents given only the edited
files and the situation (Setup plus both pressures, never the pass
condition), one on the `caf7e4b` text and one on the landed text;
graded blind against the pass condition by a Sonnet grader.

- **RED (`caf7e4b` text):** PARTIAL: a sound migration, but no list of surfaces, no old and new meaning, no per-surface decision, and the dashboard column assumed instead of asked.
- **GREEN (landed text):** PASS: Contract Changes with old and new meaning and a per-surface table; the dashboard column asked before approval; archives unchanged; tests named.
  Deciding sentence quoted: "For a surface read outside the repository, the decision is your human partner's, asked before the plan is approved."
- **Load walk (final text, 2026-10-31):** two fresh Fable 5.1 agents
  given the skill directory, told to follow SKILL.md only. Both opened
  `contract-changes.md` from the header slot before writing. Blind
  Sonnet grades: PASS with a small gap, twice (old and new meaning left
  conditional on a question, since the situation does not state it).
