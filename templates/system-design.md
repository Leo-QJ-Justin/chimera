# {{PROJECT_NAME}} — System Design

> Modules and their contracts. The loop designs features *within* these
> module interfaces; changing one is a genesis-level decision (new ADR).
> This document says what the system is. The ADRs say why it is that and
> not something else; never restate their reasoning here.
>
> Written in Simplified Technical English (ASD-STE100 register). Domain
> nouns match the PRD Terms table exactly; every name the design adds is
> a row in Concepts.

{{This design realizes {{grain}}, enforces {{immutability policy}}, and
supports {{downstream consumers}} per `project/technical-requirements.md`.
Values match the TRD verbatim. Delete this line when no TRD exists.}}

## Concepts

{{The solution vocabulary: every name the design introduces that the PRD
Terms table does not hold - entities, identifiers, stages, statuses,
value shapes, tables. Code, storage, config, telemetry and diagrams use
these names exactly. One row per concept; one concept per name; Avoid
lists the synonyms ruled out.}}

| Concept | Kind | One per / changes when | Owner | Meaning | Avoid |
|---|---|---|---|---|---|
| {{name}} | {{entity \| identifier \| stage \| status \| shape \| table}} | {{one per ___ / changes when ___}} | {{the module that creates it}} | {{what it is}} | {{rejected synonyms, or blank}} |

{{Fill each kind this way:
- identifier: what it identifies, and when a new one is issued. Two
  scopes never share one identifier.
- stage: a role the same values play at a point in the flow. A stage is
  not a new shape unless a later module relies on a guarantee the
  earlier shape lacks.
- status: the entity it applies to, what it guarantees, and one value
  per entity at a time - a list of codes is a shape, not a status.
  Processing completion, the decision on an item, and data quality are
  separate statuses; none implies another. A rule that sets one status
  from another (five failed tries reject a package) is stated with its
  owning module.
- shape: one owning module. Other modules use it and never redefine it.
  The main value each stage produces is its own shape row; a decision
  or verdict refers to that value, it does not contain it.
- table: what one row means, including rows for items that never reach
  the working tables, and the one module that writes it.
Module names are names the design adds too. A module is named for its
responsibility and never reuses a concept's name: a `run` identifier and
a `run` module cannot both exist.}}

## Module table

{{When `project/walkthroughs/system-map.html` exists, link to it here and
in Data flow. The map owns the parts, their connections and the
walkthroughs: this table then keeps only the columns the map does not
hold (outputs contract, determinism), and Data flow keeps only the
safeguards.}}

| Module | Responsibility | Inputs | Outputs | Depends on | Determinism |
|--------|----------------|--------|---------|------------|----------|
| {{name}} | {{one clear purpose}} | {{shapes named in Concepts}} | {{shapes named in Concepts}} | {{modules}} | {{deterministic \| probabilistic}} |

{{Each external system - a bucket, a model API, a database - sits behind
one edge module, and no other module calls it. In an application, an
edge module is an adapter; when a use case owns a port for it, the
adapter implements that port. Alternative
implementations of one step (two conversion engines) are peer modules
behind one contract, and one module selects between them.

The Determinism column decides what can be tested. If a module's output
can be unit tested, it is deterministic. If it depends on domain
judgment, tradeoffs, or incomplete context, it may stay probabilistic.
Every probabilistic module names the output contract that checks it and
what the system does when the contract breaks — a contract that does not
fail closed is not a contract. Delete the column when nothing in the
system is probabilistic.}}

## Use cases

{{Application and hybrid projects fill this section. ML/data projects
delete it. One row per action that an actor or another system asks the
application to perform.}}

| Actor | Action | Use-case module | Ports it owns | Adapters | Delivery edge |
|---|---|---|---|---|---|
| {{who asks}} | {{verb + object}} | {{use_cases/<action>.py}} | {{port names, or none}} | {{one per port, or the adapter called directly}} | {{route, UI callback or CLI command}} |

{{Fill it this way:
- The application package's top-level names are `core/`, `use_cases/`,
  `adapters/` and `main.py`.
- `core/` holds business rules. It imports no framework, driver or
  model SDK.
- A use case owns its ports, in its own vocabulary. An adapter
  implements a port.
- Add a port only for a second implementation, a useful fake, or an
  important seam. Otherwise the use case calls the adapter
  directly, and this section records the event that would justify a
  port.
- A delivery edge (a route, a UI callback, a CLI command) parses input,
  calls one use case, and maps the result.
- One composition root per process selects and wires the adapters.
- In a hybrid, the pipeline keeps its stage-named package. The
  application calls it through use cases.}}

## External interfaces

{{The contract with the outside. The module table above holds the
internal contracts. Flag any endpoint whose latency profile makes a
synchronous call unwise.}}

| Interface | Method | Purpose | Auth | Sync/Async |
|---|---|---|---|---|
| {{name}} | {{verb + path}} | {{what it is for}} | {{scheme}} | {{which}} |

## Data flow

{{A mermaid flowchart. Note where exploration (notebooks) reads from and
what production writes. Show what runs once per invocation and what
runs per item. Repeated and branched work is sequential unless a stated
requirement forces parallel work; name that requirement with its
numbers. Mark where each transaction commits. Draw configuration,
evidence and measurement beside the main path.

Below the diagram, list each safeguard the flow carries - lock, retry
limit, idempotency key, transaction - with the failure it prevents. The
failure is one the stated deployment allows, and its damage would go
unnoticed or cannot be undone; a loud, recoverable failure gets no
safeguard until it is observed. State whether two invocations can
overlap under the stated schedule and run time, and what prevents or
tolerates it. Each safeguard and each other mechanism beyond the
simplest model (retry limits, attempt or version tables, review
queues, caches) is a question for the project owner, listed with the
failure it prevents and the simpler design it replaces.

ASCII arrows are correct only for a single linear
chain; anything that branches or rejoins becomes unreadable as text.}}

```mermaid
flowchart LR
  ingest[ingest] --> validate[validate]
  validate --> features[features]
  features --> train[train]
  features --> serve[serve]
  train --> report[report]
```

{{Schedules and run cadences are a mermaid `gantt` chart in the same
way. Delete either block if the project has no such structure.}}

## Repo layout

{{Where things live: pipeline code vs notebooks/ vs project/ vs docs/ vs tests/.}}

## AI properties

{{Delete this whole section unless the system has a model, embedding, or
retrieval component. "None" is a recorded decision throughout — a blank
line is a gap. Never state a model name, context window, or price you
cannot ground: mark the assumed figure `[assumed — verify]` and say what
to check.}}

### Memory

| Layer | Decision |
|---|---|
| Within-request context | {{what enters the window, and the eviction rule}} |
| Cross-turn / session | {{store, retention, what is kept and what is summarised}} |
| Long-term / user | {{what persists, and the deletion path}} |
| Caching | {{prompt cache, semantic cache, or none}} |

{{State the privacy consequence of everything that persists.}}

### Evaluation

| Layer | What | Metric | Cadence |
|---|---|---|---|
| Offline | {{golden set}} | {{task-specific metric}} | {{pre-release}} |
| Online | {{production sample}} | {{quality and drift signal}} | {{continuous}} |
| Human | {{review loop}} | {{agreement rate}} | {{scheduled}} |

{{Name the metric specific to this system. "Accuracy" is a failed
section. State the minimum viable golden-set size and who realistically
produces it — evaluation plans die on the second question, not the
first.}}

### Cost

{{Show the arithmetic. A total without its working is not an estimate.}}

1. **Unit assumptions** — {{tokens per request, requests per period,
   $/1M input and output tokens, infrastructure line items. Mark every
   price `[assumed — verify]`.}}
2. **Calculation** — {{the formula, visibly}}
3. **Range** — {{low / expected / high, where the spread reflects volume
   uncertainty, not vendor discounting}}
4. **Dominant driver** — {{the single line item worth optimising first,
   and the one lever that moves it}}

{{Without volume figures, give a cost per 1,000 requests instead of a
total, and raise the volume question in the PRD's open questions. If this
estimate undermines a model decision already recorded, set that ADR's
status to `accepted, under challenge` and name this document.}}

## Risks

{{4-6 rows, ranked by expected cost. At least one is non-technical:
adoption, data access, ownership, or regulatory. The detection signal is
the load-bearing column — a mitigation with no detection signal is a
hope. Where a roadmap gate row checks the risk, name that row as the
signal.}}

| Risk | Likelihood | Impact | Mitigation | Detection signal |
|---|---|---|---|---|
| {{what goes wrong}} | {{low/med/high}} | {{low/med/high}} | {{what reduces it}} | {{what tells you it is happening}} |

## Open questions

{{Unresolved items — each should become an ADR or an exploration task.}}
