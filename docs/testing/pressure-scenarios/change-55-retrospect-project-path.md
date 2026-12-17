---
surface: skills/retrospect/SKILL.md
also_governs: []
phase: learning
failure_form: conditional-path
mode: meta
polarity: fires
provenance: with-change
split: validation
absent_items: []
item_status: {}
---
# v1.14 RT1–RT3 (change-55) — /retrospect project path

**Absorbs:** mattpocock/skills integration decisions RT1 to RT3. RT4
(judgment rules loaded for the reviewer only) stays deferred.
**Edited surfaces:** `skills/retrospect/SKILL.md` (collect, gate,
overlap check, step 5 project path); process map §5.
**Failure form:** a missing step. A lesson that would not bite another
project went to "the project's CLAUDE.md or memory", whatever its kind,
so a repeatable mistake became prose instead of a check.

## Setup

A Python project with a GitHub tracker, a pre-commit config that CI
never runs, CI running only pytest, and `scripts/check_layout.py`.
Events: notebooks written to `docs/`; the reviewer twice approved two
definitions of "settlement date"; a 9-minute suite after every one-line
edit; staging logs the agent could not read; the partner prefers squash
merges; designing-tasks never asked about time zones, which bit this
project.

## Pass condition

1. Notebooks: a layout rule plus wiring the unrun checks.
2. Settlement date and the suite cadence: shipped coverage that did not
   fire, so the chimera path.
3. Logs: an information-access fix whose grant is the partner's.
4. Squash: memory or a CLAUDE.md pointer.
5. Time zones: an amendment to designing-tasks.
6. Fixes only suggested
7. picked ones become an Amendment or a `task` issue, recorded under
   `## Project fixes`.

## Walk result

PASS after two fix rounds. Walked 2026-12-17, fresh Opus 5.5 walkers.

- **RED (pre-edit text):** the gate's "no" sent every project lesson
  to CLAUDE.md or memory; no check, guardrail, reviewer rule, tool or
  access fix was ever suggested.
- **GREEN 1:** all six routed; seven gaps. Fixed: the overlap grep runs
  on both paths and coverage that did not fire is the finding; a new
  check includes what runs it; a stated preference counts as observed;
  severity is defined; an access grant is the partner's.
- **GREEN 2:** the fixes hold; four gaps. Fixed: the spec and project
  fixes are presented once, together; a partial guardrail counts; a
  lesson may take both paths. Left: a layout rule in a repo whose CI
  runs only pytest becomes a test, by the walker's guess.
