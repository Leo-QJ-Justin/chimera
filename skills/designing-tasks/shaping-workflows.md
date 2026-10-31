# Designing Tasks — shaping workflows, models and names

> Sibling of `SKILL.md`. **Load when:** the task adds or reshapes a
> workflow, a data model, a stored table, an identifier, a status or a
> name. The questions below go into the spec's Interfaces, Flow sketch
> and Safeguards elements; the coding rules say what good answers look
> like.

## Read the existing vocabulary (Step 1)

Before proposing a name, model or status, find the term and
representation already used for the concept: the system design's
Concepts table for names the design introduced, the PRD Terms table for
domain terms, then the code, storage and config around the changed
boundary. Note which values are authoritative and which are
projections. A new term or type names its difference in values,
identity, lifetime, authority, behavior or guarantee; otherwise the
design uses the existing one.

## Interfaces: what each new model is

For each new or reshaped model, say whether it holds new values, plays a
lifecycle role over existing values, adds identity, collects items, or
is an internal working result. Only new values earn a new schema; a
guarantee a caller relies on earns a type that wraps or narrows the
shared one.

## Flow sketch: answer before proposing helpers

Answer each that applies:

- the entities and their lifetimes, and each identifier's grain: one per
  ___, changes when ___;
- which function owns each lifecycle and the loop over each repeated
  unit of work;
- what commits together, and what survives a failure;
- which errors stop one item, the whole invocation, or neither.

For a task that writes persistent state, also name each table's row
grain, who inserts and who updates it, and the transaction boundaries,
and separate source evidence, working state and decision history. A row
that records an unsaved item's rejection is not redundant because no
working row exists.

A hop past the depth budget is justified by behavior it owns, a
transaction or invariant, or a second production caller - never by
shortening its caller. A test is not a second caller. Isolation never
splits one workflow's tightly coupled steps across modules.

## Safeguards

The simple model carries none by default. A safeguard - lock,
transaction, retry, audit, validation - enters by the coding rules'
entry condition. For each one the task adds, keeps or removes, name the
failure it prevents, the deployment assumption it relies on, and its
owning boundary. Reuse an existing mechanism that already gives the
guarantee.

- Concurrency and partial failure are separate failures: any process
  can stop mid-write, so a single writer still needs atomic writes where
  a half-finished write corrupts state.
- An external writer to the same storage is a deployment fact: say
  whether its writes can corrupt this task's rows and which constraint
  or audit detects it.
- An audit of internally built state names the defect it detects, its
  scope, and whether unrelated corruption blocks new work.
- Where the task changes scope or deployment assumptions, list the
  mechanisms that relied on the old ones; each is removed with its tests
  and claims, or the spec says why it stays.

A safeguard the entry condition requires - a transaction around writes
that a half-finished write would corrupt, a validation on a correctness
path - is recorded with its failure, not asked. A mechanism beyond that
condition, or removing a safeguard, is the human's call (SKILL.md,
*Decisions That Are the Human's Call*). A proposed mechanism the design
does not adopt is listed as declined, with the failure it would
prevent, so the human can overrule it.

## Vocabulary check (Step 7)

Every new term, model and status names its difference from the existing
one, and every identifier states its grain. A class that cannot be told
apart from an existing one in plain words is a redundancy to resolve
before anything consumes it. List the names that share a root word
(run, source, attempt, version, candidate); each root keeps one meaning,
or each name carries a qualifier that tells the meanings apart.

## Common Rationalizations

| Excuse | Reality |
|--------|---------|
| "Smaller functions are easier to read" | Readability is the places a reader visits. A helper that only forwards adds a place. |
| "It's a new stage, so it gets a new model" | A stage is a role over the same values. A new type needs a guarantee a caller relies on. |
| "We run a single writer, so no transaction" | One writer removes concurrency, not partial failure. |
| "Tests pass, so the audit can go" | Tests check the code you ran; an audit checks the state you wrote. Name what detects the failure now, or ask. |
| "The extra table just keeps history" | A table the design adds is a mechanism like any other. Ask, with the question it answers that nothing else does. |
