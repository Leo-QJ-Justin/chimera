# Chimera vocabulary

One meaning per term, across skills, agents, templates and rules. A
skill that needs one of these concepts uses the name here; a term in the
Avoid column is not used for that concept.

## Code design

| Term | Meaning | Example (`skeletons/app-slice`) | Avoid |
|---|---|---|---|
| **Module** | Any chunk of code with an outside and an inside: a function, class or package. | `use_cases/approve_held_item.py` | component, unit, service |
| **Interface** | Everything a caller must know to use a module: names, types, invariants, ordering, error modes. | `approve_held_item(...)` and what it raises | boundary |
| **Implementation** | The code inside a module, which callers need not know. | the body of `approve_held_item.py` | |
| **Port** | An interface the core defines for something outside it. | `use_cases/ports.py` | |
| **Adapter** | A concrete thing that plugs into a port or the outside world. | `adapters/database/sqlite_store.py`, the in-memory fake | |
| **Seam** | A module interface where tests observe behavior or swap implementations without reaching inside. | the item-store port, where tests swap in the fake | boundary |
| **Hypothetical seam** | A port with one adapter; it earns its place only when a second (production and test, or two backends) exists. | a store port with only the SQLite adapter | |
| **Deletion test** | Imagine a layer deleted: if its complexity vanishes it only forwarded; if it reappears in each caller it pays rent. | | |
| **Mock drift** | A double that returns, raises or writes what the real dependency never would. | a mock SDK returning `{"ok": True}` where the real one returns a 202 response | |
| **Edge** | Where outside data enters the system or values cross between modules; validated once there. | `adapters/api/routes.py`, the HTTP edge | boundary |
| **Hop budget** | Answering "what does this code do" takes about one file; every hop a reader makes pays rent. | route → use case → policy → store is 4 hops | depth budget, deep/shallow module |
| **Deterministic boundary** | The line between code tested exactly (transforms, schemas, joins) and outputs judged by metrics (model quality). The one use of "boundary". The system design's `Determinism` column marks each module's side. | feature transforms vs model accuracy | bare "boundary" |
| **Value forms** | The task-spec element that gives each value's one representation, not only its type. | `item_id`: UUID string, never empty | Interfaces, as a section name |
| **Transaction scope** | What commits together or not at all. | approve and audit log in one transaction | transaction boundary |
| **Scope** | What a project or task covers and what it leaves out. | "pilot sites only" | scope boundary |
| **Limit values** | Test inputs at the ends of a range. | 0, 1 and the maximum item count | boundary cases |
| **Decision limits** | What an agent decides alone and what it returns as a question. | a profiler drops a constant column, asks about a truncation | "The Boundary" |

## Where terms live in a project

| Table | Holds | Lives in |
|---|---|---|
| Terms | Domain words a requirement or stakeholder uses, with an Avoid column | the PRD, `project/requirements.md` |
| Concepts | Every name the design introduces, with kind, grain, owner and an Avoid column | the system design, `project/design.md` |

A project keeps no separate glossary file: these two tables are its
vocabulary.

## Writing

| Term | Meaning | Avoid |
|---|---|---|
| **Pointer** | Text in an agent's context that names material elsewhere and says when to reach it: a skill description, a `CLAUDE.md` line, a `Load when` line. | trigger list |
| **Completion criterion** | The checkable condition that ends a step. | "until understood" |
| **Leading word** | One word the model already knows that stands for a whole behavior: *tight* loop, *red* test. | |
| **No-op** | A sentence that changes nothing compared with the model's default behavior. | |
| **Sediment** | Stale text that settles because adding feels safe and removing feels risky. | |
| **Confusion cause** | One of the eight reasons a message fails its reader, checked by `explaining-clearly`. | |
| **Content layer / style layer** | What the reader is given (`explaining-clearly`) and how each sentence is built (`writing-in-ste`). | |

## Process

| Term | Meaning | Avoid |
|---|---|---|
| **Grilling round** | One message asking, numbered, every question whose prerequisites are settled; each with a recommendation worded so "yes" accepts it. Format home: `designing-tasks` Step 3. | one question at a time |
| **Three-gate test** | A decision becomes an ADR when it is hard to reverse, surprising without its context, and a real trade-off. Applied at `finishing-a-branch` Step 0b. | |
| **Design it twice** | Two or three parallel subagent designs of one public interface, each under a different constraint, compared before the partner picks. Home: `designing-tasks/design-aids.md`. | |
| **Logic demo** | A pure module plus one double-click HTML page where the partner runs a rule; approved walkthroughs become test cases. | |
| **Prototype branch** | `prototype/<name>`: throwaway design code, never merged; its verdict goes in Decisions. | spike, for this |

### Levels of work

| Term | Meaning | Avoid |
|---|---|---|
| **Feature** | One capability that spans several roadmap rows. | epic |
| **Feature spec** | The record of a feature: problem, solution, new FRs, seams, decisions, rows. Template: `templates/feature-spec.md`. | PRD, for this |
| **Row** | One roadmap entry: one branch, one PR, one task spec (or brief). Under `/run-feature`, one merge into the integration branch instead of one PR. | ticket, story |
| **Task spec** | The record `designing-tasks` writes for a row with no feature spec above it. | bare "spec" where both occur |
| **Plan task** | One step of an implementation plan; ends in one green commit. | task, where a row is meant |
| **Integration branch** | `feature/<slug>`: where `/run-feature` merges a feature's reviewed rows; it reaches main as one PR. | |
| **Frontier** | The units whose blockers are all done: under `/run-feature`, rows whose Depends on rows have merged; under `/wayfinding`, open unassigned tickets whose blockers are closed. | ready queue |
| **Wayfinding map** | A `wayfinding:map` issue indexing one foggy effort: Destination, Notes, Decisions so far, Not yet specified, Out of scope. Each decision lives in the draft destination document, not on the map. Home: `skills/wayfinding`. | roadmap, for this |
| **Decision ticket** | A child issue of a map holding one question; typed `research`, `grilling`, `prototype` or `legwork`. It settles a decision, never ships code. | row, ticket, where a row is meant |
| **Destination** | The document a map ends in: a feature spec, or the genesis set. | |
| **Row note** | The short record of a row under an approved feature spec: the decisions the feature spec left open. Written by delta design. | task spec, for this |

### Issue tracker

The labels and mapping are defined once, in `templates/issue-tracker.md`;
`project/issue-tracker.md` holds a project's copy.

| Term | Meaning | Avoid |
|---|---|---|
| **Tracker recipe** | `project/issue-tracker.md`: how this repository does each operation the skills name. | |
| **`task` / `spike` label** | A build-mode row / an exploration-mode row, as an issue. Inside the loop the names stay build and exploration. | story |
| **Milestone** | One roadmap phase. | sprint |
| **Parent issue** | One feature; its rows are sub-issues. | epic, where the tracker has none |
| **Expand-contract** | A shared-interface change split across rows: add the new form, migrate each consumer, remove the old form. Home: `designing-tasks/breaking-down.md`. | big-bang rename |
| **Triage route** | Where `/triage` sends an outside issue: new row, Amendment, bug, needs info, or wontfix. | |
| **Brief** | The contract posted on a triaged issue: current and desired behavior, interfaces, Done when, out of scope; no file paths. | agent brief, ticket description |
| **Rejection record** | `project/out-of-scope/<concept>.md`: why a requested concept is not built, and every issue that asked. | |
| **Questionnaire** | A document that collects the facts a decision waits on from the one person who holds them; answered copies live in `project/research/`. | survey |
| **Subagent execution** | Phase 4 run by one implementer subagent per plan task, each reviewed before the next; the main agent is the controller. Home: `start-task/subagent-execution.md`. | SDD |
| **Ledger** | `plans/<task-slug>.ledger.md`: each task's completion, fix rounds and rulings; what a resumed controller trusts with `git log`. `/run-feature` adds a feature ledger, `plans/<slug>.feature-ledger.md`: one line per row with its state. | progress file |
| **Ruling** | A decision the controller makes without the partner, logged as `Ruling: what - why - cost if wrong`. Never for a must-ask item. | |
| **Vertical slice** | A row or plan task that delivers one behavior through every module it needs, tested end to end. | horizontal layer, module-by-module rows |
| **Walking skeleton** | Row 1: the thinnest input-to-output path through every module, tested end to end. ML: the whole pipeline on a sample, with a baseline. | |
| **System map** | `project/walkthroughs/system-map.yaml` and the page built from it: the one home for a design's parts, connections, walkthroughs and findings. | living system model, architecture diagram |
| **Walkthrough** | One case followed step by step through a design, to an ending. Each step can say what the system does, what a person sees and what the data looks like. Not a *walk*, which runs a pressure scenario. | user journey, trace |
| **Mockup** | A throwaway, clickable page with made-up data that shows what each person sees at a step. | prototype, where production code is not meant |
| **View** | One of the drawings of a design that correct each other, each on its own tab of one page: always the system map; the mockup, the actor table or a drawing of the project's own where the design needs it. | |
| **Actor table** | Every state a case can be in against every person: what they see, can do, and what happens if they do nothing. Built from the system map. | actor view, permissions matrix |
| **Finding (design)** | A flaw a walkthrough showed, with its fix and what the fix follows from, or its question. Entries live in the system map, not in `project/findings/`. | issue, bug |

## Optimization

Terms of `/optimize` and the scenario set in `docs/testing/pressure-scenarios/`.

| Term | Meaning | Avoid |
|---|---|---|
| **Scenario** | One pressure-scenario file: tags, Setup, numbered pass condition. The unit of analysis: adding data means adding scenarios. | test case, eval |
| **Item** | One numbered line of a scenario's pass condition; `06.2` is item 2 of scenario 06. Items in one scenario are correlated and never counted as independent. | assertion |
| **Walk** | One fresh agent run of one scenario under one text version; the walker never sees the pass condition. | trial, where a walk is meant |
| **Observation** | One item's verdict on one walk: HOLD, FAIL or UNCLEAR, from a blind scorer. | |
| **Arm** | The text version a walk used in a comparison: `baseline` or `candidate`. | |
| **Split** | A scenario's role: `train` (proposer and screen), `validation` (guard), `test` (read once per run). Fixed in front matter by a seeded, surface-stratified draw. | |
| **Trial** | One edit to instruction text, screened, guarded, then kept or reverted. | experiment, where one trial is meant |
| **Run** | One `/optimize` invocation: one run file, one branch, one objective. | |
| **L** | Load-weighted words per task: Σ weight × words over the files a weights file lists. | token count |
| **Guard** | The keep-or-revert decision on validation walks: rule a per item, rule b on the paired scenario difference against the margin. | |
