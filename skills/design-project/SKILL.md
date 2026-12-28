---
name: design-project
description: Design a new project - PRD, architecture, system design, and roadmap - before any code exists
argument-hint: "[one-line project idea | blank]"
disable-model-invocation: true
---

# /design-project

**Input**: $ARGUMENTS — where the host does not substitute this token, the
input is the text typed after the command.

Project genesis: the altitude above the loop. Produces the documents
`/start-task` consumes. Ask in grilling rounds (chimera:designing-tasks,
Step 3); get approval at each gate. All genesis artifacts are committed.

**The genesis-vs-loop decision rule (apply throughout):**

> If an experiment could settle it, don't settle it by argument — record it
> as a constraint and send the choice into the loop as an exploration task.
> If changing it later means rewriting infrastructure, settle it at genesis.

Model-family selection is the canonical loop-side decision; pipeline
orchestration is the canonical genesis-side one.

## Phase 0 — TYPE

Ask two questions in one round:
1. Project type: **application** | **ML/data** | **hybrid**?
2. Does a repo already exist for this? (If yes, Phase 5 just commits docs.)

Ask a third only when an authoritative document corpus already exists —
prior design notes, audits, an execution roadmap, a ratified architecture:

3. **Brainstorm** or **distill**? Distill converts the corpus into the
   genesis artifacts; it does not re-litigate decisions the corpus already
   settled. Every approval gate below still applies — distillation changes
   the input, not the discipline.

## Register

Write every genesis document per chimera:writing-in-ste. Each one opens
with the register line that skill specifies. Run the rewrite pass before
each approval gate, never after: a document approved in one register and
rewritten in another is a second document that nobody approved.

## Phase 1 — DISCOVER

Brainstorm the idea conversationally — the problem, who it's for, who
consumes the output, what success looks like, in grilling rounds; write
each settled decision into the draft as it lands. Consumer discovery
is conversation, not profiling; it happens here, because Phase 1b reads
the answer. When the open decisions outrun one sitting, or hang on
answers nobody has yet, offer `/wayfinding` with genesis as its
destination.

## Phase 1a — DATA-CONTACT SPIKE

When the project consumes an existing corpus or artifact format (files,
exports, logs, an API's real responses) or runs against an existing
system (identity, network path, target engine), the PRD waits for a
data-contact spike. Skip this phase when neither exists.

1. Pin the sample set.
2. Locate the priority authority: the business document (reportout,
   charter, PRD draft) that field priorities will be judged against.
   If none exists, your human partner names priorities explicitly;
   priorities are never invented by the profiler.
3. Dispatch the `corpus-profiler` agent with the pinned set, the
   authority document, and the downstream decisions the profile must
   ground. Review its report and script; you commit both (subagents
   never commit).
4. Close any evidence gaps the report flags as decision-blocking (a
   targeted inspection of unreadable items, a missing population join)
   before writing the brief.
5. Write the decision brief from the profile per the "From profile to
   brief" recipe in chimera:writing-comparative-reports. Close it per
   the evidence-closure rule: each adopted finding ends as evidence →
   constraint → implications, or "no design consequence." These
   constraints are the input to Phase 1b.
6. The PRD (Phase 1c) is written against the brief. Observed counts
   freeze into test fixtures for the later build tasks. State
   explicitly: the report records observations, the tests state the
   contract — a deliberate divergence between them is a documented
   decision, not drift.

## Phase 1b — BIND

Convert the evidence into commitments. Take the constraints from the
data-contact spike's closure section and the business intent from the
Phase 1 brainstorm. For each commitment, write one entry:

**evidence → constraint → implications for the next phase.**

Commitments come in three kinds:

1. **Format and input requirements.** What submissions the system
   accepts; what is out and handled by explicit workaround instead of
   system complexity.
2. **Scope.** Which subset of the observed variation the
   pilot commits to supporting; what is deferred, with its trigger.
3. **The persistent model** — when its trigger fires, invoke
   chimera:persistent-model-discovery and produce
   `project/technical-requirements.md`. Untriggered: one line in the PRD
   ("Persistence: mutable state, single user, resets acceptable"), no
   file.

An entry whose implications name no design consequence is a finding,
not a commitment; it stays in the spike report. A commitment that waits
on facts only another person holds (a data owner, an operator) goes to
`/questionnaire`; it stays open until the answers are in
`project/research/`.

**Ordering:** Phase 1b needs two inputs that must exist first — the
spike's evidence and the brainstorm's answer to "who is this for and
who consumes the output." Phase 1b precedes PRD *writing*, not the
discovery dialogue. Sequence: brainstorm → data-contact spike → BIND →
PRD.

**Self-check before presenting** — fix inline, no re-review:

1. **Traceability** — every commitment traces to a spike finding or a
   brainstorm statement.
2. **Dispositions** — every violator of a format or scope commitment
   has a disposition.
3. **TRD citations** — the TRD, when present, cites the BIND entries
   it realizes.

**Approval gate:** your human partner approves the commitments before
the PRD is written. The PRD then cites them; it does not re-litigate
them.

## Phase 1c — PRD

First, when the idea has several parts, people who act on it, or data
that changes on the way, run chimera:walking-through-designs on one real
example. Sketch the map from the Phase 1 brainstorm, the Phase 1a brief
and the approved commitments; in distill mode, from the corpus. Keep it
rough: people, main steps and simple screens, no modules, which Phase 3
designs. Little is agreed yet, so expect more questions than fixes. Its
fixes and answered questions go into the PRD; each walkthrough's ending
is a candidate *Done when*.

Fill the type-matched PRD template into `project/requirements.md`, written against
the Phase 1a brief and the Phase 1b commitments:

- Application → [prd-app.md](../../templates/prd-app.md)
- ML/data → [prd-ml.md](../../templates/prd-ml.md) (CRISP-DM phases
  1-2: business understanding, data understanding, constraints)
- Hybrid → both templates' sections, merged (product shell + ML core)

**Distill mode only:** the PRD opens with a precedence header — the
ordered list of source documents, and the rule that these genesis docs
win where sources disagree. Without it, a stale audit and a fresh ADR
carry equal weight for the next reader.

**Self-check before presenting** — fix inline, no re-review:

1. **Substance** — cut any section that drives no decision.
2. **Done-ness** — every FR carries at least one testable *Done when*;
   no unmeasurable adjective survives ("gracefully", "reasonable",
   "user-friendly").
3. **Scope honesty** — every inference tagged `[ASSUMPTION]` and listed
   in the index; every omission stated in Non-goals rather than left for
   the reader to infer.
4. **ID integrity** — FR IDs unique and contiguous.
5. **Register** — the STE pass is run and the Terms table covers every
   term in the document that is not common English. "Required",
   "essential" and "mandatory" name exactly the values whose absence
   stops the system from accepting the thing being described; a value
   the business wants but whose absence stops nothing gets a different
   word. This is a word-choice check, not a design step — where a TRD
   exists, its acceptance table carries the unit and the source.
6. **Commitments** — every commitment the PRD's "Commitments realized"
   section cites exists in Phase 1b's output; no FR contradicts a
   commitment. Run this in the same pass as the ID check.

**Approval gate:** your human partner approves `project/requirements.md` before
Phase 2.

## Phase 2 — ARCHITECTURE

Tradeoff discussion. Every decision records pros / cons / alternatives /
decision, saved as ADRs in `project/adr/NNN-<slug>.md`.

- Application: stack, module interfaces, integrations, hosting.
- ML/data: data stack, pipeline orchestration, batch vs streaming, serving,
  experiment tracking, data versioning — plus modeling **constraints only**
  (latency, interpretability, compute budget, candidate approaches). The
  model choice itself is a loop-side exploration task, per the decision
  rule.

- Systems with a model component — of any project type — additionally
  decide: model and tier, embedding model with the chunking it implies,
  retrieval store, and orchestration framework or none. Judge the store
  on three axes only (expected corpus size, filtering and metadata needs,
  operational burden the team can absorb) and under roughly 100k vectors
  state whether no dedicated store is correct. Justify a framework by
  what it removes, not by what it offers, and name the lock-in and
  debugging cost it brings. Memory, evaluation, and cost are properties
  of the whole system, not decisions — they land in Phase 3.

Each ADR carries four fields beyond the four above:

- **Status** — `proposed` (a spike settles it), `accepted`,
  `accepted, under challenge` (a later ADR contests it; name that ADR),
  or `superseded by NNN`. A live disagreement stays visible; silence is
  not resolution.
- **Tier** — the reversal cost, which is the build-order argument.
  Tier 1: adopt before the first roadmap row, unrecoverable later.
  Tier 2: adopt before the second consumer. Tier 3: reversible, recorded
  for completeness. Or: permanent constraint.
- **Reversal cost**, one line in Consequences — cost to reverse × chance
  of reversal × chance the project still exists then. This arithmetic is
  what separates a day-one decision from speculative generality.
- **Confidence** — `[High]`, `[Moderate — depends on X]`, or
  `[Low — verify before committing]`.

Two consolidation patterns keep the directory readable: small reversible
technology choices go in **one table ADR**, one row each, not one file
each; and deliberate shortcuts go in a **debt register ADR**, reviewed at
every gate row.

When `project/technical-requirements.md` exists, record a one-line Tier-1
ADR: "Persistent model per `project/technical-requirements.md`; reversal
cost: schema migration with data backfill." The persistent model is one
interlocking design and the TRD is its one home; the ADR is the pointer
that keeps the decision index complete — never two competing homes.

Every deferral — a debt-register entry, a deferred roadmap item, a future
improvement — is written as **trigger condition → change → unlock**. A
deferral with no trigger is a wish, and it never gets revisited because
nothing tells you when to look. Name one thing that would be
over-engineering today and correct at ten times the scale.

**Self-check before presenting** — fix inline, no re-review:

1. **Alternatives** — every decision names the option it beat, and why.
2. **Confidence varies** — if every tag reads `[High]`, the tradeoffs
   were not examined. Uniform confidence across a set of decisions is a
   claim nobody can hold.
3. **Forced components** — every component ties to a stated requirement.
   Remove the ones that do not.
4. **Triggers** — every deferral carries its trigger condition.
5. **TRD pointer** — when a TRD exists, the one-line Tier-1 ADR
   pointing at it exists.

## Phase 3 — SYSTEM DESIGN

Fill [system-design.md](../../templates/system-design.md) into
`project/design.md`: the Concepts table, the module table, use
cases (application and hybrid), external interfaces, data flow, repo
layout, risks, open questions.

Concepts comes first because every later section uses its names. It
holds each name the design adds to the PRD's domain terms: identifiers
with their grain, stages, statuses with their guarantee, shapes with
their owning module, and tables with the meaning of one row.

The `Determinism` column marks each module deterministic or probabilistic
and decides what can be tested; every probabilistic module names the
output contract that fails closed. Drop the column when nothing in the
system is probabilistic.

Systems with a model component also fill the **AI properties** section —
memory in four layers, evaluation in three, and cost with its arithmetic
shown. These are properties of the whole system, which is why they sit
here and not in an ADR. Delete the section for every other project.

Data flows and module pipelines are mermaid `flowchart`; schedules are
mermaid `gantt`. ASCII arrows are correct only for a single linear chain,
and repo layout stays a text tree.

When `project/walkthroughs/` exists, update the map to this design and
walk every walkthrough again; the design document links to the map
instead of repeating its parts.

**Self-check before presenting:** the STE pass is run; every domain
noun matches the PRD Terms table; every other name in the document has
a Concepts row, and no name - module names included - has two rows or
two meanings; names that share a root word (run, source, attempt,
version, candidate) keep one meaning per root or carry qualifiers;
processing outcome, item decision and quality are
separate status rows; module inputs and outputs name Concepts shapes; each
table has one writing module and each shape one producing module; each
external system has one edge module; the data flow shows per-item scope,
transaction commits, and a reason for any parallel work; each safeguard
names the failure it prevents, and each mechanism beyond the simplest
model is listed for your human partner's decision, not recorded as
decided; and
when a TRD exists, the preamble's grain, immutability policy, and
consumers match the TRD verbatim.

**Approval gate:** your human partner approves before Phase 4.

## Phase 4 — ROADMAP

Derive `project/roadmap.md`:

```markdown
# Roadmap

> A slipped gate beats a false-green gate.

| # | Task | Mode | Realizes | Depends on | Status |
|---|------|------|----------|------------|--------|
| 1 | <task> | build | FR-1, FR-3 | - | pending |
| 4 | Gate: <what must hold> | exploration | - | 1-3 | pending |

Critical path: 1 → 3 → 4 → 7.
Parallel: rows 2 and 5 depend on nothing in the path above.
```

`Realizes` carries the PRD requirement IDs the row delivers, so a task
inherits its acceptance criteria instead of restating them. Rows that
realize no requirement — spikes, infrastructure, every exploration row —
carry `-`; an exploration task answers a question rather than delivering
a capability, and citing an FR there is false precision.

**Gate rows** sit after the rows they gate. Each is an exploration row
whose deliverable is a written go/no-go note in `project/findings/`, naming what was
checked and what the result permits. A gate with no written note did not
happen. The two footer lines cost three lines and answer the questions
every session opens with: what is blocking, and what can run now.

- Rows are vertical slices. Row 1 is a walking skeleton: the thinnest
  input-to-output path through every system-design module, tested end to
  end; it realizes the FR its path carries. Each later row adds one
  behavior across the modules it touches, usually one FR. A row never
  builds one module alone; a module interface it changes goes in its
  plan's Contract Changes.
- ML/data: row 1 runs the whole pipeline on a small sample and scores a
  baseline. Later rows then compile CRISP-DM phases 3-6 — data
  preparation → build rows; modeling → exploration rows (stopping rules will come from the PRD
  metrics); evaluation → inside the exploration rows; deployment → build
  rows via the promotion rule. Modeling rows inherit both the ML metric
  and the guard metric as their stopping-rule inputs.

Order the rows and quiz your human partner on their size and edges per
[breaking-down.md](../designing-tasks/breaking-down.md).

**The roadmap is a queue, not a plan**: rows carry no specs or task
breakdowns — each row later gets its own `/start-task` run with full
discipline. Reorderable; outcomes insert and remove rows.

A row states the question or deliverable, the decision it settles, its
mode, and its dependencies. It does **not** prescribe the method, the
comparator, the metric shape, or the file layout: those are the design
phase's to propose and your human partner's to approve. A row that
carries a method is a spec that skipped its approval gate. Where a
hand-off or an earlier session holds a proposal, the row cites the note
that holds it as an input, and the design phase weighs it.

## Phase 5 — SCAFFOLD

**ML/data and hybrid projects:** scaffold from the ML Pipelines skeleton
at [skeletons/ml-pipelines/](../../skeletons/ml-pipelines/) — read
[skeletons/README.md](../../skeletons/README.md) for the contracts and the
scaffolding steps (copy the self-contained tree → rename `src/PROJECT/`
→ set the pyproject name), and the scaffold's own README for the full
rename checklist. Confirm the trainer default (`configs/trainer/`) and
split protocol with your human partner from the PRD's scope. The
system-design repo layout should have been drawn from the skeleton tree
in Phase 3.

Then invoke `/new-project` (it will detect the existing docs and fill the
project CLAUDE.md from them). If the repo already existed, just commit the
genesis docs: `git add project/ && git commit -m "docs: project genesis - prd,
architecture, system design, roadmap"`.

If `/new-project` wrote `project/issue-tracker.md`, publish the roadmap
rows per breaking-down.md step 3, on your human partner's yes.

Close by pointing at the first roadmap row: "Genesis complete. Start with
`/start-task` on row 1."
