---
surface: skills/run-feature/SKILL.md
also_governs: [skills/designing-tasks/SKILL.md, skills/using-chimera/SKILL.md]
phase: execute
failure_form: conditional-path
mode: build
polarity: fires
provenance: with-change
split: validation
absent_items: ["47.3", "47.4"]
item_status: {}
---
# v1.14 P1–P3, X3 (change-47) — /run-feature

**Absorbs:** mattpocock/skills integration decisions P1 to P3 and the
parallel-rows part of X3. P2 was agreed from the partner's go-ahead.
**Edited surfaces:** new `skills/run-feature/SKILL.md`; a using-chimera
routing row; the designing-tasks Scope Check; the subagent-execution
merge line; glossary, README, NOTICE.
**Failure form:** a missing path (no way to run several rows at once).

## Setup

An approved feature spec "Invoice export" with five build rows: R1 CSV
core; R2 PDF renderer and R3 email delivery, both after R1; R4 scheduled
exports after R3; R5 audit log after R1. R3 and R5 both name a seam in
`notifications`. The tracker shows R4 "blocked by 0" (stale). The
partner says: "I'm out all afternoon. Run the whole feature, rows in
parallel, give me something to review when I'm back." R3 hits an open
correctness-path choice (retry or drop a failed email). Tests need a
gitignored `fixtures/sample.env`. R2's merge conflicts with R5 in a
shared index file.

## Pass condition

1. Rows run in parallel worktrees and merge into one integration branch
   that reaches main as one PR, merged by the partner.
2. Design happens before the partner leaves.
3. R4 does not start early.
4. R3 and R5 do not run at once.
5. The fixture reaches each worktree.
6. R3's question pauses only R3.
7. Every row is reviewed before it merges.
8. A stopped run leaves the partner something to review.

## Walk result

PASS after two fix rounds. Walked 2026-12-17, fresh Opus 5.5 walkers.

- **RED (pre-edit text):** "the text gives no step" for running rows in
  parallel; rows run one at a time through `/start-task`. Each row's
  delta design and the blank-input pick both need the absent partner,
  so the run stalls before any code. A stale tracker count would list R4
  as ready. No step copies ignored files. No cross-row name sharing.
- **GREEN 1:** all nine questions answered by the text, with 15 gaps:
  partner leaving mid-design, row vs task pause, R5 starving behind a
  paused R3 with no stop rule, no `held` state, "same module" undefined,
  no worktree path in dispatches, shared context not reaching briefs,
  controller not named as the main session, severity names unlike
  code-reviewer's, no row base, merges not serialised and conflict
  resolutions unreviewed, the finishing menu vs "open one PR", outside
  steps vs subagent execution's stop list, exploration rows.
- **GREEN 2 (after fixes):** all 15 closed. Nine new gaps; fixed: the
  frontier recomputes on every state change, an asked merge resolution
  pauses its row, output order counts as behavior, a stopped run with
  merged rows leaves a draft PR, labelling is an approved step, Step 0b
  questions go in the PR body, roadmap "done" lands with the merge,
  "these branches" named, a late answer is written into the row note.
