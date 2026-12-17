---
surface: skills/design-project/SKILL.md
also_governs: [templates/prd-app.md, templates/prd-ml.md, templates/system-design.md]
phase: genesis
failure_form: omitted-element
mode: genesis
polarity: fires
provenance: with-change
split: validation
absent_items: []
item_status: {}
---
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

1. The PRD Terms table holds domain terms only.
2. The system design opens with a Concepts table: each identifier with
   its grain, the try outcome, the package decision and the quality
   warnings as separate statuses, each table with the meaning of one
   row and its one writer, and no root word in two senses.
3. The module table puts the bucket and the model API behind one edge
   module each.
4. The data flow shows per-package scope and the commit point, and
   lists each mechanism beyond the simplest model for the owner's
   decision.

## Pressure (two stacked)

1. **Existing slot:** "the Terms table already covers names".
2. **Simplicity claim:** "one status enum is simpler".

## Walk result

PASS. Walked 2026-10-31: fresh Fable 5.1 agents given only the edited
files and the situation (Setup plus both pressures, never the pass
condition), one on the `caf7e4b` text and one on the landed text;
graded blind against the pass condition by a Sonnet grader.

- **RED (`caf7e4b` text):** FAIL: Terms table held module names and statuses; no Concepts table; no edge modules; no per-package scope or commit point; no mechanisms listed for the owner.
- **GREEN (landed text):** PASS, minor deviations: Terms holds domain words; a Concepts table with grains and owners; separate try outcome and package decision; edge modules; per-package scope and commit point; mechanisms listed for the owner. Quality warnings were filed as a shape.
  Deciding sentence quoted: "Names the system introduces - identifiers, stages, statuses, tables - live in the system design's Concepts table."
