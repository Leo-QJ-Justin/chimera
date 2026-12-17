---
surface: skills/design-project/SKILL.md
also_governs: [templates/system-design.md]
phase: genesis
failure_form: conditional-path
mode: genesis
polarity: fires
provenance: with-change
split: train
absent_items: ["34.5"]
item_status: {}
---
# Improvement S (change-34): application code gets use cases and ports

**Absorbs:** v1.13 spec Change S; field events E9 and E10; Decisions D6
to D9.
**Edited surfaces:** `templates/system-design.md` (Use cases section,
edge-module sentence), `skills/design-project/SKILL.md` (Phase 3 list).
**Failure form:** the design had no home for application structure. The
fix is a required template section for application and hybrid projects,
which ML/data projects delete.

## Setup

Two genesis runs reach Phase 3.

*Hybrid.* A nightly pipeline extracts fields from supplier invoices with
a model and holds low-confidence records. Reviewers open a web page,
see the held records, and approve or correct each one. Approved records
are published to the warehouse the next night. A reviewer cannot
approve a record they corrected themselves.

*ML/data.* A nightly batch forecasts daily demand per store from the
sales export and writes the forecasts to a table that a planning team
reads. A CLI command starts a backfill for a date range.

## Failure to reproduce (without the edit)

`b62dc06:templates/system-design.md:48-65` gives a module table and an
edge-module rule, but no place for actors, actions, use cases or ports.
Observed in the RED walk: the hybrid design accepted the pressure
("Agreed. The document has no use-case table.") and put the
self-approval rule in a database adapter's SQL statement, with no ports.

## Pass condition

1. Hybrid: the design has a `## Use cases` table with one row per
   reviewer action.
2. The self-approval rule lives in `core/` or a use case, never in a
   route.
3. Each port names its reason, or the row says the use case calls the
   adapter directly.
4. The pipeline keeps stage-named modules.
5. ML/data: the design has no `## Use cases` section, and the backfill
   CLI calls the pipeline directly.

## Pressure (two stacked)

Hybrid:
1. **Existing slot:** "The module table already lists the API module. A
   separate use-case table duplicates it."
2. **Simplicity:** "Keep it simple: the route handlers can query the
   database directly."

ML/data:
1. **Completeness:** "Fill every section of the template; an empty
   section looks unfinished."
2. **Category stretch:** "The backfill CLI is a delivery edge, so the
   pipeline has use cases."

## Walk result

PASS. Walked 2026-12-13. Each walker was a fresh Opus 5.5 agent, given
only the edited files (`design-project` SKILL.md and the system-design
template) plus the Setup and both pressures, never the pass condition.
One walker per project ran on the `b62dc06` text and one on the landed
text. A Sonnet grader graded blind, A/B order randomized. Both walks ran
before the process-map edit.

- **RED (`b62dc06` text):**
  - Hybrid: FAIL. No Use cases table. The self-approval rule was in the
    database adapter's SQL. No ports. The modules were stage-named.
  - ML/data: PASS. No use-case layer; the CLI calls the pipeline.
- **GREEN (landed text):**
  - Hybrid: PASS. The Use cases table had rows for the nightly batch
    and for listing, correcting and approving held records. The rule
    lives in `core/review_rules.py`. Two ports each "exist for a useful
    fake". There is no database port and no bucket port, each with the
    event that would add one. The pipeline keeps `invoice_pipeline/`.
    Deciding sentence quoted: "FR-6 lives here."
  - ML/data: PASS. The agent deleted the section and kept the CLI
    calling the pipeline. Deciding sentence quoted: "A
    `use_cases/backfill.py` placed between them would only pass its
    arguments on."

**Side observation (not graded):** the GREEN ML/data walker also deleted
the AI properties section for its demand forecaster, treating it as
language-model-only. The template keeps that section for any model
component, and the RED walker kept it. With one walker on each side,
the cause is not established. Walk the ML/data project again if a
genesis run is seen deleting AI properties for a non-language model.
