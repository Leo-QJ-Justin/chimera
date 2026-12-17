# Designing Tasks — features and delta design

> Sibling of `SKILL.md`. **Load when:** the Scope Check finds a feature
> (work that lands as several PRs), or the task is a row under an
> approved feature spec.

## Feature spec

Write a feature spec from `templates/feature-spec.md` into
`project/specs/YYYY-MM-DD-<feature>.md`: problem, solution, new FRs,
seams, decisions, and the rows that realize it. Confirm seams as for a
task spec. Split it into rows per [breaking-down.md](breaking-down.md).
On approval, copy its FRs into `project/requirements.md` and its rows
into `project/roadmap.md`, and publish them per breaking-down.md where a
tracker exists; each row then gets delta design. A feature of three or more rows can run
under `/run-feature` instead of row by row.

## Delta design

A row under an approved feature spec gets a row note,
not a full task spec: it inherits the feature's seams and decisions.
Steps 1, 3, 7 and 8 apply; steps 4 to 6 do not, because the feature spec
chose the approach. Confirm the row's seams and Done when lines; grill
only the decisions it left open; write them as Decisions in
`project/specs/YYYY-MM-DD-<row>-note.md`, which cites the feature spec.

