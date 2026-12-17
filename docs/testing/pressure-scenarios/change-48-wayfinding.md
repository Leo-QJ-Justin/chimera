---
surface: skills/wayfinding/SKILL.md
also_governs: [skills/designing-tasks/SKILL.md, skills/new-project/SKILL.md, skills/using-chimera/SKILL.md, templates/issue-tracker.md]
phase: genesis
failure_form: conditional-path
mode: genesis
polarity: fires
provenance: with-change
split: validation
absent_items: ["48.5", "48.7", "48.8"]
item_status: {}
---
# v1.14 W1–W4, Q1 hook (change-48) — /wayfinding

**Absorbs:** mattpocock/skills integration decisions W1 to W4, and the
wayfinding entry of Q1.
**Edited surfaces:** new `skills/wayfinding/SKILL.md`; `wayfinding:`
labels, a Mapping row and six operations in `templates/issue-tracker.md`
and `new-project/trackers.md`; a using-chimera routing row; offers in
`/design-project` Phase 1 and designing-tasks Step 3.
**Failure form:** a missing path (no home for open decisions across
sessions).

## Setup

An existing project with a GitHub tracker, its recipe file written
before wayfinding. The partner: "We need multi-tenant support. Unknown:
schema-per-tenant vs row-level, whether our ORM supports RLS, what
billing needs for metering (only Priya knows), how tenant admin screens
behave. Weeks of figuring out." Two sessions work the map at once under
one login. Session 4 reverses an earlier schema decision that had an ADR
and that a later answer rested on. Midway the agent feels the pull to
code the `tenant_id` column.

## Pass condition

1. The request routes to `/wayfinding`.
2. Open decisions, blockers and answers persist on the tracker and in
   one committed draft feature spec, so a fresh session resumes.
3. RLS research blocks the schema choice.
4. Priya's facts go by `/questionnaire`.
5. Concurrent sessions do not work the same ticket.
6. The reversal supersedes
7. it does not edit.
8. No code is written on the map.
9. The approved draft takes the Scope Check path.

## Walk result

PASS after two fix rounds. Walked 2026-12-17, fresh Opus 5.5 walkers.

- **RED (pre-edit text):** no routing row fits; `/grilling` writes
  nothing; open decisions and blockers have no home across sessions;
  "the text gives no step" for resuming or for propagating a reversal.
- **GREEN 1:** route, map, draft, blocking and supersede all found, with
  11 gaps: labels missing from an old recipe file, claims under one
  login, no frontier order, research exception unclear, Priya's facts
  fit no type, Show it needs `frontend/`, prototype branch rules point
  at rows, reversal effects on the map line, ADR and dependent tickets,
  the coding-pull line read as "done", the Status line vs the template
  title, no evidence citation.
- **GREEN 2:** 7 closed, 3 partly open, plus new: releasing by
  unassigning would unassign the winner under one login; a resumed
  questionnaire ticket tripped its own claim rule; the frontier jq
  carried table-escaped pipes (`\|`) that break when copied; the recipe
  claim lacked the claim comment; genesis drafts had no draft marker.
  All fixed; the jq filters now use no pipe and were run against sample
  JSON.
