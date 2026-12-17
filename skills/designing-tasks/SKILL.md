---
name: designing-tasks
description: Use before any task-level creative work - building a feature or pipeline, adding functionality, or framing an analysis or experiment - explores intent and design before implementation
---

# Designing Tasks

Turn a task into an approved design through natural collaborative dialogue.

<HARD-GATE>
Do not implement, code, or open a notebook before presenting a design and
receiving approval. A process notebook opens after its brief is approved
(step 1b); a design aid's prototype is throwaway code on its own branch.
</HARD-GATE>

## Checklist

You MUST create a todo for each item and complete them in order:

1. **Explore context** — read the request or roadmap row, relevant files,
   docs, and recent commits. Read affected modules in system design. If a
   roadmap `Realizes` entry names PRD requirements, re-present each one's
   enumerated content for item-level confirmation; an ID is not consent.
   - **Check every premise about the data.** "X never prints Y", "every Z
     carries W" is a claim. Check pinned data and cite supporting instances
     or the counterexample. Verify external facts against their authority
     before making a ruling.
   - **Workflows, models and names:** if the task adds or reshapes one,
     load [shaping-workflows.md](shaping-workflows.md) now.
   - **Step 1b, process notebook:** if the task depends on an unobserved
     external system or adds or reshapes a staged process, load
     [process-notebook.md](process-notebook.md) now.
2. **Determine mode** — confirm build | exploration (set at /start-task);
   it decides what Step 4 produces.
3. **Grill in rounds** — on purpose, constraints, success criteria. A
   round asks, numbered in one message, every question whose
   prerequisites are settled; a question that depends on an answer waits
   for the next round. Each is `❓ Qn - title` then `➡️ recommendation`,
   worded so "yes" accepts it; multiple choice only for a closed choice.
   Look facts up yourself (a subagent for more than a quick lookup); ask
   only decisions. When an answer uses a word that conflicts with Terms or
   Concepts, or states behavior the code contradicts, say so next round.
   Write each settled decision into the task spec's Decisions as it lands.
   When the open decisions outrun one sitting, offer `/wayfinding`.
4. **Propose 2-3 approaches** — with trade-offs; lead with your
   recommendation and reasoning. YAGNI ruthlessly: start from the
   simplest model; each mechanism beyond it names what forced it.
   - **Design aids:** for a public interface that is hard to change, a
     rule your partner must try, or a UI, load
     [design-aids.md](design-aids.md) now.
5. **Present the design** — use sections scaled to complexity; confirm each.
   Present rules per *Approve Against Cases, Not Prose*.
6. **Write the design doc** — `project/specs/YYYY-MM-DD-<topic>.md`, commit it.
7. **Self-review** — check placeholders, consistency, scope, ambiguity, and
   any flow sketch against the hop budget. Then run:
   - **Instance check:** every statement of the form "the data does /
     never does" carries an instance citation — file, section, page, or
     a count over the pinned set. One without is a placeholder.
   - **Enforcement check:** every sentence of the form "X cannot
     happen", "X addresses no unit", or "X is never emitted" names its
     validator or test. Without enforcement, enforce it or move it to
     Decisions with a false-making trigger. Fix inline; no re-review.
   - **Vocabulary check** (shaping-workflows.md), when it was loaded.
8. **User review gate** — "Spec written and committed to `<path>`. Please
   review before we write the implementation plan." Wait. Make requested
   changes.
9. **Transition** — invoke chimera:writing-plans. Nothing else.

## Mode Fork (what Step 4-6 produce)

**Build mode — task spec:**
- Behavior: what it does, observable outcomes, edge cases. Where the row
  names requirements, identify each realized `FR-N`; its *Done when* lines
  are acceptance criteria unless explicitly renegotiated. Any aggregate
  ships with its failing or differing instances: identity, expected,
  observed, verdict, and a stated cap, from the same code.
- Value forms: exact inputs/outputs; if `project/design.md` exists, name
  touched modules and honor their I/O contracts. **A type is not a form:**
  state each value's one representation, two or three inputs mapping to it,
  and its source rule. `str` is a type; "lowercase ISO-639-1, from the
  request header" is a form. This binds fixtures, expected output, config,
  stored columns, and labelled data.
- Seams: the module interfaces the tests observe or swap, each with what
  the test checks there. Confirm them with your human partner before
  approval: tests written against the wrong seam test the wrong thing.
  Under a feature spec, list the inherited seams and ask for any new one.
- Error handling and testing approach (per chimera:test-driven-development)
- Flow sketch (required when the task adds or reshapes modules or a
  workflow): a short diagram tracing one input through named functions
  and files, answering shaping-workflows.md's questions. If a call
  exceeds the project's hop budget, justify every hop or flatten it.
  The default is two files per call: a point that calls for
  justification, not a target.
- Safeguards (when the task adds, keeps or removes one): per
  shaping-workflows.md.
- Decisions: every judgment call the task spec makes, listed as *decision /
  rejected alternative / trigger to revisit / supersedes*. *Supersedes*
  names what it replaces or "none"; Step 0b consumes it.
- Evidence (when step 1b ran): notebook, findings, fixtures, and the live
  checks table.

**Exploration mode — research brief:**
- Question: what are we trying to learn?
- Hypothesis: what do we expect and why?
- Data: which sources, which snapshot will be pinned
- Method: how we'll test the hypothesis; evaluation metric and guard
  metric, inherited from the PRD when present. A brief cites no FRs.
  Every aggregate ships with its failing or differing instances: identity,
  expected, observed, verdict, and a stated cap, from the same code
- **Decision line (mandatory): "What result would change what decision?"**
  A brief without this line is incomplete — it is the single guard between
  research and wandering.

If the task came from `project/roadmap.md`, reference its row number in the
doc header.

## Scope Check

Run it after step 2. If the task spans several deliverables that land as
separate PRs ("build the pipeline and dashboard"), it is a feature, not a
row; if unsure, ask it first. Write a feature
spec from `templates/feature-spec.md` into
`project/specs/YYYY-MM-DD-<feature>.md`: problem, solution, new FRs,
seams, decisions, and the rows that realize it. Confirm seams as for a
task spec. Split it into rows per
[breaking-down.md](breaking-down.md). On approval, copy its FRs into
`project/requirements.md` and its rows into `project/roadmap.md`, and
publish them per breaking-down.md where a tracker exists; each
row then gets delta design. A feature of three or more rows can run
under `/run-feature` instead of row by row.

**Delta design:** a row under an approved feature spec gets a row note,
not a full task spec: it inherits the feature's seams and decisions.
Steps 1, 3, 7 and 8 apply; steps 4 to 6 do not, because the feature spec
chose the approach. Confirm the row's seams and Done when lines; grill
only the decisions it left open; write them as Decisions in
`project/specs/YYYY-MM-DD-<row>-note.md`, which cites the feature spec.

## Decisions That Are the Human's Call

A Decisions section records judgment calls — but recording is not
consent. Some decisions must be asked as an explicit question (checklist
item 3) before the task spec is written, never only recorded:

- Any heuristic placed in a correctness path: a fail-closed gate, a
  value-deciding rule, or acceptance fallback. The human chooses it or an
  honest alternative. If accepted with a revisit trigger, probe outside
  the sample and name one concrete wrong input. "A wrong case found in
  review" is not a trigger. The entry is incomplete without that case.
- Any renegotiation of a requirement's stated scope.
- Adding a mechanism the coding rules do not require (lock, retry,
  audit, cache, queue, table, layer), with the failure it prevents;
  removing a safeguard. A mechanism the model proposes is still the human's call.

Litmus: if a reviewer could plausibly say "this cleverness does not
belong in a correctness path," the human decides at design time.

## Approve Against Cases, Not Prose

A rule described only in words is not reviewable. Before writing the task spec:

- **A rule is presented as a worked example.** A comparator, matcher,
  ranker, canonical function, parser, or ordering is a table of three or
  more real inputs traced to outputs. A request for an example means the
  prose already failed.
- **A bulk artifact is produced one unit first.** Where a task produces
  many fixtures, migrations, generated configs, labels, or pages, produce
  one. List the judgment calls it forced that the interface did not cover,
  and get rulings before the rest are produced.

## Design for Isolation (build mode)

Each unit has one purpose and a defined interface: behavior, use, and
dependencies. Internals must change without breaking consumers.

## Common Rationalizations

| Excuse | Reality |
|--------|---------|
| "The task is obvious, skip to code" | Obvious tasks hide assumptions. The design can be five sentences — write them. |
| "Questions slow us down" | One wrong assumption costs more than five questions. |
| "I'll design as I implement" | That's implementation-first with narration. Design, approve, then build. |
| "The brief can come after a quick look at the data" | The quick look IS analysis. Brief first (chimera:exploring-reproducibly). |
| "The Decisions section records it, that's enough" | Recording is not consent. A heuristic in a correctness path is asked as a question, not filed. |
| "The spec describes the rule clearly" | A rule is understood through its cases. Show three real inputs traced to their outputs. |
| "It's the same judgment 18 times, just do them all" | Then one unit costs nothing and surfaces every choice before it is applied 18 times. |

## Terminal State

Invoke only chimera:writing-plans next. Do not implement or open a notebook.
