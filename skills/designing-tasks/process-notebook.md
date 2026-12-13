# Designing Tasks — process notebook

> Sibling of `SKILL.md`. **Load when:** the task's correctness depends on
> an external system that this repository has not observed, or the task
> adds or reshapes a staged process. It runs as step 1b, before the
> clarifying questions.

A process notebook runs one process, stage by stage, against the real
systems. It is a reference for the process, not production code.
Production reproduces its saved stage outputs.

## Trigger

A build task gets a process notebook when one or both conditions hold:

1. The task's correctness depends on the behaviour of an external system
   that this repository has not observed.
2. The task adds or reshapes a staged process: a pipeline, an
   authentication flow, a sync, an agent loop.

| Task | Condition 1 | Condition 2 | Notebook? |
|---|---|---|---|
| Ingest packages from a storage container with a service principal | Yes: identity, permissions and contents are unobserved | Yes | Yes |
| Write extraction results to the warehouse for the first time | Yes: the target engine is unobserved | No | Yes |
| Add a sign-in flow against the company identity provider | Yes | Yes | Yes |
| Add a model extraction stage to an existing pipeline | Yes: model behaviour on real documents is unobserved | Yes | Yes; its stage output is probabilistic (see Parity) |
| Add a CRUD endpoint on an existing table | No | No | No: tests are the specification |
| Rename a module, with no behaviour change | No | No | No |
| Add a second query against a warehouse table the repository already writes | No: the engine is observed | No | No |

An open-ended question, such as which method or which model, is an
exploration task, not step 1b (chimera:exploring-reproducibly).

## Real system

On each dimension, the notebook uses the counterpart that production
uses:

| Dimension | Stand-in that fails | Real system |
|---|---|---|
| Input format | Hand-saved sample files | What the actual trigger or export produces |
| Target engine | A local database | The production engine; a development schema is enough |
| Identity and permissions | The developer's own login, or no check | The principal or key that the job runs under |
| Network path | The developer's machine | The host and network where the job runs |
| Data contents | An assumed container or mailbox | The actual container or mailbox, listed |

"Real" does not mean production data or production writes. A
development schema, a test mailbox or a read-only listing is enough. It
uses the same engine, the same identity type and the same network route
as production.

## The step

1. Write the brief: the premises the spec needs, one per line, and the
   real systems the notebook touches.
2. Present the brief. Wait for approval.
3. Run the notebook in `notebooks/NN-process-<topic>.ipynb`. The
   notebook:
   - holds its own helpers and imports nothing from the project
     package, because imported modules move and the notebook breaks;
   - reads credentials only from environment variables;
   - keeps its cell outputs, with secrets redacted, because the outputs
     are the evidence;
   - writes each stage output for one fixed input to
     `tests/fixtures/<topic>/`, with any recorded external responses.
4. Write the conclusions to `project/findings/YYYY-MM-DD-<topic>.md`.
5. For each premise that the notebook cannot settle (no access yet, no
   container runtime), record an open live check.

A live check is one premise about an external system, with the command
that settles it and its result.

## Evidence section

The build-mode spec gains `## Evidence`:

- the notebook path, the findings path and the fixtures path;
- the live checks table, one row per premise:

| Check | System | Command | Result | Date | Status |
|---|---|---|---|---|---|
| The job's principal can list the container | storage account | `az storage blob list --account-name <account> --container-name <container> --auth-mode login` | not run: access pending | 2026-12-13 | open |

`Status` is `open` or `settled`. Each open live check becomes a
`## Preconditions` row in the plan, with the command that settles it
(chimera:writing-plans). The Phase 4 opening check then stops the work
until it passes.

## Parity: stage outputs are acceptance criteria

The production build reproduces each stage output on the same input.

| Stage kind | Parity test | Example |
|---|---|---|
| Deterministic | Equality with the saved stage output | Parsed fields from one fixed document |
| External response | A contract test replays the recorded response through the adapter | The identity provider's token response |
| Probabilistic | The evaluation metric on the same inputs is at least the notebook's score | Model extraction accuracy on the fixture set |

When the process changes, the notebook changes first. Its fixtures are
then regenerated, and production follows. A parity failure means that
production and the notebook disagree. One of them is wrong, and your
human partner decides which.
