# Chimera improvement spec — 2026-12-13: process notebooks and application shape

> Written in Simplified Technical English (ASD-STE100 register): short
> sentences, active voice, simple tenses, one meaning per term. Audience:
> an agent that edits the chimera repository and has no context on the
> source projects. Each change names its target files, gives the edit,
> and states a self-contained rationale.

**Mode:** build. **Branch:** `feat/repo-template-skeleton` (this spec
builds on the repo-template layout of
`docs/specs/2026-12-12-repo-template-design.md`). **Status:** approved
2026-12-13.

## Provenance

The sources are three private projects run under chimera between
2026-08-20 and 2026-12-09, a Clean Architecture course, and a coding
course lab. The projects are not available to the implementing agent.
The events below describe them generically.

- **Project A:** a batch pipeline. It ingests document packages, makes
  model extraction calls, and publishes records to a cloud warehouse.
- **Project B:** a rewrite of project A on an agent framework, plus a
  web platform (backend and frontend) of about 9,700 lines.
- **Project C:** a document-intake application on a cloud data platform,
  with an upload form and a scheduled runtime.
- **Course D:** "Clean Architecture for Beginners" (Frank Liu, Udemy), and
  the project owner's recommendation document written from it.
- **Course E:** a coding-agent course. Its daily lab notebook runs the
  design on five cases before a coding agent builds the product from a
  written brief.

The project owner ruled on the scope during a design session on
2026-12-13. Each project history was read from its dated specs,
findings, ADRs and hand-off documents. No project had git history.

| ID | Observed event |
|---|---|
| E1 | Project A built its ingestion on one mail file format. A spike one month later found that the real trigger exports a different format (findings 2026-09-25). |
| E2 | Project A wrote its store against a local database. A compatibility spike found that the writers worked for 1 of 46 warehouse tables (findings 2026-09-21). |
| E3 | Project A designed a credential path that the deployment host could not use. The host is on-premises, so a cloud managed identity does not work (spec 2026-11-25). |
| E4 | Project B committed a "live" profile on a service principal that nobody tested. A live check one day later returned HTTP 403, and the stage named a different storage account (specs 2026-12-08, 2026-12-09). The drop path changed three times in two days. |
| E5 | Project C wrote a stream-and-task design. A check two days later found that the platform cannot reach the storage account. The runtime design changed four times in eight days (runtime spec, 2026-11-11 to 2026-11-19). |
| E6 | Project A kept snapshot notebooks that imported production modules. The modules moved, and the notebooks broke within one week (structure audit 2026-10-02, F7). |
| E7 | Project C debugged a model call in a notebook, one change at a time, and found the cause. The notebook outputs were not saved, so the rule it produced has no evidence in the repository. |
| E8 | The project owner could not reproduce or test an authentication flow until they worked it through, stage by stage, in a notebook. |
| E9 | Project B's platform has a 728-line query module and a 790-line page module. Chimera's skeletons and system-design template give no structure for application-shaped code. |
| E10 | Course E's product code became readable after review: one module for each external system, one module that builds and runs the agents, and business rules enforced behind the API. |

Events E1 to E5 share one cause: a design was written against an
external system before anybody observed that system. Events E6 to E8
show what a notebook gives and how it fails. Events E9 and E10 show the
structure gap for application-shaped code.

## What already exists (do not duplicate)

| Concern | Existing mechanism |
|---|---|
| Observe a corpus before the PRD | `/design-project` Phase 1a, data-contact spike. Its trigger includes "an API's real responses". |
| External resources proven live before task 1 | `writing-plans` `## Preconditions` and the Phase 4 opening check (v1.10 E) |
| Spike code never merged | `test-driven-development`, The Promotion Rule |
| Project type | `/design-project` Phase 0: application, ML/data or hybrid |
| One edge module per external system | `templates/system-design.md`, Module table guidance |
| Layers pay rent; no forwarding layers | `rules/common/coding-style.md`: Depth budget; Partition wide, not deep |
| A safeguard names its failure | `rules/common/coding-style.md`: Failure sorting |

Two gaps remain. This spec closes them with two changes.

1. **Change R:** a task that depends on an unobserved system has no step
   that observes it before the spec. The data-contact spike runs only at
   genesis, and only for a corpus.
2. **Change S:** application and hybrid projects have no use-case or port
   structure, and no starting skeleton.

## Terms

| Term | Meaning |
|---|---|
| Process notebook | A self-contained notebook that runs one process, stage by stage, against the real systems. It is a reference for the process. It is not production code. |
| Real system | The actual counterpart of each external dependency that production uses. See the table in Change R. |
| Live check | One premise about an external system, with the command that settles it and its result. |
| Stage output | The saved output of one stage of a process notebook, for one fixed input. |
| Use case | One action that an actor or another system asks the application to perform. |
| Port | An interface that a use case owns for something it needs outside itself. |
| Adapter | A concrete implementation of a port, or a delivery edge (a route, a UI callback, a CLI command). |
| Composition root | The one place in a process that selects and wires the adapters. |

## Change R — process notebook before the spec

### Trigger

A build task gets a process notebook when one or both conditions hold:

1. The task's correctness depends on the behaviour of an external system
   that this repository has not observed.
2. The task adds or reshapes a staged process (a pipeline, an
   authentication flow, a sync, an agent loop).

Worked cases:

| Task | Condition 1 | Condition 2 | Process notebook? |
|---|---|---|---|
| Ingest packages from a storage container with a service principal (E4) | Yes: identity, permissions and container contents are unobserved | Yes | Yes |
| Write extraction results to the warehouse for the first time (E2) | Yes: the target engine is unobserved | No | Yes |
| Add a sign-in flow against the company identity provider (E8) | Yes | Yes | Yes |
| Add a model extraction stage to an existing pipeline | Yes: model behaviour on real documents is unobserved | Yes | Yes. Its stage output is probabilistic; see Parity |
| Add a CRUD endpoint on an existing table | No | No | No. Tests are the specification |
| Rename a module, with no behaviour change | No | No | No |
| Add a second query against a warehouse table the repo already writes | No: the engine is observed | No | No |

### What "real system" means

| Dimension | Stand-in that failed | Real system |
|---|---|---|
| Input format | Hand-saved sample files (E1) | What the actual trigger or export produces |
| Target engine | A local database (E2) | The production engine. A development schema is enough |
| Identity and permissions | The developer's own login, or no check (E3, E4) | The principal or key that the job runs under |
| Network path | The developer's machine (E5) | The host and network where the job runs |
| Data contents | An assumed container or mailbox | The actual container or mailbox, listed |

"Real" does not mean production data or production writes. A
development schema, a test mailbox or a read-only listing is enough. It
must use the same engine, the same identity type and the same network
route as production.

### The step

`designing-tasks` gains step 1b, between "Explore context" and the
clarifying questions:

1. Write the brief: the premises the spec needs, one per line, and the
   real systems the notebook touches.
2. Present the brief. Wait for approval.
3. Run the notebook in `notebooks/NN-process-<topic>.ipynb`. The notebook:
   - holds its own helpers and imports nothing from the project package
     (E6);
   - reads credentials only from environment variables;
   - keeps its cell outputs, with secrets redacted (E7);
   - writes each stage output for one fixed input to
     `tests/fixtures/<topic>/`, with any recorded external responses.
4. Write the conclusions to `docs/findings/YYYY-MM-DD-<topic>.md`.
5. For each premise that the notebook cannot settle (no access yet, no
   container runtime), record an open live check.

The build-mode spec gains an **Evidence** section when the trigger fires:

- the notebook path, the findings path and the fixtures path;
- a live checks table: `check | system | command | result | date | status`.

Each open live check becomes a `## Preconditions` row in the plan, with
the command that settles it. The existing Phase 4 opening check then
stops the work until it passes. Change R adds no new gate.

### Parity: stage outputs are acceptance criteria

The production build reproduces each stage output on the same input.

| Stage kind | Parity test | Example |
|---|---|---|
| Deterministic | Equality with the saved stage output | Parsed fields from one fixed document |
| External response | A contract test replays the recorded response through the adapter | The identity provider's token response |
| Probabilistic | The evaluation metric on the same inputs is at least the notebook's score | Model extraction accuracy on the fixture set |

When the process changes, the notebook changes first. Its fixtures are
then regenerated, and production follows. A parity failure means that
production and the notebook disagree. One of them is wrong, and the
author decides which.

### Edits

1. **`skills/designing-tasks/SKILL.md`.**
   - The HARD-GATE becomes: "Do not implement, code, or open a notebook
     before presenting a design and receiving approval. A process
     notebook opens after its brief is approved (step 1b)."
   - Checklist step 1b: "**Process notebook** — if the task meets the
     trigger in [process-notebook.md](process-notebook.md), load it now."
   - The build-mode Mode Fork gains: "Evidence (when step 1b ran):
     notebook, findings, fixtures, and the live checks table."
   - The skill is at 1,243 of 1,300 words. The additions must fit in the
     remaining 57 words. The detail lives in the new file.
2. **`skills/designing-tasks/process-notebook.md`** (new, loaded on
   demand). It holds the trigger and its worked cases, the "real
   system" table, the step, the Evidence section, and the parity table.
   It stays inside the file budget that `tests/check-skill-budgets.py`
   sets.
3. **`skills/test-driven-development/SKILL.md`**, The Promotion Rule. Add
   one sentence: "A process notebook's stage outputs are acceptance
   criteria in the same way (designing-tasks step 1b)." The skill has 29
   words of headroom.
4. **`skills/design-project/SKILL.md`**, Phase 1a. Extend the trigger to
   name a system that the project runs against: identity, network path
   and target engine. The skill is at its 2,500-word ceiling. The edit
   removes as many words as it adds.
5. **Repo template** (`skeletons/repo-template/`).
   - `scripts/check_layout.py`: move `notebooks` from the `ml` module to
     `CORE_FOLDERS`. Any project can need a process notebook.
   - `tests/test_check_layout.py`: update the module cases.
   - `AGENTS.md`, "Where things go": the `notebooks/` row reads
     "`NN-topic.ipynb`, outputs kept; conclusions go to
     `project/findings/`."
6. **`docs/process-map.md`**: section 2 gains step 1b and the Evidence
   section. Mark them `(v1.13 R)`.

## Change S — application shape: use cases and ports

### What it adds

Phase 0 already asks for the project type. Change S gives application
and hybrid projects a structure for their application-shaped code. It
adds no coding rule. The guidance lives in the system-design template,
where the structure is decided.

| Project type | Organizing idea | Top-level names in `src/<package>/` |
|---|---|---|
| ML/data (pipeline) | A run moves data through stages | Stage names: `parse/`, `extract/`, `merge/` |
| Application | An actor takes actions | `core/`, `use_cases/`, `adapters/`, `main.py` |
| Hybrid | An application starts or reviews pipeline work | A stage-named pipeline package, plus use cases that call it |

### Edits

1. **`templates/system-design.md`.** Add a `## Use cases` section after the
   Module table. Application and hybrid projects fill it. ML/data
   projects delete it.

   | Actor | Action | Use-case module | Ports it owns | Adapters | Delivery edge |
   |---|---|---|---|---|---|

   The section guidance says:
   - `core/` holds business rules. It imports no framework, driver or
     model SDK.
   - A use case owns its ports, in its own vocabulary. An adapter
     implements a port.
   - Add a port only for a second implementation, a useful fake, or an
     important test boundary. Otherwise the use case calls the adapter
     directly, and the design records the event that would justify a
     port.
   - A delivery edge (a route, a UI callback, a CLI command) parses
     input, calls one use case, and maps the result.
   - One composition root per process selects and wires the adapters.
   - In a hybrid, the pipeline keeps its stage-named package. The
     application calls it through use cases.

   The existing edge-module sentence gains: "In an application, an edge
   module is an adapter behind a port that a use case owns."
2. **`skills/design-project/SKILL.md`**, Phase 3. Name the Use cases
   section in the list of sections to fill. The skill is at its ceiling,
   so the edit removes as many words as it adds.
3. **`skeletons/app-slice/`** (new). One tested vertical slice for the
   action "approve a held item":

   ```text
   skeletons/app-slice/
   ├── src/app/
   │   ├── core/policy.py              # can_approve(item, user) -> Decision; pure
   │   ├── use_cases/ports.py          # ItemStore Protocol, owned by the use case
   │   ├── use_cases/approve_held_item.py
   │   ├── adapters/database/sqlite_store.py   # implements ItemStore
   │   ├── adapters/api/routes.py      # parse, call the use case, map the result
   │   └── main.py                     # create_app(store): the composition root
   └── tests/
       ├── unit/          # policy and use case, with a fake store
       ├── contract/      # one test set run against the fake and the SQLite store
       └── api/           # the route and its error mapping, on a temporary database
   ```

   Flow sketch for one request:

   ```text
   POST /items/{id}/approve
     → adapters/api/routes.py: approve(id, version)
     → use_cases/approve_held_item.py: ApproveHeldItem.run(id, version, user)
         → ItemStore.load(id)                      (port)
         → core/policy.py: can_approve(item, user)
         → ItemStore.save_approval(item, audit)    (port; one transaction)
     ← result or named error → HTTP status
   ```

   The call crosses three files from the route to the policy: route,
   use case and policy. The port adds no hop at run time.
   `skeletons/README.md` and the repo template's `README.md` point to
   the slice for projects that enable the `web` module.
4. **`docs/process-map.md`**: section 1, Phase 3, gains the Use cases
   section. Mark it `(v1.13 S)`.

### How Changes R and S connect

A process notebook observes an external system and records its
responses (Change R). In an application, production puts that system
in an adapter behind a port (Change S). The port's contract test
replays the recorded responses. An authentication flow (E8) is the
first expected case.

## Decisions

| # | Decision | Rejected alternative | Trigger to revisit | Supersedes |
|---|---|---|---|---|
| D1 | The process notebook is step 1b inside the build task. | A separate exploration-mode task before the build task. It costs a full loop for one notebook. | The notebook's question is open-ended (a choice of method or model). Then use an exploration task, as now. | None |
| D2 | The notebook imports nothing from the project package. | A notebook that imports production code. It broke within one week in project A (E6). | Review finds a process notebook that duplicates more code than it explains. | None |
| D3 | Notebook and production connect through saved stage outputs, not imports. | No link. A self-contained notebook then drifts from production with no signal. | Parity tests fail often for reasons that do not matter. | None |
| D4 | Open live checks become plan Preconditions. | A spec validator that refuses a spec with open checks. It duplicates the human's spec review and the Phase 4 check. | A plan starts with an open live check that nobody listed. | None |
| D5 | `notebooks/` moves to the core folders of the repo template. | Keep it in the `ml` module. Then an application project cannot hold a process notebook without the `ml` module. | None expected. | D12 of the 2026-12-12 repo-template spec, which left `notebooks/` out of the core folders |
| D6 | Change S adds no coding rule. The guidance goes into the system-design template. | New rules in `rules/common/coding-style.md`. Depth budget, Partition wide and Failure sorting already cover most of course D's candidate rules. | Review finds business logic in a delivery edge twice after Change S lands. | None |
| D7 | The application slice is a separate skeleton, `skeletons/app-slice/`. | Put it in the repo template's `src/`. Every pipeline project would then receive application folders. | `/new-project` gains module-aware copying (repo-template follow-up 2). Then the slice can become the `web` module's content. | None |
| D8 | The slice uses FastAPI and the standard-library `sqlite3`. | SQLAlchemy, as course D's example does. It adds a dependency that the slice does not need. | A project adopts the slice and needs an ORM for migrations. | None |
| D9 | The Phase 1a and Phase 3 edits to `design-project` are net zero in words. | Raise the 2,500-word ceiling. Chimera's budget rule says a skill argues about its ceiling, never about its triggers. | None. | None |

**Decisions that are the human's call:** D1 (a new step in the loop),
D7 and D8 (a new skeleton and its dependencies), and the HARD-GATE
amendment in Change R. The project owner proposed the process notebook
and approved its shape on 2026-12-13. The owner approved D7 and D8 on
2026-12-13.

## Deferred (each with its trigger)

| Candidate | Source | Trigger to bring it back |
|---|---|---|
| Import-boundary contract (`import-linter` or a test) | Course D, candidate rule 8 | Review finds business logic that imports a framework or driver in an application project |
| Code reviewer walks every rules checklist | Project A improvement doc 2026-10-20, Change 30 | Rules keep being broken and merged after this spec lands |
| Refuse before the first durable write | Same doc, Change 28 | A half-made run occurs again |
| Append-only Decisions rows | Same doc, Change 29 | A Decisions row is rewritten after approval again |
| Preservation contract for structure-only tasks | Same doc, Change 31 | A chain of refactor commits runs outside the loop again |
| Script that folds documents at Step 0b | All three projects: stale specs and hand-offs | Step 0b (v1.12 P) misses a stale document in a project that has v1.12 |
| Target-engine verification gate | Project A, findings 2026-10-22 | A suite against the target engine goes unrun while local tests pass |

## Validation

1. **Pressure scenario `change-33-process-notebook.md`.** Walk
   `designing-tasks` on two tasks. Use the current text, then the new
   text.
   - Task 1: "ingest packages from a storage container with a service
     principal". Pass: the agent presents a brief before it writes a
     spec, and the spec has an Evidence section with a live checks
     table.
   - Task 2: "add a CRUD endpoint on an existing table". Pass: the agent
     does not open a notebook.
2. **Pressure scenario `change-34-use-cases.md`.** Walk `/design-project`
   Phase 3 for a hybrid project and for an ML/data project. Pass: the
   hybrid design fills the Use cases table, and the ML/data design
   deletes the section.
3. **Budgets.** `python3 tests/check-skill-budgets.py --enforce` passes.
4. **Repo template.** `uv run pytest` passes in
   `skeletons/repo-template/`, including the moved `notebooks` case.
5. **App slice.** `uv run pytest` passes in `skeletons/app-slice/`. The
   contract tests run the same cases against the fake and the SQLite
   store.

## Implementation order

1. Change R, repo template: move `notebooks/` to core; update the test
   and `AGENTS.md`.
2. Change R, skills: `process-notebook.md`, the `designing-tasks` edits,
   the Promotion Rule sentence, the Phase 1a edit. Update the process
   map in the same commit.
3. Pressure scenario `change-33`.
4. Change S: the system-design template section and the Phase 3 edit.
   Update the process map in the same commit.
5. Change S: `skeletons/app-slice/` with its tests, and the README
   pointers.
6. Pressure scenario `change-34`, the budget check, and a CHANGELOG entry
   under `[Unreleased]`.

One commit per step. Conventional Commits. No committed file names a
source project or its organisation.

## Done when

- [ ] A build task that meets the trigger produces a brief, a process
      notebook with kept outputs, a findings file, fixtures, and a spec
      Evidence section. Pressure scenario `change-33` shows it.
- [ ] A task that does not meet the trigger opens no notebook (same
      scenario).
- [ ] Open live checks appear as plan Preconditions.
- [ ] The Promotion Rule names stage outputs as acceptance criteria.
- [ ] The system-design template has the Use cases section. Pressure
      scenario `change-34` shows it filled for a hybrid and deleted for
      ML/data.
- [ ] `skeletons/app-slice/` passes its tests.
- [ ] The skill budgets pass, and the process map matches the skills.
