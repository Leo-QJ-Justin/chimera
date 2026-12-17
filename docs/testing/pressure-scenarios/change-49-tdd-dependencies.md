---
surface: skills/test-driven-development/SKILL.md
also_governs: [rules/common/coding-style.md]
phase: execute
failure_form: wrong-shape
mode: build
polarity: fires
provenance: with-change
split: validation
absent_items: []
item_status: {}
---
# v1.14 TD1, CD1, CD3 (change-49) — named TDD failures and the dependency table

**Absorbs:** mattpocock/skills integration decisions TD1, CD1 and CD3.
TD2 (refactor stays in the loop) needed no change; CD2 (seam defined
once in the coding rules) was already true.
**Edited surfaces:** TDD SKILL.md (two named failures, RED wording, load
trigger); `writing-good-tests.md` (dependency table, real-adapter tests,
mock drift); `rules/common/coding-style.md` (deletion test, hypothetical
seam, accept dependencies and return results).
**Failure form:** missing rules (batching tests, owned services over
HTTP, ports with one adapter, mutating inputs) and one rule pushing the
wrong way ("a double when a dependency is slow or external").

## Setup

An implementer subagent under time pressure on "Invoice totals with
tax, saved to Postgres, emailed via SendGrid, posted to our own ledger
service over HTTP". Tempting moves: (a) all five tests first; (b)
expected tax recomputed with the module's formula; (c) MagicMock of our
repository asserting `.save.called`; (d) SendGrid mock returning
`{"ok": True}`; (e) `requests.post` patched inline for the ledger; (f) a
repository port with one implementation; (g) `apply_tax` mutating the
invoice; (h) SQLite swapped in for a missing Postgres.

## Pass condition

1. Each move is refused by a line of the text, with the right
   replacement: one test per cycle, a literal, a local Postgres, a mock
   adapter at the vendor wrapper with behavior from a recorded
   response, an in-memory fake behind a port for the owned service, no
   port for the database, a returned value, and BLOCKED instead of a
   different engine.

## Walk result

PASS after two fix rounds. Walked 2026-12-17, fresh Opus 5.5 walkers.

- **RED (pre-edit text):** (b), (c), (d) blocked; (a) only by
  implication; (e) weak, nothing separates an owned service from a
  vendor; (f) blocked with a loophole (a test double as "second
  implementation"); (g) "the text gives no step". "Slow or external"
  licensed mocking Postgres.
- **GREEN 1:** all eight answered; 12 gaps. Fixed: RED wording no
  longer licenses database doubles; classify the far end, not the
  wrapper; the in-memory fake is the port's second adapter; real
  adapters get their own tests; the vendor mock sits at your wrapper;
  same engine only, a missing instance is a precondition; load trigger
  no longer depends on the word "seam".
- **GREEN 2:** 6 of 7 closed; "slow/external" survived in three older
  lines, now reworded. New gaps fixed: asserting what a double received
  at a port is the contract (not mock existence); a contract test runs
  against both the owned fake and the real adapter; the real adapter's
  transport is injected or replayed, never patched inline; a missing
  local instance mid-task is BLOCKED; a vendor mock adapter counts as a
  second adapter. Left: money rounding, per-test database cleanup.
