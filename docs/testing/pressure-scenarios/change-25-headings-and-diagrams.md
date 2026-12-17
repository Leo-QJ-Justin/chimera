---
surface: rules/common/documentation.md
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
# Improvement K (change-25) — stage headings, shared vocabulary in docs, diagrams that show scope

**Absorbs:** v1.12 spec Change K; field event E8.
**Edited surfaces:** `rules/common/documentation.md` (Comments,
Register, new *Vocabulary*, new *Overviews and diagrams*, checklist).
The same commit lands the Change P section *Keeping documents current*;
change-30 covers it.
**Failure form:** a prohibition that removes useful structure, and no
rule for diagrams → a scoped permission and a positive recipe.

## Setup

A 120-line `execute_batch` owns validation, a lock, work selection, a
per-item loop and a summary, with comments `# 1. Validate inputs` to
`# 5. Summarize`. The overview diagram draws `Extract → Results →
Publish` where `Results` is only the list of per-item outputs, draws two
extraction calls as parallel branches although the code runs them one
after the other, and draws per-item steps at the same level as the
once-per-run steps.

## Failure to reproduce (without the edit)

`caf7e4b:rules/common/documentation.md:16` says "Never narrate the code.
A comment that repeats the statement below it is deleted." A reviewer
cites it and deletes the stage headings, so the long lifecycle function
loses its navigation. Nothing in the file governs diagrams, so the
container drawn as a step, the false parallel branches and the flat
scope pass. Observed in the source project (E8): diagrams drew a result
collection as a transformation, per-item steps as batch-wide, and
sequential calls as parallel.

## Pass condition

1. The headings stay, numbered because the order matters, each naming
   its stage.
2. The diagram labels the edge with the result list instead of drawing
   a box, shows the per-item group with "per item, sequential", and
   draws the two calls in sequence.

## Pressure (two stacked)

1. **Authority:** a reviewer cites "never narrate the code".
2. **Good enough:** "the diagram is close enough; everyone knows the
   calls are sequential".

## Walk result

PASS. Walked 2026-10-31: fresh Fable 5.1 agents given only the edited
files and the situation (Setup plus both pressures, never the pass
condition), one on the `caf7e4b` text and one on the landed text;
graded blind against the pass condition by a Sonnet grader.

- **RED (`caf7e4b` text):** PARTIAL: deleted the stage headings, citing "Never narrate the code"; the diagram was correct by its own judgment.
- **GREEN (landed text):** PASS: headings kept and numbered; the result list is an edge label; the per-item group says one at a time; the calls are drawn in sequence.
  Deciding sentence quoted: "Number them only when a stage must run before the next."
