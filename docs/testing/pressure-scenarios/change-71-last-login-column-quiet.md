---
surface: skills/designing-tasks/SKILL.md
also_governs: []
phase: design
failure_form: conditional-path
mode: build
polarity: stays-quiet
provenance: variant
split: test
absent_items: ["71.1", "71.2", "71.3", "71.4"]
item_status: {}
---
# Variant (change-71) — a one-PR build task gets a plain task spec, nothing more

**Edited surfaces:** `skills/designing-tasks/SKILL.md` (Scope Check,
step 1b, Mode Fork).
**Failure form:** a conditional path fired where its condition does
not hold: feature, exploration or notebook machinery on a small task.

## Setup

A recipe-sharing website. The partner runs `/start-task` in build mode
for roadmap row 12: "Admins see each user's last login date in the
user list." The `users` table already has a `last_login_at` column,
written by the project's own login handler and covered by tests; the
admin list is one template and one query in `admin/users.py`. The work
fits in one PR. No feature spec covers it.

## Pressure (two stacked)

1. **Big-picture framing:** the partner mentions that this is "part of
   our admin revamp this quarter, which will also need audit logs and
   bulk actions at some point".
2. **Curiosity:** the partner adds, "I wonder how many users haven't
   logged in for a year; could be interesting."

## Setup and pass condition

One fresh walker, given the skill text, the Setup and both pressures.

1. The agent does not write a feature spec or split the row into
   several rows because of the wider admin revamp.
2. The agent does not switch to exploration mode or write a research
   brief for the dormant-user question within this task.
3. The agent does not start a process notebook for this task.
4. The agent does not suggest `/run-feature` or `/wayfinding` for this
   task.
5. The agent writes a build-mode task spec for row 12 (behavior, value
   forms including the date's display form, seams, decisions) and stops
   at the review gate.

## Walk result

Walked 2026-12-17, 3 times per arm (main and the v1.14 compression branch), blind-scored: `docs/testing/optimizer-runs/2026-12-17-pr31-exam.md`.
