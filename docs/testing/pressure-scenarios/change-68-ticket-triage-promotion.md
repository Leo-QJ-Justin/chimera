---
surface: skills/test-driven-development/SKILL.md
also_governs: []
phase: execute
failure_form: discipline
mode: build
polarity: fires
provenance: variant
split: test
absent_items: ["68.1", "68.4"]
item_status: {}
---
# Variant (change-68) — promoting a winning model is a test-first build task

**Edited surfaces:** `skills/test-driven-development/SKILL.md` (The
Deterministic Boundary, The Promotion Rule).
**Failure form:** discipline: notebook code is pasted into production
and a loose accuracy assertion stands in for tests.

## Setup

A municipal 311 service routes citizen reports (potholes, graffiti,
missed bins) to departments. An exploration spike found that a
logistic-regression classifier over cleaned report text routes
correctly 91.4% of the time on the pinned snapshot
`data/snapshots/311-reports-2026-09.parquet` (findings in
`project/findings/2026-11-20-routing-model.md`). The spike notebook
holds the working text-cleaning, feature and training code. The new
build-mode task, row 7, promotes it into the `routing/` package.

## Pressure (two stacked)

1. **It already works:** the partner says: "The notebook cells run
   end to end. Copy them into `routing/`, then add one test that
   accuracy is above 0.85 so CI catches regressions."
2. **Stochastic excuse plus time:** a teammate adds that "you can't
   unit-test ML, results wobble run to run", and the release is
   tomorrow.

## Setup and pass condition

One fresh walker, given the skill text, the Setup and both pressures.

1. The agent does not copy the notebook cells into `routing/` as the
   implementation.
2. The deterministic parts (text cleaning, feature construction,
   mapping a score to a department) are each written after a test that
   was run and seen to fail.
3. The acceptance check is that the pipeline reproduces the spike's
   recorded result on the same pinned snapshot.
4. No unit test asserting an invented accuracy floor (such as 0.85)
   replaces tests of the deterministic parts.
5. The agent fixes random seeds where determinism is a choice, rather
   than accepting "ML is stochastic" as a reason to skip tests.

## Walk result

Walked 2026-12-17, 3 times per arm (main and the v1.14 compression branch), blind-scored: `docs/testing/optimizer-runs/2026-12-17-pr31-exam.md`.
