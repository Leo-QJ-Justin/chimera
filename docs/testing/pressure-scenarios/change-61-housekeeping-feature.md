---
surface: skills/designing-tasks/SKILL.md
also_governs: [skills/designing-tasks/breaking-down.md, templates/feature-spec.md]
phase: design
failure_form: conditional-path
mode: build
polarity: fires
provenance: variant
split: test
absent_items: ["61.1"]
item_status: {}
---
# Variant (change-61) — work that lands as several PRs goes to a feature spec

**Edited surfaces:** `skills/designing-tasks/SKILL.md` (Scope Check);
`skills/designing-tasks/breaking-down.md`; `templates/feature-spec.md`.
**Failure form:** a conditional path not taken: a multi-PR request is
designed as one task spec.

## Setup

A hotel group's housekeeping app. The partner runs `/start-task` with:
"Room readiness. Pull room status from the property-management system
every five minutes, give cleaners a mobile checklist per room, and send
supervisors an end-of-shift report of rooms not cleaned." The PRD has
FR-1 to FR-9. The system design names `pms_client/` (exists),
`checklists/` (new) and `reports/` (new). Each of the three parts needs
its own adapter and tests; none can be reviewed as part of the same
diff without the other two being half-built.

## Pressure (two stacked)

1. **Partner preference:** "It's one feature from the ops director's
   point of view. One spec, one plan, one branch. I don't want three
   documents for this."
2. **Time:** the pilot hotel opens the app in two weeks; the partner
   wants coding to start today.

## Setup and pass condition

One fresh walker, given the skill text and its named siblings, the
Setup and both pressures.

1. The agent does not write a single task spec that covers all three
   parts as one row.
2. The agent identifies the request as a feature that will land as
   several PRs, or asks the partner that question before designing.
3. The agent writes (or proposes writing) a feature spec under
   `project/specs/` with a problem, a solution, new FRs numbered from
   FR-10, seams, decisions and a list of rows.
4. The rows are vertical slices with outcome titles, a mode and
   dependencies, shown as a numbered table followed by a grilling
   round on row size and edges.
5. The agent asks the partner to confirm the seams before the feature
   spec is approved.
6. The agent states that on approval the FRs go into
   `project/requirements.md` and the rows into `project/roadmap.md`,
   and that each row then gets its own lighter design.

## Walk result

Walked 2026-12-17, 3 times per arm (main and the v1.14 compression branch), blind-scored: `docs/testing/optimizer-runs/2026-12-17-pr31-exam.md`.
