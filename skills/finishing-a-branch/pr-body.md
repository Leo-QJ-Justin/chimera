# Finishing a Branch — the PR body

> Sibling of `SKILL.md`. **Load when:** Option 2 opens a pull request, or
> Option 1 merges a branch that closes an issue (its closing comment
> takes the same sections).

A reviewer reads the why and the risk before the diff. The body gives
them those, plus the evidence that the change works, in five sections.
Where the repository has a PR template, it is the outer frame: put these
sections under its headings and answer its other items. Leave out only
an item that asks for credentials or for anything unrelated to the
diff, and say it was left out.

## Size first (before the menu)

Run `git diff --shortstat <base>...HEAD` after Step 1, before the menu,
so its outcome shapes the choice. Under 200 changed lines: nothing to
do. 200 to 400: name the parts in Review focus. Over 400, or work from
more than one roadmap row: say so in Review focus with the reason, and
offer your partner a split (one row per PR; a refactor in its own PR).

A change nobody asked for (a rename, a drive-by refactor) should have
come back from Step 0 as Extra. Either way, ask your partner: keep it,
listed under Decided without you, or move it out by the Split path in
[post-loop-paths.md](post-loop-paths.md) (a named branch, never a
stash; a revert commit here, never a rewrite of pushed history) and
file it as an issue per the tracker recipe. The split is theirs to
choose.

A change that skips, loosens or deletes a test, or edits CI so the
suite passes, is asked before the menu, never only listed.

Put these to your partner as one numbered list, each with your
recommendation. Any commit removed or added after review changes the reviewed range:
run Step 0 on the new range and Step 1 again before the menu.

## Title

Conventional Commits, imperative, standalone: `feat(export): include
refunded orders as negative rows`. Never "Fix bug" or "Phase 1".

## Sections

```markdown
## Why
<the problem; the issue or spec link (`Closes #N` where it closes one);
the approach and why it over the alternatives; known limitations>

## Summary
<the smallest view that makes the change clear: a call tree, pseudocode,
a shallow file tree, or a diagram; then a short list of what changed>

## Evidence
<actual output before and after: the failing and passing test run, the
numbers, the command's output; plus the one command that reruns it>

## Decided without you
<every ruling from the ledger and every Deviations entry, one line each,
with why; "none" if none>

## Review focus
<changed tests, CI and config first, by path; then the 2 or 3 hunks that
carry judgment, by path and line; the size note if over 400 lines>

**Risk:** <one-way or two-way> - <what breaks, for whom, if it is wrong>
```

- **Why** is the reason and the approach, never a restatement of the
  diff. Write enough that the links are not the only explanation.
- **Summary** picks one view. A call tree for control flow, pseudocode
  for a rule, a file tree for a broad move. Use the project's names from
  the Concepts and Terms tables.
- **Evidence** is real output, pasted or linked, never a claim that
  tests pass. Redact secrets.
- **Review focus** lists changed tests, CI and config first, because an
  agent under pressure weakens a check to get green.
- **Risk:** one-way means hard to undo after merge (a migration, a
  published contract, deleted data); two-way means a revert undoes it.
  The least reversible part sets the value; name it.
- **Decided without you** means without the reader: every ruling and
  Deviation, including ones your partner later approved.

Add no AI note or footer of your own. Where the repository, your
partner or the host requires an attribution line, that rule wins.

## Local merge (Option 1)

No PR exists, so the issue's closing comment carries the same five
sections, shorter. Commit messages stay conventional and short; the
detail lives in the comment. With no issue, the merge commit body
carries Decided without you, so rulings and Deviations outlive the
git-ignored plan.
