# Chimera improvement plan — code-generation guidance (v1.12)

> Written in Simplified Technical English (ASD-STE100 register): short
> sentences, active voice, simple tenses, one meaning per term.
> Audience: an agent updating the chimera plugin, with no context of the
> source project. Each change names its target files, gives the edit,
> and states a self-contained rationale.

## Provenance

The source is a set of refactoring rounds on one private project run
under chimera: a batch pipeline that ingests source packages, prepares
document context, makes two extraction calls, resolves their outputs,
and publishes working records. The project is not available to the
implementing agent. The events below describe it generically.

The project owner wrote a recommendation from these rounds on
2026-10-30. A design session on the same date checked each proposal
against the chimera rules and skills, drafted the edits, and tested
each draft with a blind walk (see *Validation*). The project owner
ruled on three questions during that session; the rulings are
Decisions D1 to D3.

| ID | Observed event |
|---|---|
| E1 | Refactors made each function smaller, but the operation became harder to follow. Setup, iteration, registration and completion of one batch sat in separate forwarding helpers. |
| E2 | Responses, traces and reports each defined the same token counters independently. |
| E3 | `run_id` meant one invocation in one module and one item's processing in another. An evaluation field named `run` held an observed value. |
| E4 | Equivalent resolved values had three models: one before persistence, one after an eligibility check, one inside a write wrapper. |
| E5 | A selected input stored its key directly and inside its metadata, and a validator checked that the two agreed. An artifact stored authoritative values plus a filtered view that the values reproduce. |
| E6 | The pipeline carried writer-coordination and replay mechanisms. The deployment is a scheduled single writer. Removing them needed care, because transactions, invocation exclusivity, immutable evidence and failure records still had to stay. |
| E7 | Tests pinned the module location of private helpers and failed on each refactor without catching a bug. |
| E8 | Diagrams drew a result collection as a transformation step, drew per-item steps as if they ran once per batch, and drew sequential calls as parallel branches. Overview prose, tables and diagrams restated one another. |
| E9 | Several names referred to the same values with no distinction, and one name identified several scopes. |

## The organizing principles (read before the changes)

**Principle 1 — readability is the places a reader visits.** It is not
the length of a function. A layer that only forwards its arguments adds
a place and no behavior. A long linear function that shows its whole
lifecycle needs no extra place. E1 is this failure.

**Principle 2 — one concept, one name, one home.** Each concept has one
name across code, storage, config, artifacts and telemetry, and one
authoritative representation. A name that means two things, two names
that mean one thing, and two stored copies of one value all cost the
reader a translation. E2, E3, E4, E5 and E9 are this failure.
Similar-looking values that answer different questions stay separate;
the principle consolidates meaning, not resemblance.

**Principle 3 — start from the simplest model; a safeguard earns its
place.** A design starts from a sequential loop, plain values and one
representation per concept. A safeguard enters when its failure was
observed, or when the current deployment allows the failure and its
damage would go unnoticed or cannot be undone. A loud, recoverable
failure waits until it is observed. E6 is this failure in both
directions: speculative mechanisms were added, and their removal risked
the transactions that the deployment still needed.

**Principle 4 — documents outside the code are made current once, at
the finish.** Docstrings, comments and stage headings are code and move
with it. An overview, README, system design or diagram is updated once,
at finishing-a-branch Step 0b, against the code that merges. A later
task in the same branch can change the same behavior again, so earlier
updates are wasted. E8 is the document half of the failure.

## Where the edits land

All paths are relative to the chimera repository root. Do not edit the
plugin cache under `~/.claude/plugins/`.

| File | Changes |
|---|---|
| `rules/common/coding-style.md` | J |
| `rules/common/documentation.md` | K, P |
| `skills/designing-tasks/SKILL.md` | L |
| `skills/writing-plans/SKILL.md` | M, P |
| `skills/verifying-before-done/SKILL.md` | N |
| `skills/test-driven-development/writing-good-tests.md` | N |
| `agents/code-reviewer.md` | O, P |
| `skills/finishing-a-branch/SKILL.md` | P |
| `skills/finishing-a-branch/post-loop-paths.md` | P |
| `docs/process-map.md` | L, M, P |
| `docs/testing/pressure-scenarios/` | one file per change, J to P |
| `CHANGELOG.md`, `.claude-plugin/*.json` | release 1.12.0 |

The letters continue from the v1.10 improvements (A to I).

## Change J — coding rules: lifecycle, meaning, grain, safeguards

**Target:** `rules/common/coding-style.md`. **Edit:** replace the file
with the text in *Appendix 1*.

What changes:

1. *Depth budget* states one rent rule: behavior of its own, a
   transaction or invariant it owns, or a second caller. It adds:
   readability is the places a reader visits; never extract a step
   only to shorten its caller. (E1)
2. *Duplicate horizontally* defines a peer: an alternative behind one
   contract. Types that only share fields are not peers. (E2)
3. New section *One home per meaning*: one authoritative
   representation per concept; store a value once and derive the rest;
   a second stored copy states its reason; never keep two copies to
   check that they agree; a second type over the same fields needs a
   guarantee a caller relies on, and then wraps or narrows the shared
   type. (E2, E4, E5)
4. New section *Name by meaning and grain*: one name per concept across
   code, storage, config, artifacts and telemetry; the grain test "one
   of these per ___, changes when ___"; names describe content, not
   producer or consumer; a status names its entity and its guarantee;
   a public rename is a compatibility decision. (E3, E9)
5. *Orchestrators are sequencers* states that sequencing control flow
   (loops, precondition checks, early exits, cleanup, failure policy)
   belongs in the sequencer. A variant is selected once, by a selector
   beside the peer implementations. The loop over items is visible in
   the owner when anything is recorded per item. (E1)
6. *Partition wide* separates independent behavior, variation points,
   infrastructure access and invariant owners, and keeps coupled
   lifecycle steps together. (E1)
7. *Failure sorting* adds a log line to "labels match epistemics" and
   adds the safeguard entry condition (Principle 3). (E6)
8. The checklist gains four items and restates the rent rule.

**Rationale.** The rules load in every session of every project. They
are the place that shapes code as the agent writes it. The previous
text had no rule for vocabulary, stored duplicates or safeguard entry,
and its sequencer rule ("no domain branches anywhere inside it") let an
agent move ordinary loops and cleanup into wrappers.

## Change K — documentation rules: headings, vocabulary, diagrams

**Target:** `rules/common/documentation.md`. **Edit:** replace the file
with the text in *Appendix 2*. Change P adds the section *Keeping
documents current* in the same file.

What changes:

1. A comment states a reason at a decision point, or names a stage of a
   multi-stage workflow. Stage headings are numbered only when a stage
   must run before the next. A comment claims only what its check
   established.
2. *Register* adds: an overview describes the current system; operator
   migration steps live in a focused operational reference.
3. New section *Vocabulary*: documents use the code's names; a table is
   named together with the meaning of one row; a glossary defines a
   domain term with two senses, and code never uses one name in two
   senses.
4. New section *Overviews and diagrams*: each representation answers its
   own question; a diagram shows operations as nodes and values as edge
   labels, repetition scope, sequential or parallel execution,
   containment apart from transformation, and supporting information
   beside the main path. No change needs a diagram.

**Rationale.** E8. The previous rule "never narrate the code" also
prohibited the stage headings that make a long lifecycle function
navigable, so it worked against Change J.

## Change L — designing-tasks: concepts, lifecycles and safeguards before helpers

**Target:** `skills/designing-tasks/SKILL.md`. **Edit:** apply the diff
in *Appendix 3*.

What changes:

1. Step 1 adds *Read the existing vocabulary*: find the existing term and
   representation (PRD Terms table, system-design names, then code,
   storage and config) before a new name, model or status is proposed.
2. Step 4 states the simplest-model start (Principle 3).
3. Step 7 adds a *Vocabulary check*.
4. *Interfaces* classifies each new or reshaped model: new values,
   lifecycle role, added identity, collection, or internal working
   result. Only new values earn a new schema.
5. *Flow sketch* also covers workflow changes. It answers four
   questions before helpers are proposed: entities, lifetimes and
   identifier grain; the owner of each lifecycle and loop; what commits
   together and what survives a failure; which errors stop one item,
   the invocation, or neither. A task that writes persistent state adds
   row grain, insert and update ownership, transaction boundaries, and
   the split of evidence, working state and decision history. The
   two-files-per-call default stays; crossing it calls for a
   justification, and it is not a target (Decision D4).
6. New spec element *Safeguards*: the entry condition, failure and
   assumption per safeguard, concurrency apart from partial failure,
   external writers as a deployment fact, audit scope, and removal of
   mechanisms whose assumptions changed.
7. *Decisions That Are the Human's Call* adds: removing a safeguard, or
   accepting less runtime detection (Decision D5).
8. *Design for Isolation* states that a test is not a second caller and
   that isolation never splits one workflow's steps across modules.
9. Five rows join *Common Rationalizations*.

**Rationale.** E1, E3, E4, E6, E9. The questions move the cost of a
wrong lifecycle shape or a duplicate model from a post-merge refactor to
the design review, where the human approves the shape before code
exists.

## Change M — writing-plans: contract changes

**Target:** `skills/writing-plans/SKILL.md`. **Edit:** apply the diff in
*Appendix 4*.

What changes:

1. The plan header gains a *Contract Changes* slot ("none" is valid).
2. A new section lists the surfaces a rename or representation change
   reaches, and the record each change carries: old and new meaning,
   the authoritative representation, a compatibility decision per
   public surface, terms left unchanged on purpose, and the proving
   tests. A compatibility decision for a surface read outside the
   repository is asked of the human before plan approval.
3. Historical formats adapt at one named reader boundary. The adapter
   keeps explicit choices that an artifact records, and records or
   refuses malformed entries. It never produces a success-shaped
   default. No repository-wide word replacement.
4. Self-review adds a *Contract map* check.

**Rationale.** E3, E5. A rename that changes only local names while the
storage, report and config still use the old word makes one concept
carry two names, which Change J prohibits.

## Change N — verification and tests: contracts and evidence limits

**Targets:** `skills/verifying-before-done/SKILL.md`,
`skills/test-driven-development/writing-good-tests.md`. **Edit:** apply
the diffs in *Appendix 5*.

What changes:

1. Four rows join the claims table: a renamed contract, a query on the
   target backend, a rendered diagram, and a readability claim.
2. Every verification report names the limits of its validation.
3. A placement test is a change detector unless the placement enforces a
   written architecture rule, which the test names.

**Rationale.** E7, E8. Passing tests are evidence of correctness. They
are not evidence that a rename reached every consumer, that a query
runs on the production backend, that a diagram renders, or that a
design is easier to read.

## Change O — code-reviewer: structure and vocabulary

**Target:** `agents/code-reviewer.md`. **Edit:** apply the diff in
*Appendix 6* (the stale-document parts belong to Change P).

What changes:

1. A *Structure and vocabulary* rubric of six inspection questions,
   MEDIUM by default and HIGH with a correctness risk. Each question
   is not a violation; the reviewer reports only concrete confusion,
   a correctness risk, or a conflict with the spec or rules.
2. For a structure finding, the Pre-Report Gate's failure mode is the
   reader's path, before and after the fix.
3. A false-positive entry: a rename to taste, and a missing diagram,
   are not findings.

**Rationale.** E1 to E9 reach the reviewer through the project rules
already. The rubric gives those rules a review form that the Pre-Report
Gate cannot discard for lack of a runtime trigger.

## Change P — documents are made current once, at Step 0b

**Targets:** `rules/common/documentation.md` (section *Keeping documents
current*), `skills/finishing-a-branch/SKILL.md`,
`skills/finishing-a-branch/post-loop-paths.md`,
`skills/writing-plans/SKILL.md` (Task Right-Sizing, self-review item 4),
`agents/code-reviewer.md` (stale-document list and output slot).
**Edit:** Appendix 2 for the rule; the diffs in Appendices 4, 6 and 7.

What changes:

1. The documentation rule states Principle 4.
2. Step 0b becomes *Bring the Living Documents Current*. It runs two
   walks: a build-mode walk of the branch diff for every document
   outside the code that describes changed behavior, then the existing
   Decisions walk. README joins the list of living documents.
3. The reviewer lists stale documents with the passage, in a new
   output section. The list is the starting point for Step 0b, not a
   finding. A stale docstring or comment is a finding.
4. Writing-plans folds docstrings and comments into each task, and
   leaves documents outside the code to Step 0b.
5. The Amendment path and the Step 0b dispositions list README,
   overview, diagrams and command examples, and state that their lists
   are examples, not bounds.

**Rationale.** E8, and Decision D3. Before this change no step asked
which documents describe the changed behavior; Step 0b walked only the
spec's Decisions.

## Decisions

| ID | Decision | Rejected alternative | Trigger to revisit | Supersedes |
|---|---|---|---|---|
| D1 | Integrate all proposals in full first; reduce scope in a second pass on this branch, with the human, before Step 0. | Trim each proposal to the budget headroom before it lands. | none | none |
| D2 | A safeguard enters when its failure was observed, or the current deployment allows it and its damage would go unnoticed or cannot be undone. A loud, recoverable failure waits. (Human ruling, 2026-10-30, refined after walk L.) | Enter only on an observed or certain failure: walk L showed this drops the transaction around related writes. | A loud failure costs more to recover than the safeguard would have cost. | none |
| D3 | Documents outside the code are updated once, at Step 0b; docstrings and comments move with each task. (Human ruling, 2026-10-30.) | Update documents in each task or commit. | A branch merges with a stale document that Step 0b missed. | "Fold setup, config, and docs into its deliverable" in writing-plans |
| D4 | Keep the two-files-per-call fallback as the point where justification starts, and add the qualitative rent rule. (Human ruling, 2026-10-30.) | Drop the number for judgment only. | A justified hop is refused only because of the count. | none |
| D5 | Removing a safeguard, or accepting less runtime detection, is asked of the human, not only recorded. | Record the removal in Decisions only. | none | none |
| D6 | The Python rules stay unchanged. | Add Python-specific forms of J. | none | none |
| D7 | Code names follow the PRD Terms table and system-design names where they exist; no new glossary mechanism. | A required glossary per project. | none | none |

## Validation

Each draft had a blind walk by a fresh agent session. The agent received
the draft files and a set of cases, with no expected answers. For each
case it gave a verdict, the deciding sentence, and a confidence (clear,
arguable or silent). Each arguable or silent case was traced to a
sentence, and the sentence was rewritten. The table records the walks.

| Walk | Draft | Cases | First result | After revision |
|---|---|---|---|---|
| J1 | coding-style | 22 | 14 clear, 8 arguable (caller-count rule in three forms; routing vs "no domain branches"; type guarantee answered twice; "peers" loophole; producer naming) | — |
| J2 | coding-style, revised | 11 (the 8 + 3 new) | 11 clear; 4 wording fixes | applied |
| K | documentation | 14 | 12 clear, 2 arguable (headings vs "never narrate"; conditional "when it would obscure") | applied |
| L | designing-tasks | 12 | entry condition "certain" contradicted the partial-failure sentence; external writers silent | applied (D2) |
| M–O | plans, verification, tests, reviewer | 18 | 13 clear, 5 arguable (who decides compatibility; adapter on malformed input; diagram "viewed" vs correct; structure findings dropped by the Pre-Report Gate) | applied |
| P | document timing | 10 | 5 clear, 5 arguable or silent (lists without README; no reviewer output slot; exploration mode silent; rationalization row licensed skipping the walk) | applied |

The walks were not re-run after the last revision of K, L, M–O and P.
The pressure scenarios for these changes carry `PASS (predicted).` until
a walk runs on the landed text.

## Budget state at approval

Word counts are `wc -w` on the tested drafts; the skill ceilings come from
`tests/check-skill-budgets.py`.

| File | Before | Draft | Ceiling |
|---|---|---|---|
| `rules/common/coding-style.md` | 436 | 1,129 | none (always loaded in projects) |
| `rules/common/documentation.md` | 216 | 620 | none (always loaded in projects) |
| `skills/designing-tasks/SKILL.md` | 1,145 | 1,874 | 1,300 |
| `skills/writing-plans/SKILL.md` | 911 | 1,209 | 950 |
| `skills/verifying-before-done/SKILL.md` | 632 | 744 | 700 |
| `skills/finishing-a-branch/SKILL.md` | 1,102 | 1,219 | 1,150 |
| `skills/test-driven-development/writing-good-tests.md` | 1,315 | 1,382 | 1,500 |

The full text fails `check-skill-budgets.py --enforce` and the build
bundle ceiling. Per D1 this is the expected state after the first pass.
The scope-down pass (implementation step 3) must make the check pass
before Step 0 of finishing-a-branch. Candidates the walks named first:
skill sentences that restate a rule file (hop justification, new-type
rule, entry condition), the safeguard prose in designing-tasks, and the
`Contract Changes` prose that a conditional sibling could hold.

## Process map

`docs/process-map.md` changes in the same commit as the skills:

- Section 2, designing-tasks: the flow sketch line adds the lifecycle
  questions, and a line adds the safeguard element and the vocabulary
  check (J, L).
- Section 2, writing-plans: add "plan carries ## Contract Changes for a
  rename or representation change" (M).
- Section 2, finishing-a-branch Step 0b: "documents the diff made stale
  are updated once, from the reviewer's list plus the diff walk; then
  every Decisions entry ..." (P).
- Section 4, Amendment path: its one commit is its Step 0b (P).

Mark new elements `(v1.12 J)` to `(v1.12 P)`.

## Pressure scenarios

Add `change-24` to `change-30` under `docs/testing/pressure-scenarios/`,
one per change J to P, in the shape the directory README states. Each
Setup uses the change's observed events. Each scenario records the blind
walk from *Validation* as evidence and carries `PASS (predicted).` with
an `**Evidence status:**` line until a walk runs on the landed text.
Add the rows to the README index.

## Implementation order

1. Land the full text of J to P, the process map and the pressure
   scenarios, one commit per change.
2. Run the existing checks: `tests/check-skill-budgets.py --report`,
   `tests/test-session-start.sh`, `tests/test-branch-nudge.sh`.
3. Scope-down pass with the human (D1): cut or move text until
   `check-skill-budgets.py --enforce` passes. Each cut names the walk
   case it may weaken.
4. Walk the scenarios on the landed text; set each verdict.
5. CHANGELOG entry and version 1.12.0.

## Appendix 1 — rules/common/coding-style.md (full text)

````markdown
# Coding style

Rules for structure and control flow, in any language.

## Depth budget

Answering "what does this code do" should take about one file. Every
layer pays rent: behavior of its own, a transaction or invariant it
owns, or a second caller. A layer that only forwards its arguments gets
inlined. Never extract a step only to shorten its caller: readability
is the number of places a reader must visit, not function length.

## Duplicate horizontally, never vertically

Near-identical sibling units - peer classes, one file per family - are
acceptable and often preferred. Peers are alternatives behind one
contract; types that merely share fields are not peers. Two mechanisms doing one job, or shared
behavior hidden up an inheritance chain, are defects. One mechanism per
concern, any number of copies across peers.

```
good:  TrainerA.fit()  TrainerB.fit()   # peers, each readable alone
bad:   BaseTrainer._fit_impl()          # one job, two places to read
       TrainerA overriding half of it
```

## One home per meaning

Each concept's value shape and rules live in one authoritative place;
reuse it rather than keep parallel models, calculations or mappings of
the same meaning. A value that several types carry with one meaning is
one type, not a set of peers. Consolidate meaning, not resemblance:
values or rows that look alike but answer different questions stay
separate.

Store an authoritative value once. Derive a second key or a projection
when it can be derived reliably. Persist a second copy only for
history, reproducibility, performance or an external contract, and say
which at the site. Never keep two copies just to check that they agree.

A second type over the same fields earns its place only when it carries
a guarantee a caller relies on, and then it wraps or narrows the shared
type rather than re-declaring its fields; a stage name alone earns
nothing. Never
replace that guarantee with checks repeated at each use site - one
check at the boundary that needs it is fine. A wrapper that adds
identity, such as `Saved(id, values)`, contains the shared type rather
than copying its fields.

## Name by meaning and grain

Distinct concepts get distinct names; one concept gets one name across
code, storage, config keys, artifacts and telemetry. A new term needs a
difference in values, identity, lifetime, authority or behavior;
otherwise use the established term. Qualify an overloaded term in any
scope where both meanings occur.

An identifier's name answers: there is one of these per ___, and it
changes when ___. `batch_id` (one per invocation) and `attempt_id` (one
per processing of an item; new on retry) never share a `run_id`.

Name a value type for what it holds, not for its producer or first
consumer.

A status names the entity it applies to and what it guarantees.
Processing completion, per-item decision and data quality are separate
statuses; none implies another.

Where compatibility keeps an old public name, state the mapping where
that name is read. Renaming a public contract is a decision - migrate,
accept legacy input, or break - not a cleanup.

## Orchestrators are sequencers

A pipeline or `run()` owns its lifecycle and reads as its flow diagram:
setup, iteration, completion and failure handling, visible in order.
Sequencing control flow belongs in it - loops, precondition checks,
early exits, cleanup, failure policy. Domain branches (`if kind == ...`)
and domain computation do not: a variant is selected once where it
enters, by a selector that lives beside the peer implementations it
chooses among, and the sequencer calls the selected implementation.

Where anything is recorded per item, the loop over items shows in the
owner; a bulk helper hides it unless bulk execution is itself a
required behavior or performance boundary.

Plain values cross boundaries, never config objects or source handles.
Domain objects never touch infrastructure - no trackers, no logging
sinks, no file paths.

## Partition wide, not deep

One home per concern, flat and predictable. A new capability gets a
sibling file, not a new layer. Separate independent behavior, genuine
variation points (peer implementations behind one contract),
infrastructure access, and operations that own an invariant. Keep
tightly coupled lifecycle steps together. Never create a boundary only
to spread lines across files.

## Declaration over inheritance

Behavior-determining attributes and the domain-method set live in the
concrete class's own body. Base classes hold abstract contracts and
shared measurement only. Enforce it with a contract test: each declared
name must appear in the concrete class's own namespace, never inherited
from an ancestor.

## Config is declared data

Declare defaults in code, beside what they configure. Config narrows or
disables; it does not carry behavior. Wire every knob: a switch that
changes nothing is worse than no switch at all.

## Failure sorting

- Paths that decide the correctness of numbers fail loudly. Refuse
  changed data, list the valid names when one is wrong, never guess a
  direction or substitute a default.
- Auxiliary systems - tracking, plotting, logging - warn and continue.
  A failed plot never kills a training run.
- Labels match epistemics. An estimate is not named a measurement, a
  heuristic is not named a rule, a partial result says so, and a
  log line claims only what its check established.
- Add a safeguard for a failure that has happened, or one the current
  deployment allows whose damage would go unnoticed or cannot be
  undone. A loud, recoverable failure waits until it is observed, and
  nothing is added for a deployment that may come later. Each safeguard
  names the failure it prevents and the assumption it relies on; one
  safeguard per failure per assumption. A cron schedule
  does not prevent overlapping runs; a lock against overlap names the
  overlap the deployment allows. Removing a runtime check names the failure it
  detected and either what detects it now or that the loss is accepted;
  passing tests and foreign keys do not detect the same failure. When an
  assumption changes, the mechanism, its tests and its claims go
  together.

## Before calling it done

- [ ] Every layer owns behavior, a transaction or an invariant, or has a
      second caller.
- [ ] No second mechanism for a job that already has one.
- [ ] Behavior-determining attributes are declared in the concrete class.
- [ ] Orchestrators contain no domain branches.
- [ ] Every config knob is read somewhere.
- [ ] Correctness paths raise; auxiliary paths warn.
- [ ] Names claim exactly what the values are.
- [ ] The lifecycle owner shows setup, iteration and completion.
- [ ] Each concept has one name and one authoritative representation;
      each identifier states its grain.
- [ ] Each stored copy or projection states its reason.
- [ ] Each safeguard names its failure and its assumption.
````

## Appendix 2 — rules/common/documentation.md (full text)

````markdown
# Documentation

## Docstrings

Google style. Summary line, blank line, then one to four plain sentences
of rationale only where the choice is non-obvious. Document Args,
Returns and Raises where they apply and nowhere else. Never restate a
type the signature already gives.

Module docstrings stay under 15 lines: what lives here, what does not.

## Comments

- State the reason, at the decision point. `clipped at 1.0 because the
  solver diverges above it` earns its line.
- Never narrate the code. A comment states a reason at a decision point
  or names a stage of a multi-stage workflow; one that restates the
  statement beside it is deleted.
- Stage headings let a reader find each stage of a workflow. Number them
  only when a stage must run before the next. A heading names its stage,
  never paraphrases the statements under it, and moves when the
  workflow changes.
- A comment claims only what the check beside it established.
- Never cite a document that does not ship with the code. No design doc
  titles, ticket numbers, or planning references in source.

## Register

Professional library voice: keep the rationale, drop the rhetoric. No
selling, no superlatives, no history of how the code came to be. An
overview describes the current system; migration steps an operator
must run live in a focused operational reference.

## Vocabulary

Docs, diagrams and tables use the code's names for its concepts. Name a
table together with what one row means: `decisions` - one row per item
decision, including items never saved. A glossary defines a term the
domain uses in two senses; the code never uses one name in two senses.

## Overviews and diagrams

A diagram shows order and scope, prose gives the rationale, a table
gives each value's or type's producer, consumer, lifetime, persistence
or invariant. Keep each one that answers its own question; cut one that
restates another.

A diagram:

- shows operations as nodes and the values passed between them as edge
  labels;
- shows repetition scope - what runs once per batch, what runs per
  item - and states whether repeated or branched work is sequential or
  parallel. A visual group does not execute a loop;
- separates transformation from containment: a collection contains its
  items, and a wrapper contains the same values plus identity. Neither
  is a transformation step;
- draws configuration, evidence and measurement beside the main value
  path, as side inputs and outputs;
- uses one notation throughout and explains any arrow or grouping that
  is not obvious.

Prefer an overview plus local detail to one diagram of every class.
No change needs a diagram.

## Keeping documents current

A document that describes code - an overview, README, system design,
diagram, command example - is current when the branch merges. It is
updated once, against the code that merges, not after each commit.
A branch that leaves a document describing behavior it changed is not
done. Docstrings, comments and stage headings are code and move with
it.

## Extension points

Every extension point names one home: where a new metric, plot, family,
or unit goes, and which contract it must satisfy. If a reader cannot
find that home from the docs, the docs are incomplete.

- [ ] Public callables have a summary line, plus rationale where the
      choice is non-obvious.
- [ ] No comment restates its code or cites a non-shipping document.
- [ ] Each extension point documents its one home.
- [ ] Workflow headings name stages and match the current flow.
- [ ] Docs and diagrams use the code's names; each table states what a
      row means.
- [ ] Each diagram shows repetition scope and separates containment
      from transformation.
````

## Appendix 3 — designing-tasks diff

````diff
--- a/skills/designing-tasks/SKILL.md
+++ b/skills/designing-tasks/SKILL.md
@@ -24,12 +24,24 @@
      carries W" is a claim. Check pinned data and cite supporting instances
      or the counterexample. Verify external facts against their authority
      before making a ruling.
+   - **Read the existing vocabulary.** Before proposing a name, model or
+     status, find the term and representation already used for the
+     concept: the PRD Terms table and system-design names where they
+     exist, then the code, storage and config around the changed
+     boundary. Note which values are authoritative and which are
+     projections. A new term or type names its difference in values,
+     identity, lifetime, authority, behavior or guarantee; otherwise the
+     design uses the existing one.
 2. **Determine mode** — confirm build | exploration (set at /start-task);
    it decides what Step 4 produces.
 3. **Ask clarifying questions** — one at a time, one per message; prefer
    multiple choice; focus on purpose, constraints, success criteria.
 4. **Propose 2-3 approaches** — with trade-offs; lead with your
-   recommendation and reasoning. YAGNI ruthlessly.
+   recommendation and reasoning. YAGNI ruthlessly: the recommendation
+   starts from the simplest model that meets the stated requirements -
+   a sequential loop, plain values, one representation per concept -
+   and every mechanism beyond it names the requirement or failure that
+   forced it.
 5. **Present the design** — use sections scaled to complexity; confirm each.
    Present rules per *Approve Against Cases, Not Prose*.
 6. **Write the design doc** — `docs/specs/YYYY-MM-DD-<topic>.md`, commit it.
@@ -42,6 +54,10 @@
      happen", "X addresses no unit", or "X is never emitted" names its
      validator or test. Without enforcement, enforce it or move it to
      Decisions with a false-making trigger. Fix inline; no re-review.
+   - **Vocabulary check:** every new term, model and status names its
+     difference from the existing one, and every identifier states its
+     grain. A class that cannot be told apart from an existing one in
+     plain words is a redundancy to resolve before anything consumes it.
 8. **User review gate** — "Spec written and committed to `<path>`. Please
    review before we write the implementation plan." Wait. Make requested
    changes.
@@ -60,12 +76,49 @@
   state each value's one representation, two or three inputs mapping to it,
   and its source rule. `str` is a type; "lowercase ISO-639-1, from the
   request header" is a form. This binds fixtures, expected output, config,
-  stored columns, and labelled data.
+  stored columns, and labelled data. For each new or reshaped model, say
+  whether it holds new values, plays a lifecycle role over existing
+  values, adds identity, collects items, or is an internal working
+  result. Only new values earn a new schema; a guarantee a caller relies
+  on earns a type that wraps or narrows the shared one.
 - Error handling and testing approach (per chimera:test-driven-development)
-- Flow sketch (required when the task adds or reshapes modules): a short
-  diagram tracing one input through named functions and files. If a call
-  exceeds the project's depth budget, justify every hop or flatten it. The
-  default is two files per call.
+- Flow sketch (required when the task adds or reshapes modules or a
+  workflow): a short diagram tracing one input through named functions
+  and files. Before proposing helpers, the sketch answers, omitting what
+  does not apply:
+  - the entities and their lifetimes, and each identifier's grain: one
+    per ___, changes when ___;
+  - which function owns each lifecycle and the loop over each repeated
+    unit of work;
+  - what commits together, and what survives a failure;
+  - which errors stop one item, the whole invocation, or neither.
+  For a task that writes persistent state, it also names each table's
+  row grain, who inserts and who updates it, and the transaction
+  boundaries, and it separates source evidence, working state and
+  decision history. A row that records an unsaved item's rejection is
+  not redundant because no working row exists.
+  If a call exceeds the project's depth budget, justify every hop or
+  flatten it. The default is two files per call: crossing it calls for a
+  justification, it is not a target. A hop is justified by behavior it
+  owns, a transaction or invariant, or a second caller - never by
+  shortening its caller.
+- Safeguards: the simple model carries none by default. A safeguard -
+  lock, transaction, retry, audit, validation - enters by the coding
+  rules' entry condition: its failure was observed, or the current
+  deployment allows it and its damage would go unnoticed or cannot be
+  undone. For each one the task adds, keeps or removes, name that
+  failure, the deployment assumption it relies on, and its owning
+  boundary. Reuse an existing mechanism that already gives the
+  guarantee. Concurrency and partial failure are separate failures: any
+  process can stop mid-write, so a single writer still needs atomic
+  writes where a half-finished write corrupts state. An external writer
+  to the same storage is a deployment fact: say whether its writes can
+  corrupt this task's rows and which constraint or audit detects it. An
+  audit of internally built state names the defect it detects, its
+  scope, and whether unrelated corruption blocks new work. Where the
+  task changes scope or deployment assumptions, list the mechanisms that
+  relied on the old ones; each is removed with its tests and claims, or
+  the spec says why it stays.
 - Decisions: every judgment call the spec makes, listed as *decision /
   rejected alternative / trigger to revisit / supersedes*. *Supersedes*
   names what it replaces or "none"; Step 0b consumes it.
@@ -102,6 +155,8 @@
   the sample and name one concrete wrong input. "A wrong case found in
   review" is not a trigger. The entry is incomplete without that case.
 - Any renegotiation of a requirement's stated scope.
+- Removing a safeguard, or accepting less runtime detection than the
+  code has now.
 
 Litmus: if a reviewer could plausibly say "this cleverness does not
 belong in a correctness path," the human decides at design time.
@@ -123,6 +178,10 @@
 
 Each unit has one purpose and a defined interface: behavior, use, and
 dependencies. Internals must change without breaking consumers.
+Isolation serves an owned invariant, a second production caller, or
+ownership; a test is not a second caller. It is not a reason to split
+one workflow's steps across modules: tightly coupled lifecycle steps
+stay readable together in their owner.
 
 ## Common Rationalizations
 
@@ -135,6 +194,11 @@
 | "The Decisions section records it, that's enough" | Recording is not consent. A heuristic in a correctness path is asked as a question, not filed. |
 | "The spec describes the rule clearly" | A rule is understood through its cases. Show three real inputs traced to their outputs. |
 | "It's the same judgment 18 times, just do them all" | Then one unit costs nothing and surfaces every choice before it is applied 18 times. |
+| "Smaller functions are easier to read" | Readability is the places a reader visits. A helper that only forwards adds a place. |
+| "It's a new stage, so it gets a new model" | A stage is a role over the same values. A new type needs a guarantee a caller relies on. |
+| "We run a single writer, so no transaction" | One writer removes concurrency, not partial failure. |
+| "We might scale out later, so add the lock now" | Add it when the deployment changes. A lock for a deployment that does not exist is a mechanism with no failure. |
+| "Tests pass, so the audit can go" | Tests check the code you ran; an audit checks the state you wrote. Name what detects the failure now, or ask. |
 
 ## Terminal State
 
````

## Appendix 4 — writing-plans diff

````diff
--- a/skills/writing-plans/SKILL.md
+++ b/skills/writing-plans/SKILL.md
@@ -68,6 +68,11 @@
 the one command that proves it is live NOW. "none" is a valid entry.
 /start-task Phase 4 runs these before Task 1.]
 
+## Contract Changes
+
+[Only when the task renames a concept or changes a shared
+representation; otherwise "none". See *Contract Changes* below.]
+
 ## Patterns to Mirror
 
 [The Pattern Grounding citations: category → file:line → one-line note]
@@ -126,7 +131,9 @@
 ## Task Right-Sizing
 
 A task carries one test cycle or experiment and can be reviewed alone.
-Fold setup, config, and docs into its deliverable; split where a reviewer
+Fold setup, config, docstrings and comments into its deliverable;
+documents outside the code are brought up to date once, at
+finishing-a-branch Step 0b. Split where a reviewer
 could reject one task but approve its neighbor. Each step is one action.
 
 **Bulk artifacts split at one unit.** Where a task produces many units of
@@ -137,6 +144,40 @@
 bending it: a reviewer genuinely could approve the first unit's rulings and
 reject the batch built on them.
 
+## Contract Changes
+
+A rename or representation change is complete only where every producer
+and consumer moved. Before Task 1, list each affected surface that
+applies; a change with no shared surface writes "none":
+
+- types, public functions, imports and module files;
+- tables, columns, constraints, foreign keys and queries;
+- serialized fields, report columns, generated schemas, artifact
+  readers and writers;
+- config keys, defaults, paths, command examples and deployment;
+- logs, telemetry, tests, docs and diagrams.
+
+For the change as a whole, record:
+
+- the old and new meaning, not only the old and new string;
+- the authoritative representation, and each derived value or retained
+  snapshot;
+- per public surface, the compatibility decision - migrate, accept
+  legacy input, or break - and any operator action. For a surface read
+  outside the repository, the decision is your human partner's, asked
+  before the plan is approved;
+- terms left unchanged on purpose, including different concepts that
+  share a spelling;
+- the tests that prove the exact output shapes and the preserved
+  behavior.
+
+Adapt a historical format at one named reader boundary. The adapter
+keeps every choice an artifact records explicitly, such as a selected
+subset. A malformed entry is recorded as invalid evidence or refuses
+the artifact; it never becomes a success-shaped default. Never replace
+a word repository-wide: archived records and historical evidence keep
+their names unless the spec names them.
+
 ## No Placeholders
 
 These are **plan failures** — never write them:
@@ -158,6 +199,9 @@
 2. **Placeholder scan:** search for the patterns above; fix them.
 3. **Consistency:** names/signatures/metrics in later tasks match earlier
    definitions exactly.
+4. **Contract map:** every surface listed under Contract Changes has a
+   task that moves it, a recorded reason it stays, or - for documents
+   outside the code - finishing-a-branch Step 0b.
 
 Fix inline. No re-review.
 
````

## Appendix 5 — verifying-before-done and writing-good-tests diffs

````diff
--- a/skills/verifying-before-done/SKILL.md
+++ b/skills/verifying-before-done/SKILL.md
@@ -47,6 +47,10 @@
 | Agent completed | VCS diff shows changes | Agent reports "success" |
 | Requirements met | Line-by-line checklist, from the realized `FR-N` *Done when* lines when a PRD exists | Tests passing |
 | "The analysis shows X" | Clean rerun reproduces the numbers, and the instances behind any aggregate can be listed | Numbers remembered from an earlier run; an aggregate with no listing |
+| Contract renamed or reshaped | Exact output at each producer and consumer in the plan's contract map; legacy and malformed inputs run through the adapter | The changed model's own tests |
+| Query works on the backend | Executed against the target backend | The SQL compiles |
+| Diagram correct | Rendered diagram viewed, and its nodes and edges checked against the code | A docs build that does not parse the diagram language |
+| "Simpler" or "easier to read" | The places a reader visits, before and after, named | Tests pass |
 
 ## Exploration Mode
 
@@ -91,7 +95,8 @@
 ## Key Patterns
 
 For regression tests, run with the fix, revert the fix and require failure,
-then restore and require success. For requirements, use the realized FR
+then restore and require success. Every report names the limits of its
+validation: what was not exercised, and why. For requirements, use the realized FR
 *Done when* lines when a PRD exists; otherwise use the plan.
 
 ## When To Apply
--- a/skills/test-driven-development/writing-good-tests.md
+++ b/skills/test-driven-development/writing-good-tests.md
@@ -45,6 +45,13 @@
 the decision: not `expect(MAX_RETRIES).toBe(5)` but "a failing call is
 retried 5 times and the 6th attempt never happens."
 
+**Placement is a change detector unless placement is the rule.** A test
+that pins which module a private helper lives in fires on every
+refactor and catches no bug. Assert where code lives only when that
+placement enforces a rule written in the system design or the project
+rules - a deterministic domain module never imports an infrastructure
+package - and name the rule in the test.
+
 **Behavior, not text.** Asserting that a script, skill, or config
 contains an exact line proves only that the source is the source. Run
 scripts against controlled inputs and assert outputs, side effects, or
````

## Appendix 6 — code-reviewer diff

````diff
--- a/agents/code-reviewer.md
+++ b/agents/code-reviewer.md
@@ -89,6 +89,9 @@
   finding (use logging).
 - **"Should add type hints"** in exploratory scripts/notebooks. Match the
   surface: pipelines yes, throwaway exploration no.
+- **Renames to taste and missing diagrams.** A name you would have
+  chosen differently is not a finding; a name with two meanings, or two
+  names for one meaning, is. No change needs a diagram.
 
 When tempted: "Would a senior engineer on this team actually change this in
 review?" If no, skip.
@@ -99,6 +102,13 @@
 nothing missing, nothing extra, nothing misunderstood? Check against the
 Global Constraints you were given.
 
+**Stale documents (not a finding).** List every document outside the
+code - overview, README, system design, diagram, command example - that
+still describes behavior this diff changed, with the passage. Documents
+are brought current after review, at finishing-a-branch Step 0b; your
+list is its starting point. Stale docstrings and comments are code, and
+are findings.
+
 **Security (CRITICAL):** hardcoded credentials; injection via string-built
 queries; user-controlled paths without sanitization; secrets in logs;
 missing auth on protected surfaces.
@@ -108,6 +118,30 @@
 nesting where early returns would flatten; mutation where the codebase is
 immutable-by-convention.
 
+**Structure and vocabulary (MEDIUM; HIGH where it creates a correctness
+risk).** Ask these where the diff adds or reshapes a workflow, a model
+or a name. Each is an inspection question, not a violation: report only
+concrete confusion you can explain, a correctness risk, or a conflict
+with the spec or the project rules.
+
+- Can the main operation be followed without chasing forwarding
+  helpers? Does each extracted operation own behavior, a transaction or
+  an invariant, or have a second caller?
+- Does each name keep one meaning across types, storage, config,
+  telemetry and docs? Do two names refer to the same values?
+- Does a new model hold new values or a guarantee a caller relies on,
+  and does it wrap the shared type rather than re-declare its fields?
+- Are transaction ownership, evidence preservation and per-item versus
+  whole-run failure policy clear?
+- Does each new safeguard name an observed failure, or one the current
+  deployment allows whose damage would go unnoticed or cannot be undone?
+- Do tests assert behavior and required invariants, and assert
+  placement only where placement is an architecture rule?
+
+For a structure finding, the Pre-Report Gate's failure mode is the
+reader's path: name the places a reader must visit, before and after
+the fix.
+
 **Test coverage of new behavior (HIGH) — prove it, don't count it.** "Each
 new function has a test" is satisfied by a tautological test. For each
 behavior the spec names as new: copy the tree to a scratch location
@@ -171,6 +205,10 @@
 End with:
 
 ```
+## Stale Documents
+
+<path>: <passage that still describes the old behavior>   (or "none")
+
 ## Review Summary
 
 | Severity | Count |
````

## Appendix 7 — finishing-a-branch and post-loop-paths diffs

````diff
--- a/skills/finishing-a-branch/SKILL.md
+++ b/skills/finishing-a-branch/SKILL.md
@@ -33,14 +33,26 @@
 Verify findings before acting. State the fix or counter-evidence; no blind
 implementation or performative agreement.
 
-## Step 0b: Fold Decisions Into the Living Documents
+## Step 0b: Bring the Living Documents Current
 
-After review fixes, walk the spec's Decisions before the suite so it covers
-the tree that merges.
+After review fixes, before the suite so it covers the tree that merges,
+do two walks.
 
-Mark each entry **task-local**, or rewrite the current statement and reason
-in its living document (system design, TRD, data model, CLAUDE.md, prompt
-contract). Living documents carry no amendment chains. A convention change
+**Documents the diff made stale (build mode).** Walk `git diff
+BASE..HEAD` and list every document outside the code that describes
+changed behavior: overview, README, system design, diagrams, command
+examples, config reference. Start from the reviewer's stale-document
+list; it is a starting point, not a bound. Update each against the code
+that merges, or state in your Step 0b report why it is still true. This
+is the one place documents are updated; earlier tasks leave them alone,
+so a later task's change is not written twice. Exploration changes no
+shipped behavior; a finding that changes a document's claim reaches it
+through its Decisions entry.
+
+**Decisions.** Walk the spec's Decisions. Mark each entry
+**task-local**, or rewrite the current statement and reason in its
+living document (system design, TRD, data model, README, CLAUDE.md,
+prompt contract). Living documents carry no amendment chains. A convention change
 also gives every artifact holding the old answer a disposition
 ([post-loop-paths.md](post-loop-paths.md)). Present no menu until each
 decision has a home; a home that needs your human partner's answer is
@@ -170,4 +182,4 @@
 | "The merged-result failure is probably flaky" | A failing merged result stops everything. Branch and worktree stay put while you investigate. |
 | "The base branch is obviously main" | Confirm the fork point or ask. Wrong-base merges are expensive to undo. |
 | "The notebook should ship with the pipeline" | Experiment code is archived, not merged as production. Promotion is a new build-mode task. |
-| "Every decision here is task-local" | Then Step 0b costs 30 seconds. Say it per entry; a blanket answer is the one that leaves fixtures holding a superseded convention. |
+| "Every decision here is task-local" | Then the Decisions walk costs 30 seconds; the document walk still runs over the diff. Say it per entry; a blanket answer is the one that leaves fixtures holding a superseded convention. |
--- a/skills/finishing-a-branch/post-loop-paths.md
+++ b/skills/finishing-a-branch/post-loop-paths.md
@@ -40,8 +40,10 @@
 already-integrated work, requested after the loop closed. No spec, no
 plan. Requirements: (a) tests move with the change; (b) every artifact
 that encodes the amended behavior moves in the same commit — the living
-documents (spec, PRD, system design, TRD), and also fixtures, labelled
-data, tests, prompts and generated configuration; a requirement label
+documents (spec, PRD, system design, TRD), README, overview, diagrams
+and command examples, and also fixtures, labelled data, tests, prompts
+and generated configuration; the lists are examples, not bounds. With no
+branch, the amendment's one commit is its Step 0b. A requirement label
 that no longer matches shipped behavior is stale, and so is a fixture.
 Micro-branch optional; full test suite before the merge or commit, as
 always.
@@ -65,7 +67,8 @@
 A decision that changes an established convention — the form or source
 of a value, an accepted rule — names every artifact that encodes the
 previous answer: fixtures, labelled data, tests, prompts, generated
-configuration. Each gets one of two dispositions:
+configuration, and documents such as the README - the list is examples,
+not bounds. Each gets one of two dispositions:
 
 - **moves in this branch** — the artifact is corrected here, in the
   same commit as the decision;
````
