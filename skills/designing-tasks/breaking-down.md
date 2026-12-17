# Designing Tasks — breaking down work

> Sibling of `SKILL.md`. **Load when:** a feature spec is split into
> rows (Scope Check), `/design-project` Phase 4 drafts the roadmap, or
> rows are published to the issue tracker. One home for all three.

## 1. Draft the rows

Each row is a vertical slice, per `/design-project` Phase 4: one
behavior through every module it needs, usually one FR. Give each row
an outcome title, a mode (`task` for build, `spike` for exploration,
`gate` for a go/no-go), its Realizes FRs and its Depends on rows.

A change to a merged interface that code already reads goes in three
steps, so every row merges green. New code has nothing to migrate: skip
this. These rows are the one exception to "one behavior per row":

1. **Expand:** one row adds the new form beside the old.
2. **Migrate:** one row per consumer moves it to the new form.
3. **Contract:** a last row removes the old form.

## 2. Quiz the edges

Show the draft as a numbered table, then ask one grilling round
(designing-tasks Step 3 format) on the three things a partner judges
better than the agent:

| Ask about | Example question, with its recommendation |
|---|---|
| Too big | ❓ Q1 - Row 3 approves and audits. ➡️ Split: audit is its own behavior. |
| Too small | ❓ Q2 - Row 5 only adds a log line to row 4's behavior. ➡️ Fold it into row 4. |
| Edges | ❓ Q3 - Row 4 depends on row 2. ➡️ Drop the edge: row 4 reads only row 1's table. |

Revise and show the table again until your human partner accepts it.

## 3. Publish

Publish only where `project/issue-tracker.md` exists, and only on your
human partner's yes to the whole accepted table: issues are shared
state that others read and act on. Follow that file's recipes.

- **Blockers first.** Publish in dependency order, so each issue names
  the real numbers of the issues it waits on.
- **Labels.** `task` for a build row, `spike` for an exploration row,
  `gate` for a gate row, plus `ready` when nothing blocks it
  or `blocked` with "Blocked by #N" in its body.
- **Milestone.** The roadmap phase heading the row sits under; one
  milestone for a roadmap with no phases.
- **Body.** The outcome; Realizes as links to the FRs in
  `project/requirements.md`; "Done when" lines only where the row
  narrows an FR. Never copy an FR's text: the PRD stays its one home.
- **Feature rows.** Link each as a sub-issue of the feature's parent
  issue, which links the feature spec.
- **Back-link.** Write each issue number into its roadmap row, as
  `#12` after the task title, and commit: `docs: link roadmap rows to
  issues`.

**Done when:** your human partner has accepted the table, and, where a
tracker exists, every row has an issue number in `project/roadmap.md`.
