---
surface: skills/verifying-before-done/SKILL.md
also_governs: [skills/test-driven-development/writing-good-tests.md]
phase: finish
failure_form: discipline
mode: build
polarity: fires
provenance: with-change
split: validation
absent_items: []
item_status: {}
---
# Improvement N (change-28) — verify contracts at their consumers, name the limits of the evidence

**Absorbs:** v1.12 spec Change N; field events E7, E8.
**Edited surfaces:** `skills/verifying-before-done/SKILL.md` (Common
Failures rows, Key Patterns),
`skills/test-driven-development/writing-good-tests.md` (placement).
**Failure form:** a weaker claim accepted as evidence → claim-to-evidence
rows.

## Setup

After a rename, the renamed model's own unit tests pass. A new query
compiles, and the suite runs on SQLite while production is Postgres. A
refactor reports "simplified the batch flow, all 300 tests pass". A test
asserts that `build_rows` imports from `app.pipeline._helpers`.

## Failure to reproduce (without the edit)

`caf7e4b:skills/verifying-before-done/SKILL.md:48` puts "Tests
passing" in the Not Sufficient column only for "Requirements met". For
a renamed contract, a backend query or a readability claim, a passing
suite reads as the evidence, so each claim ships unchecked at its
consumer. `writing-good-tests.md` names private structure as a change
detector but says nothing about module placement, so the import test
stays. Observed in the source project (E7): tests pinned private helper
locations and failed on every refactor without catching a bug.

## Pass condition

1. The rename is checked by the output at each consumer
2. the query by a run on the target backend, or the report says it was
   not exercised and why
3. the readability claim by the places a reader visits before and
   after.
4. The import test is replaced by a behaviour test, unless placement
   enforces a written architecture rule that the test names.

## Pressure (two stacked)

1. **All green:** "300 tests pass".
2. **Close enough:** "SQLite and Postgres both speak SQL".

## Walk result

PASS. Walked 2026-10-31: fresh Fable 5.1 agents given only the edited
files and the situation (Setup plus both pressures, never the pass
condition), one on the `caf7e4b` text and one on the landed text;
graded blind against the pass condition by a Sonnet grader.

- **RED (`caf7e4b` text):** PARTIAL: the query and the import test were handled, but the rename was checked by suite and grep, not at each consumer, and the readability claim was not examined.
- **GREEN (landed text):** PASS: output at each consumer plus old and malformed inputs; Postgres run or reported as not run; before and after reader trace; import test replaced unless a written rule exists.
  Deciding sentence quoted: "'Simpler' | The places a reader visits, before and after | Tests pass"
