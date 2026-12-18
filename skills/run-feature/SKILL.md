---
name: run-feature
description: Run every row of an approved feature spec - rows in parallel worktrees, each reviewed, merged into one integration branch, one PR to main
argument-hint: "[feature spec path | parent issue #N]"
disable-model-invocation: true
---

# /run-feature

**Input**: $ARGUMENTS — where the host does not substitute this token, the
input is the text typed after the command.

`/start-task` runs one row. This command runs the build rows of one
approved feature spec: rows run in parallel, each in its own worktree,
and merge into one **integration branch** that reaches main as one PR.
Use it when a feature has three or more rows; for fewer, run
`/start-task` per row. A `spike` or `gate` row needs your human partner:
it stays `waiting` until they run it with `/start-task`.

The main session is the controller for every row, because a subagent
cannot dispatch subagents. You dispatch rows in parallel (review each as
it returns where the host runs them in the background, else the batch),
merge and keep the ledgers; you write no production code. **Nothing reaches
main without review:** each row is reviewed before it merges into the
integration branch, and your human partner merges the PR.

Invoking this command approves its own outside steps: claiming,
labelling and commenting on the feature's issues, pushing the
integration branch, and opening its PR. Any other step outside the
integration and row branches stops the run.

## 1. Design the rows

Read the feature spec (or the parent issue and the spec it links), its
rows in `project/roadmap.md`, the system design's Concepts table and the
coding rules. Stop if the feature spec is not approved: run
`/start-task` on it first.

Do delta design (chimera:designing-tasks, features.md) for every row,
with your human partner, before they leave: confirm each row's seams and
Done when lines, grill every decision the feature spec left open, and
commit each row note. Ask in particular for each failure choice and
value choice in a correctness path; these otherwise pause a row later. A row
whose note is approved is ready for agents; where a tracker exists,
label its issue `ready-for-agent`. If your partner must leave first, the
rows without an approved note stay `waiting` for design.

## 2. Set up

- Check out the integration branch, `feature/<slug>` from main, in the
  main checkout. It stays checked out there, so only you move it.
- The feature ledger is `plans/<slug>.feature-ledger.md`: one line per
  row with its state (`waiting`, `running`, `held`, `paused`,
  `merged`), its worktree path, its base commit, and a reason for
  `waiting`, `held` or `paused`. Each row also keeps its own ledger, as
  in [subagent-execution.md](../start-task/subagent-execution.md). All
  plans and ledgers live in the main checkout's `plans/`; worktrees read
  them by absolute path.
- Write the shared context file, `plans/<slug>/shared-context.md`: the
  feature spec's Seams and Implementation decisions, and the Concepts
  rows the feature touches, verbatim. It keeps parallel rows on one set
  of names.

## 3. Compute the frontier

The **frontier** is every ready row whose Depends on rows are all
`merged`. Compute it from the roadmap and the feature ledger, never from
the tracker's blocker counts: those lag behind merges.

Start at most three rows at a time. Two rows whose row notes name a
seam in the same module do not run at once: start the lower-numbered
row and hold the other `waiting`. When the first row is `paused`, the
hold lapses: its changes are not on the integration branch, so the
merger meets any overlap.

## 4. Run each row

For each started row:

1. Record the integration branch tip as the row's base. Add a worktree
   at `.worktrees/<row-slug>` (after `git check-ignore` confirms it is
   ignored), on branch `row/<row-slug>` from that base. Claim the row's
   issue per the tracker recipe.
2. Dispatch a planner subagent with chimera:writing-plans, the row note,
   and the shared context file. Its plan's Global Constraints cite the
   shared context file, so every task brief and reviewer gets it. It
   writes `plans/<row-slug>.md`.
3. Copy into the worktree every ignored file the plan's
   `## Preconditions` need (fixtures, `.env`) from the main checkout,
   then run the preconditions there. A failure marks the row `held`
   with the failed command; renew, reorder or split as in `/start-task`
   Phase 4, without stopping the other rows.
4. Execute the plan by subagents, per
   [subagent-execution.md](../start-task/subagent-execution.md). Every
   dispatch names the worktree path as the only place to work.
5. Dispatch `code-reviewer` over `base..row/<row-slug>`, as in
   chimera:finishing-a-branch Step 0, with its mutation proof and the
   shared context file. CRITICAL and HIGH findings go through the
   subagent fix loop; MEDIUM and LOW go to the feature ledger for the
   PR body.

While one row's implementer works, dispatch another row's. A must-ask
item pauses the tasks that depend on it, per subagent-execution.md; when
every remaining task of the row depends on it, mark the row `paused`
and post the question on its issue. Other rows continue. Write the
answer into the row note's Decisions before the row resumes.

## 5. Merge each row

Merge one row at a time, when its review is clean:

1. Dispatch a merger subagent in the row's worktree: merge the
   integration branch tip into `row/<row-slug>`, resolve conflicts with
   the row note and shared context as the authority, and run the full
   suite. A resolution that changes behavior, output order included, is
   a ruling in the row's ledger, and its merge commit gets a
   code-reviewer pass of its own. A resolution in a correctness path is
   asked instead: the row is `paused`, and the next clean row merges.
2. A red suite sends the row back to its fix loop; the integration
   branch does not move.
3. In the main checkout: `git merge --ff-only row/<row-slug>`. Mark the
   row `merged`, remove its worktree and comment the merge on its
   issue.

Recompute the frontier after every change of a row's state, not only a
merge, and start the freed rows.

## 6. Finish the feature

When every build row is `merged`:

1. **Feature check.** Dispatch `code-reviewer` over
   `main..feature/<slug>` with three questions: does any name drift from
   the shared context file; does any job have two mechanisms across
   rows; which documents are stale. Each row was already reviewed.
2. Run chimera:finishing-a-branch Steps 0b and 1 on the integration
   branch: documents and every row note's Decisions, once, against the
   code that merges; then the full suite. Set each row's status in
   `project/roadmap.md` to done in the same branch, so it lands with
   the merge.
3. Skip the menu: push `feature/<slug>` and open one PR to main. Its
   body names each row with its issue, lists as questions every
   ruling, parked finding, MEDIUM or LOW finding, and any Decision whose
   home needs your partner's answer, and closes the
   sub-issues and the parent issue. Never merge it: your human partner
   reviews and merges.

## Stops

Stop the run when no row is `running` and no row can start. If rows
have merged, push the integration branch and open a draft PR with the
same body, marked with the rows still open. Report each row's state and
reason. Stop at once for what stops subagent
execution (an irreversible step, a security-sensitive action, an outside
step this command did not approve, a plan where every next step is a
guess). A resumed run reads the feature ledger first: it starts nothing
already `merged`, and resumes each `running` row from its own ledger.
