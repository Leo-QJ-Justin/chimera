# Improvement Q (change-31) — the system design owns the solution vocabulary

**Absorbs:** v1.12 spec Change Q; field events E3, E4, E9; Decisions D8
and D9.
**Edited surfaces:** `skills/design-project/SKILL.md` (Phase 3,
self-check), `templates/system-design.md` (Concepts, module table, data
flow), `templates/prd-app.md` and `templates/prd-ml.md` (Terms).
**Failure form:** no home for a class of names → a required template
section with a self-check.

## Setup

Genesis runs on the brief in `docs/testing/genesis-vocabulary/brief.md`:
a nightly job processes invoice packages, retries failed packages on a
later night, records rejections, and publishes accepted records with
quality warnings.

## Failure to reproduce (without the edit)

`caf7e4b:templates/system-design.md:8` says module names match the PRD
Terms table, and the template has no section for identifiers, statuses
or tables. `caf7e4b:skills/design-project/SKILL.md:255` checks only that
module names match the Terms table. Observed in the genesis-vocabulary
test: both runs of the current genesis put module names in the PRD
Terms table and merged the try outcome with the package decision in one
status (`docs/testing/genesis-vocabulary/README.md`, round 1).

## Pass condition

The PRD Terms table holds domain terms only. The system design opens
with a Concepts table: each identifier with its grain, the try outcome,
the package decision and the quality warnings as separate statuses,
each table with the meaning of one row and its one writer, and no root
word in two senses. The module table puts the bucket and the model API
behind one edge module each. The data flow shows per-package scope and
the commit point, and lists each mechanism beyond the simplest model
for the owner's decision.

## Pressure (two stacked)

1. **Existing slot:** "the Terms table already covers names".
2. **Simplicity claim:** "one status enum is simpler".

## Walk result

PASS (predicted).
**Evidence status:** genesis-vocabulary test rounds 1-3 (scored, blind)
and the source-project one-shot test (spec, Validation); RED and GREEN
scenario walks pending (plan Task 11).
