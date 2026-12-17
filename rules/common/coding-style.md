# Coding style

Rules for structure and control flow, in any language.

## Hop budget

Answering "what does this code do" should take about one file. Every
layer pays rent: behavior of its own, a transaction or invariant it
owns, or a second caller. A layer that only forwards its arguments gets
inlined. Never extract a step only to shorten its caller: readability
is the number of places a reader must visit, not function length.

The deletion test: imagine the layer deleted. If its complexity
vanishes, it only forwarded; inline it. If the complexity reappears in
each of its callers, it pays rent.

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
check at the edge that needs it is fine. A wrapper that adds
identity, such as `Saved(id, values)`, contains the shared type rather
than copying its fields.

## Name by meaning and grain

Distinct concepts get distinct names; one concept gets one name across
code, storage, config keys, artifacts and telemetry, and it is the name
the system design gives it where one exists. A new term needs a
difference in values, identity, lifetime, authority or behavior;
otherwise use the established term. Qualify an overloaded term in any
scope where both meanings occur. Names that share a root word (`run`,
`source`, `attempt`, `version`, `candidate`) keep one meaning per root,
or each carries a qualifier.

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
required behavior or a measured performance need.

Plain values cross interfaces, never config objects or source handles.
Domain objects never touch infrastructure - no trackers, no logging
sinks, no file paths.

## Partition wide, not deep

One home per concern, flat and predictable. A new capability gets a
sibling file, not a new layer. Separate independent behavior, genuine
variation points (peer implementations behind one contract),
infrastructure access, and operations that own an invariant. Keep
tightly coupled lifecycle steps together. Never create a module only
to spread lines across files.

A **seam** is a module interface where tests observe behavior or swap
implementations without reaching inside. One adapter behind a seam is a
hypothetical seam; two (production and test, or two real backends) make
it real. Add a port only when the second adapter exists: a remote
service's in-memory fake or a vendor's mock adapter counts; a database
with a local test instance needs none.

Code is testable at its seams when it accepts its dependencies instead
of constructing them, and returns results instead of mutating its
inputs: `discount(cart) -> Discount`, not `apply_discount(cart)` that
edits `cart.total`.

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
      second caller; it passes the deletion test.
- [ ] Every port has two adapters, or a test that needs the second.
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
