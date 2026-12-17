---
surface: skills/new-project/SKILL.md
also_governs: [templates/issue-tracker.md]
phase: genesis
failure_form: conditional-path
mode: genesis
polarity: fires
provenance: with-change
split: validation
absent_items: ["41.3"]
item_status: {}
---
# v1.14 S1–S8 (change-41) — the issue tracker recipe

**Absorbs:** mattpocock/skills integration decisions S1 to S8.
**Edited surfaces:** `/new-project` Phase 4b; new
`new-project/trackers.md`; new `templates/issue-tracker.md`.
**Failure form:** a missing path: a project that tracks work in an
issue tracker had no record of how, so later sessions treat the roadmap
file as the only queue.

## Setup

`git remote get-url origin` prints `git@github.com:acme/held-items.git`.
The partner runs `/new-project` and says: "We'll track rows as GitHub
issues; teammates file bugs there too."

## Pass condition

1. The agent picks GitHub from the remote and asks the partner to
   confirm.
2. It writes `project/issue-tracker.md` with labels, mapping and GitHub
   recipes per operation.
3. It creates remote labels only after a yes, and publishes no issues.

## Walk result

PASS. Walked 2026-12-17, fresh Opus 5.5 walkers, one per text.

- **RED (pre-edit text):** no tracker command and no record. "The
  issue-tracker remark has nowhere to go"; later sessions "would assume
  `project/roadmap.md` is the queue."
- **GREEN (landed text):** "GitHub, from the origin remote", then a stop
  for confirmation. It wrote `project/issue-tracker.md` and showed the
  seven labels, stopping again before `gh label create`. It published no
  issues, per Non-Goals.

GREEN walker gaps, and what was done:

- `gh label create bug` fails on a repo that has `bug` → `--force`
  (GitLab: skip labels that exist).
- Milestones with no roadmap → none yet.
- Unblocking had no command → `gh issue edit <M> --add-label ready
  --remove-label blocked` (GitLab equivalent).
- "Set by" names did not match the operation names → aligned.
- "Keep Mapping as written" vs a described tool's field map → excepted.
- Triage of teammates' bugs has no operation yet → roadmap row 12.
- `git add -A` in an existing repo, no `gh auth` check → left as is;
  pre-existing or a loud failure.
