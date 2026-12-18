---
name: start-task
description: Start one task through the chimera loop - design, plan, execute, verify, review, finish
argument-hint: "[task description | roadmap row reference | issue #N | blank to pick]"
disable-model-invocation: true
---

# /start-task

**Input**: $ARGUMENTS — where the host does not substitute this token, the
input is the text typed after the command.

One trip through the loop. A **task** is any loop-sized unit of work: an app
feature, a data pipeline, an EDA pass, a model experiment, a refactor, a
spike. Announce each phase and create todos per phase.

**Resume rule:** if a `plans/<task-slug>.md` already exists for this task,
resume at its first unchecked step. If `plans/<task-slug>.ledger.md`
exists, Phase 4 runs by subagents: load
[subagent-execution.md](subagent-execution.md) first. Trust the plan file and `git log` over
conversation memory — do not re-do completed steps.

## Phase 0 — GATE

Run `git rev-parse --abbrev-ref HEAD` and `git status --porcelain`, then:

| State | Action |
|---|---|
| Already on a feature branch | Use it, continue |
| On main/master, clean tree | Create branch: `git checkout -b <type>/<slug>` (or offer a worktree: native tool preferred; else `.worktrees/<slug>` after `git check-ignore` confirms it's ignored) |
| On main/master, dirty tree | **STOP.** Ask: stash or commit the pending changes first |
| In a worktree | Use it, continue |

Never start task work on main/master without your human partner's explicit
consent. If not in a git repository, stop: "Run /new-project first."

## Phase 1 — MODE

**Issue tracker:** where `project/issue-tracker.md` exists, use its
recipes. An input `#N` names the issue: read it, and its roadmap row. A
blank input lists ready work and asks which to take. Claim the issue
with "Start a row" before design.

If the input references a `project/roadmap.md` row or an issue, read the
mode from the row or the issue's `task`/`spike` label. Otherwise ask:

> "Is this producing code we'll keep (build), or an answer we'll act on
> (exploration)?"

The project CLAUDE.md `## Mode` line is the default; the answer here
overrides it. Record the mode — it goes at the top of the plan file and
shades every following phase.

**Parked branch:** if the row names a branch carried over from an earlier
row, re-validate its notes before design — add a throwaway worktree on it,
`git rebase <base>`, list the conflicting files, abort, remove the
worktree. Refresh the row's rebase notes with that list. A note written at
the split describes the tree at the split; every merge since has moved it.

## Phase 2 — DESIGN

Invoke chimera:designing-tasks. Output: committed task spec (build),
research brief (exploration), or row note (a row under an approved
feature spec) in `project/specs/`. If the task came from the roadmap,
the spec references its row. Do not proceed without your human partner's
approval of the spec.

## Phase 3 — PLAN

Invoke chimera:writing-plans. Output: `plans/<task-slug>.md` (gitignored)
— implementation plan with per-task tests (build) or experiment plan with
stopping rule (exploration).

## Phase 4 — EXECUTE

**Preconditions first.** Run every command in the plan's `## Preconditions`
section before Task 1. A failed precondition stops the phase: renew the
resource, reorder the plan so the tasks that need it come last, or split
them into a later roadmap row — before any task starts. Where only your
partner can renew it (a dashboard, a new token), offer chimera:wizard. A probe that sits
inside the task that needs it is found dead with every earlier task already
committed.

Work the plan inline, one todo per plan task, by default. When the plan
has more than about six tasks, your partner will be away, or the issue is
`ready-for-agent`, offer subagent execution instead and, if chosen, load
[subagent-execution.md](subagent-execution.md). Either way, follow:
- **Test cadence:** during a task, run the type checker and the test files
  for the code it touches. Before each plan task's commit, run the full
  suite if it takes under a minute; a slower suite runs once, in Phase 5.
  Each plan task ends committed, so `/clear` between rows loses nothing: a new
  session resumes from the plan file and `git log`.
- Build → chimera:test-driven-development
- Exploration → chimera:exploring-reproducibly

**Circuit breaker:** the same error persisting after 3 fix attempts, or a
fix introducing more errors than it resolves → STOP and ask your human
partner (see chimera:debugging-systematically for the architecture
question). This fires on a failure *during* execution; the precondition
stop above fires before it, on a dependency that is already dead.

**Early exit (exploration):** stopping rule reached → record the no-signal
result in the findings doc and jump to Phase 5.

## Phase 5 — VERIFY

Invoke chimera:verifying-before-done. Build: fresh full test run, read the
output. Exploration: clean rerun reproduces the findings numbers.

## Phase 6 — FINISH

Invoke chimera:finishing-a-branch (its Step 0 runs the one review pass).
After integration: close the issue per the tracker recipe, where one
exists. If `project/roadmap.md` exists, update this task's row
status and add any newly-created rows (e.g., a promotion task) — a new
row names its outcome, never its method: the comparator, the metric
shape and the file layout stay the design phase's to propose, and where
this session holds a proposal, the row cites the note that holds it. If the
task renegotiated a requirement it realized, amend `project/requirements.md` in the
same commit — an `FR-N` that no longer matches shipped behavior is a
stale label. Genesis-level changes (a new module interface, a new requirement)
stay `/design-project` work.

## Session boundaries

At each boundary, take the first option that fits: continue in this
session; `/clear` (`/new` on OpenCode) and resume from the files;
`/handoff`, then a new session; hand the step to a subagent; `/compact`,
naming what to keep where the host takes an instruction.

| Boundary | Take |
|---|---|
| Spec approved → plan | continue |
| Plan → execute | continue if the context has room; else `/compact`, keeping the plan path and the spec's Decisions |
| Plan task committed → next task | continue; `/clear` is safe, the plan and `git log` resume it |
| Mid-task, context past about three quarters | `/handoff`, then a new session |
| Review (Step 0) | a subagent: the code-reviewer runs in a fresh context |
| Row merged → next row | `/clear` |
