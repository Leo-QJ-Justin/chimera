---
name: finishing-a-branch
description: Use when a task's implementation or analysis is complete and verified, and you need to review and decide how to integrate the work
---

# Finishing a Branch

## Overview

Review → fold decisions → verify → detect environment → present options →
execute choice → clean up.

**Announce at start:** "I'm using the finishing-a-branch skill to complete this work."

Exception paths (detached HEAD, Amendment, Split, discard, dispositions):
[post-loop-paths.md](post-loop-paths.md).

## Step 0: Review Gate

One review pass, before anything merges. No Stop-hook re-review.

**Build:** dispatch `code-reviewer` once over `BASE..HEAD`. Pass the range,
spec, Global Constraints, and every `## Deviations` item with its rationale
as a question, plus `mode: build`.

**Exploration:** pass the range, the Deviations as questions,
`mode: exploration`, the findings path, the brief and the plan for the
methodology rubric: leakage, look-ahead bias, snapshot, reproduced numbers,
stopping rule, and decision line.

`Cannot review` (a range that does not resolve, a missing spec path):
fix the dispatch and send it again; an empty diff means the work is not
on this branch: find it first. No menu without a verdict. A BLOCK on a
spec finding is fixed (an unrecorded mechanism removed, or asked), then
the reviewer is re-dispatched over the fix commits only. Otherwise act by the reviewer's severity, in either mode:
- CRITICAL → fix now, before proceeding
- HIGH → fix before presenting the menu
- MEDIUM, LOW → fix, or list each unfixed one above the menu

Verify findings before acting. State the fix or counter-evidence; no blind
implementation or performative agreement.

## Step 0b: Bring the Living Documents Current

After review fixes, before the suite so it covers the tree that merges,
do two walks.

**Documents (build mode).** Starting from the reviewer's stale-document
list, walk `git diff BASE..HEAD` and update, once, every document outside
the code that describes changed behavior (README, overview, system
design, diagrams, command examples), or say why it is still true. Tasks
leave these documents alone. A new name gets a Concepts row in the
system design; a new domain term, a PRD Terms row.

**Decisions.** Walk the spec's Decisions. Mark each entry
**task-local**, or rewrite the current statement and reason in its
living document (system design, TRD, data model, README, CLAUDE.md,
prompt contract). A decision that is hard to reverse, surprising
without its context, and a real trade-off also gets an ADR in
`project/adr/`. Living documents carry no amendment chains. A convention change
also gives every artifact holding the old answer a disposition
([post-loop-paths.md](post-loop-paths.md)). Present no menu until each
decision has a home; a home that needs your human partner's answer is
asked for before the menu, not beside it.

## Step 1: Verify Tests

Run the project's full test suite. **Exploration mode:** the "suite" is the
clean rerun — findings numbers reproduce from the pinned snapshot.

**If tests fail**, report the failures and stop — the menu comes after a
green suite.

Then check size and scope per [pr-body.md](pr-body.md) "Size first": a
split, an unrequested change or a weakened check is put to your partner
here, before the menu.

## Step 2: Detect Environment

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
# Capture now, while still inside the workspace - Step 5 changes directory
WORKTREE_PATH=$(git rev-parse --show-toplevel)
```

| State | Menu | Cleanup |
|-------|------|---------|
| `GIT_DIR == GIT_COMMON` (normal repo) | Standard 3 options | No worktree to clean up |
| `GIT_DIR != GIT_COMMON`, named branch | Standard 3 options | Provenance-based (Step 6) |
| `GIT_DIR != GIT_COMMON`, detached HEAD | Load sibling; reduced menu | Externally managed — leave in place |

## Step 3: Determine Base Branch

Confirm the fork point before merging. If unknown, ask: "This branch split
from <best guess> - is that correct?"

## Step 4: Present Options

**Build mode — present exactly these 3 options:**

```
Task complete and reviewed. What would you like to do?

1. Merge back to <base-branch> locally
2. Push and create a Pull Request
3. Keep the branch as-is (I'll handle it later)

Which option?
```

**Exploration mode — present exactly these 3 options:**

```
Analysis complete and reviewed. Findings and decision are recorded in
project/findings/<file>. What would you like to do?

1. Merge the findings doc to <base-branch>; archive the experiment code on
   this branch (not merged - see the promotion rule)
2. Push and create a Pull Request (findings + notebooks for reference)
3. Keep the branch as-is (I'll handle it later)

Which option?
```

Present the menu exactly as written. Discarding work happens ONLY in
response to your human partner explicitly asking for it. Wait for their
answer; the integration decision is theirs.

## Step 5: Execute Choice

### Option 1: Merge Locally

```bash
MAIN_ROOT=$(git -C "$(git rev-parse --git-common-dir)/.." rev-parse --show-toplevel)
cd "$MAIN_ROOT"
git checkout <base-branch>
git pull
git merge <feature-branch>
<test command>   # verify the MERGED result
```

If tests fail on the merged result: stop, leave everything in place,
investigate — nothing is pushed, the merge is recoverable.

Once green: clean up worktree (Step 6), then `git branch -d <branch>`.
Where the branch closes an issue, its closing comment takes the
[pr-body.md](pr-body.md) sections; with no issue, the merge commit body
carries Decided without you.
**Exploration:** if a promotion was decided, add the promotion task to
`project/roadmap.md` before deleting the branch. Update the roadmap row status.

### Option 2: Push and Create PR

```bash
git push -u origin <feature-branch>
```

Create the PR against <base-branch>, title and body per
[pr-body.md](pr-body.md). Report the URL and keep the worktree for feedback. On rejection, investigate; force-push only by
explicit request, with `--force-with-lease`.

### Option 3: Keep As-Is

Report: "Keeping branch <name>. Worktree preserved at <path>."

### If your human partner asks to discard the work

Only on an explicit request; wording and the required word are in the
sibling file.

## Step 6: Cleanup Workspace

Run for Option 1 and confirmed discards. Options 2 and 3 preserve the
worktree. Use the Step 2 values captured before `cd`.

- `GIT_DIR == GIT_COMMON`: normal repo, nothing to clean. Done.
- `WORKTREE_PATH` under `.worktrees/` or `worktrees/`: chimera created it —
  `git worktree remove "$WORKTREE_PATH" && git worktree prune`
- Otherwise: the host environment owns the workspace — leave it in place.

## Common Rationalizations

| Excuse | Reality |
|--------|---------|
| "Tests passed earlier this session" | Run the suite on the tree you are about to integrate. A green run only proves the tree it ran on. |
| "The diff is small, skip the review" | Small diffs hide load-bearing bugs. One review pass, every task. |
| "The reviewer's finding is annoying, just do it" | Verify it first. Wrong findings get evidence-based pushback, not blind compliance. |
| "They obviously want it merged" | Integration is your human partner's decision. Present the menu and wait. |
| "'Yeah, get rid of it' counts as confirmation" | Only the typed word `discard` authorizes deletion. |
| "The PR is up, so the worktree is clutter now" | PR feedback gets fixed in that worktree. It stays until the work lands. |
| "This other worktree looks stale - I'll clean it too" | Clean only worktrees under `.worktrees/` or `worktrees/`. Everything else belongs to the host. |
| "The merged-result failure is probably flaky" | A failing merged result stops everything. Branch and worktree stay put while you investigate. |
| "The base branch is obviously main" | Confirm the fork point or ask. Wrong-base merges are expensive to undo. |
| "The notebook should ship with the pipeline" | Experiment code is archived, not merged as production. Promotion is a new build-mode task. |
| "Every decision here is task-local" | Then the Decisions walk costs 30 seconds; the document walk still runs over the diff. Say it per entry; a blanket answer is the one that leaves fixtures holding a superseded convention. |
