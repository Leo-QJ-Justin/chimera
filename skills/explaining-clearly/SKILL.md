---
name: explaining-clearly
description: Use when writing anything a person must understand without asking back - a question, decision request, spec, PR body, report or explanation - before sending it
---

# Explaining Clearly

## Overview

**Core principle:** the reader gets what they need to follow the point,
in the order they need it.

You cannot see the gaps in your own text: you cannot un-know what you
know. So check the message against the causes below before you send it.
This skill is the content layer, what the reader is given;
chimera:writing-in-ste is the style layer, how each sentence is built.

## When to use

- A question or decision request to your human partner, most of all
  after long work they did not watch.
- A spec, plan, PR body, findings entry or report someone else reads.
- A reply your human partner said they did not understand: run the
  check on that message and send it again.

## The check

For each cause, the fix is the completion criterion: the message passes
when no cause applies.

| # | Cause | Fix |
|---|---|---|
| 1 | No "where we are": the reader cannot place the point. | Open with one line: what is being decided and why now. |
| 2 | Unknown word: a term, ID or abbreviation the reader never saw. | Define it at first use, or use the plain word. A requirement ID needs its words beside it: "FR-3 (export the weekly report)". |
| 3 | One word, two meanings: reader and writer attach different senses. | Qualify the word, or use the name from the Terms or Concepts table. |
| 4 | Abstract, no instance: a rule or option with nothing to picture. | Give one concrete example: a real row, a real input, a short story. |
| 5 | Hidden premise: the point rests on an assumption nobody stated. | State the assumption, and what changes if it is wrong. |
| 6 | Too much at once: more than about four items to hold. | Keep the ask to about three items; offer the rest on request. |
| 7 | Point buried: setup comes before the reader knows what it is for. | Put the answer or the ask first, then reasons, then detail. |
| 8 | New before known: a sentence starts on something unfamiliar. | Start each sentence from what the reader knows; end on the new part. |

Cause 4 binds every question that states a rule or an abstract choice:
it carries an example.

## Example

Before: "Need a call on FR-7: projection-on-read vs a materialised
current-state table vs hybrid. Lean B. Confirm the month-end assumption."

After: "I need one decision before I continue: how fast corrected SAP
figures reach the ops dashboard (FR-7, apply late corrections). Example:
invoice 1042 loads at $500, and SAP later corrects it to $450. Option A
shows $450 at once but slows each of the 400 daily dashboard loads.
Option B shows it the next morning and keeps loads fast. I recommend B,
assuming ops accepts next-day figures during month-end close. If they
need same-day figures then, A is the better choice."

## Common mistakes

| Mistake | Fix |
|---|---|
| Shorter words as the whole fix | Most confusion comes from missing context and examples, not long words |
| Every option and caveat in one message | About three items; offer the rest |
| Defining terms in a glossary the reader never opens | Define at first use, in the message |
