# Designing Tasks — design aids

> Sibling of `SKILL.md`. **Load when:** at Step 4 or 5 the design has a
> public interface that is hard to change, a rule or state machine your
> human partner must try before ruling on it, or a user interface whose
> layout is open.

Prose is a weak way to judge an interface, a rule or a screen. Each aid
below gives your human partner something to compare or use. Use each aid
the situation names, and no other; most tasks need none.

| Situation | Aid | Partner judges |
|---|---|---|
| Public interface: other modules, teams or stored data will depend on it | Design it twice | two or three interfaces side by side |
| A rule or state machine: approvals, retries, a matcher, a threshold | Logic demo | a page where they run the rule |
| The layout of a screen | Show it | rendered variants or a mockup |

## Design it twice

A private helper is cheap to change; skip this for it. For a public
interface:

1. Dispatch two or three subagents in parallel. Each gets the same
   requirements and one different constraint: fewest methods; most
   flexible; simplest for the most common caller; the project's
   ports-and-adapters pattern, where it has one.
2. Each returns the signature, one call from the caller's side, what the
   interface hides, and its error modes.
3. Compare them in a table, one row per design: what a caller must
   know, the hop budget, the seams tests use, and how a caller could
   misuse it.
4. Recommend one, or a merge. Your human partner chooses. The rejected
   designs go into Decisions as rejected alternatives.

## Logic demo

Two files on a prototype branch:

- a pure module that holds the state and the rule, with no I/O;
- one self-contained HTML file that opens by double-click, with no
  server and no build. It shows each action as a button, the current
  state in a panel, and named walkthroughs that replay a sequence of
  actions. Time is an action too ("advance 1 day"), so a timeout runs
  without a real clock.

The same form works for a backend rule (hold, approve, release) and an
ML rule (a decision threshold over twenty sample rows). Your human
partner runs it and says where it is wrong. Each walkthrough they
approve becomes a traced case in the task spec, and a test.

## Show it

This is about how a screen looks. To test whether the flow behind it
works, for each person who uses it, use
chimera:walking-through-designs instead; its mockup is the first draft
here. Neither needs a `frontend/` module.

- **Variants:** two or three layouts that differ in structure, not in
  colour, as static pages side by side. Your human partner picks one or
  names what to merge.
- **Mockup on demand:** during grilling, when a question is about what
  something looks like, answer it with a mockup or diagram in the
  browser. A question about rules or wording stays in text.

## Prototype branch

- Branch `prototype/<name>` from the task's base. It is never merged.
- Link it from the row note or the feature spec.
- Record the verdict where the design lives: the chosen option, the
  rejected ones, and what the prototype showed. The verdict goes in the
  task spec's or feature spec's Decisions.
- Production code is written test-first under the Promotion Rule
  (chimera:test-driven-development): rewritten from its tests, never
  copied from the prototype. Delete the branch when the row merges.
  Prototype code needs no tests: test-driven-development's Final Rule
  lets your human partner exempt a throwaway prototype.

**Done when:** your human partner has chosen, the verdict is in
Decisions, and every approved walkthrough is listed as a traced case.
