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
