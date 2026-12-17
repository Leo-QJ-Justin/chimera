# Test-Driven Development — ML, data and promotion

> Sibling of `SKILL.md`. **Load when:** the project is ML or data, or the
> task promotes an exploration result or a process notebook.

## Scope: The Deterministic Boundary (ML/data projects)

In build mode, TDD covers everything deterministic: data transforms, schema
and shape contracts, joins, feature computations, leakage checks, IO
adapters. Model *quality* is not a unit test - accuracy/MAE/lift targets are
evaluation metrics, owned by exploration-mode findings against the pinned
snapshot. Do not fake a quality bar as an assertion; do not use "ML is
stochastic" to skip testing the deterministic 90% of the pipeline.

## The Promotion Rule

When an exploration result wins and must live on, promoting it is a NEW
build-mode task. The experiment/spike code is reference material, never the
implementation. Write the pipeline version test-first; the experiment's
numbers on the pinned data snapshot are the acceptance criteria (the
pipeline must reproduce them). Spike code is not merged.
A process notebook's stage outputs are acceptance criteria in the same way
(chimera:designing-tasks, step 1b).
