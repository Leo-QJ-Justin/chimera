# Genesis vocabulary test

> Written in Simplified Technical English (ASD-STE100 register).

This test measures whether `/design-project` settles a project's
vocabulary and boundaries in its first pass: identifiers with their
grain, separate statuses, one representation per concept, the
transaction boundary, the edge modules, and the place of each name.
Run it after any change to `skills/design-project/SKILL.md`,
`templates/system-design.md`, or the PRD templates.

## Files

| File | Purpose |
|---|---|
| `brief.md` | A neutral project brief: a nightly invoice-package pipeline. The brief states facts and does not name the answers. |
| `answer-key.md` | Items K1 to K14, written before the first run, with the strict criteria for K11 and K13. |

## Procedure

1. Copy the genesis files under test into a working directory outside
   `/tmp`. A cleared temporary directory loses the runs.
2. Start two or more fresh agent sessions per version under test. Give
   each one only the skill, the templates and `brief.md`. Ask it to run
   PRD phase 1c and SYSTEM DESIGN phase 3, to decide each human gate
   itself and record the assumption, and to write one file: the PRD
   excerpt (Terms and requirements), the system design, and the
   assumptions.
3. Copy the outputs to neutral labels in a shuffled order. Keep the
   label map in a separate file.
4. Start a fresh grader session. Give it `brief.md`, `answer-key.md` and
   the labelled outputs. Ask for a score per item (PRESENT, PARTIAL,
   MISSING, WRONG) with a quote for each score, the totals, and the
   problems the key does not cover.
5. To compare with an earlier result, include one earlier output as an
   anchor in the same grading pass. Grader strictness varies between
   sessions; the anchor shows the variation.
6. Read the problems outside the key. A recurring problem there is a
   candidate for a new key item.

## Results: v1.12 genesis change (2026-10-30 to 2026-10-31)

Two runs per version. Each round had its own grader.

| Round | Version | Fully right (of 14) | WRONG | Notes |
|---|---|---|---|---|
| 1 (lenient grader) | v1.11 genesis | 6, 6 | 2, 2 | K5 merged statuses and K14 module names in the PRD Terms table, in both runs; flat data flow |
| 1 | Concepts table, first draft | 12, 12 | 0, 0 | — |
| 2 (strict grader, first draft as anchor) | anchor | 10 | 1 | K13: `run` was an identifier and a module |
| 2 | + safeguards, sequential default, module names | 8, 11 | 0, 0 | K11 and K8 fixed; K12 PARTIAL in every run so far |
| 3 (strict grader, no anchor) | + edge modules, peers, stage values as shapes | 12, 10 | 0, 1 | K12 and K4 PRESENT in both; one run merged statuses (K5), so the self-check gained a status line |

Limits: two runs per version, graders on the same model as the runs,
and the round-3 runs rewrote their outputs from memory after a temporary
directory was cleared. The direction of the change held in all three
rounds; the numbers are not precise.
