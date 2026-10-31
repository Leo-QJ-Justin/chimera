# Writing Plans — contract changes

> Sibling of `SKILL.md`. **Load when:** the task renames a concept or
> changes a shared representation (a model, a stored column, a
> serialized field, a config key). It fills the plan's
> `## Contract Changes` slot.

A rename or representation change is complete only where every producer
and consumer moved. Before Task 1, list each affected surface that
applies:

- types, public functions, imports and module files;
- tables, columns, constraints, foreign keys and queries;
- serialized fields, report columns, generated schemas, artifact
  readers and writers;
- config keys, defaults, paths, command examples and deployment;
- logs, telemetry, tests, docs and diagrams.

For the change as a whole, record:

- the old and new meaning, not only the old and new string;
- the authoritative representation, and each derived value or retained
  snapshot;
- per public surface, the compatibility decision - migrate, accept
  legacy input, or break - and any operator action. For a surface read
  outside the repository, the decision is your human partner's, asked
  before the plan is approved;
- terms left unchanged on purpose, including different concepts that
  share a spelling;
- the tests that prove the exact output shapes and the preserved
  behavior.

Adapt a historical format at one named reader boundary. The adapter
keeps every choice an artifact records explicitly, such as a selected
subset. A malformed entry is recorded as invalid evidence or refuses
the artifact; it never becomes a success-shaped default. Never replace
a word repository-wide: archived records and historical evidence keep
their names unless the spec names them.
