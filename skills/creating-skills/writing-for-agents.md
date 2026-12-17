# Creating Skills — writing for agents

> Sibling of `SKILL.md`. **Load when:** you write or judge the wording of
> any text an agent reads: a skill, a sibling reference, an agent file,
> `CLAUDE.md`, `AGENTS.md`, a rules-pack file, or a pointer to any of
> them. `/retrospect` loads it to judge steering text.

The packaging differs; the writing does not. The same levers make each
document predictable: the agent takes the same *process* every run, not
the same output.

## Pointers

A **pointer** is text in the agent's context that names material
outside it and says when to reach it. A skill description is one; a
`CLAUDE.md` line naming a file is one; a sibling's `Load when` line is
one. The pointer's wording, not its target, decides when and how
reliably the agent reaches the material. A must-have target behind a
weak pointer is a variance bug: sharpen the wording first, and inline
the material only if sharpening fails.

A pointer states what the material is and lists the **cases** that
should reach it. A case is a distinct situation the material handles.

- Put the leading word first: that is where the pointer triggers.
- One trigger per distinct case. Synonyms of one case are that case
  written twice: keep one. "Bug, test failure, unexpected behavior" are
  three cases; "fixed, passing, resolved" is one.
- Cut identity the body already carries.

## The two loads

- **Context load** is the cost on the agent's window of always-loaded
  text: a description, a `CLAUDE.md` line, the routing table. It is paid
  every turn, whether or not it fires.
- **Cognitive load** is the cost on the human: knowing which documents
  and commands exist. The human is the index. Spend it where human
  judgement matters; remove it where it does not.

Material behind a pointer costs only the pointer's line in context.
Material with no pointer rides entirely on the human remembering it.

**Model-invoked or user-invoked.** A model-invoked skill keeps a
description so the agent (and other skills) can reach it: permanent
context load for discoverability. A user-invoked skill
(`disable-model-invocation: true`) costs no context load, but only the
human typing its name can start it. Make a skill model-invoked only when
the agent must reach it on its own, or another skill must.

## Information hierarchy

A document holds **steps** (ordered actions) and **reference** (rules,
definitions, facts consulted on demand). Each piece sits on a ladder by
how soon the agent needs it:

1. In-file step: what the agent does, in order.
2. In-file reference: consulted on demand. A flat peer set, such as
   every rule of a review, is a fine arrangement.
3. Disclosed reference: a sibling file behind a pointer, loaded only
   when the pointer fires.

**Disclose by case.** Inline what every case needs; move behind a
pointer what only some cases reach. Reference left inline buries the
steps around it and makes attention to them a coin flip.

**Co-locate.** Keep a concept's definition, rules and caveats under one
heading, so reading one part brings its neighbours. The document should
read like documentation written for the agent.

**Sprawl** is a document too long even when every line is live and
unique: attention thins across the excess. The cure is the ladder:
disclose reference, and split by case or by sequence.

## Completion criteria

Every step ends on a **completion criterion**: the condition that tells
the agent the step is done.

- **Clarity.** Can the agent tell done from not done? A vague criterion
  ("understanding reached") invites premature completion: attention
  slips to the visible steps still ahead. Sharpen the criterion first.
  Hide later steps only if the criterion stays fuzzy and you observe the
  rush, and only across a real context boundary: a hand-off or a
  subagent dispatch.
- **Demand.** How much it requires. "Every modified model accounted for"
  drives more digging than "produce a change list". Demand also binds
  reference: "every rule applied" gives a flat rule set an exhaustiveness
  bar.

The strongest criteria are checkable and exhaustive.

## When to split

A split spends one of the two loads, so split only when the cut earns
it:

- **By sequence:** split a run of steps when the later steps tempt the
  agent to rush the current one. Merging sequences does the reverse.
- **By invocation:** split off a model-invoked skill when a distinct
  word you actually use should trigger it on its own, or another skill
  must reach it. The new description is permanent context load.

## Leading words

A **leading word** is a compact concept the model already knows that the
agent thinks with while it runs the document: *tight* loop, *red* test,
*frontier*, *ruling*. Repeated as a token, never as a sentence, it
recruits the model's priors in the fewest words. A coined word recruits
no priors and costs definition words; reach for an existing word first.

It works twice. In the body it fixes execution: the agent reaches for
the same behavior wherever the word appears. In a pointer it fixes
invocation: when the same word lives in prompts, docs and code, the
agent links it to the material.

Hunt for restatements a leading word retires: a triad spelled out at
three sites ("fast, deterministic, low-overhead" → *tight*), or a fuzzy
gate that a binary state replaces ("a loop you believe in" → the loop
goes *red* on the bug).

## Positive targets

State the target behavior. A prohibition puts the banned behavior into
context and makes it more available: "never write multi-line comments"
primes multi-line comments; "write one-line comments" does not.

Chimera's discipline skills keep a hard guardrail where the agent
rationalizes past a rule (`SKILL.md`, Step 3). There the law states the
positive target first and keeps the prohibition as its paired guardrail,
in sentence case:

```
Every production line starts as a failing test.
Code written before its test is deleted and rewritten from the test.
```

## Pruning

- **One source of truth.** Each meaning lives in one place, so a change
  is a one-place edit. Duplication costs tokens and inflates a meaning's
  prominence past its rank. (A leading word repeats a token on purpose,
  never the meaning.)
- **The environment is a source of truth.** Scripts, config, the folder
  layout and `--help` output already say what they say. A document that
  restates them is a **cache**: it earns its load only when the lookup is
  expensive. Write what no lookup finds: the unwritten convention, the
  reason behind a choice, the gotcha no config confesses.
- **Relevance.** A line loses relevance when it never bears on the task
  or when what it describes changes. Without pruning the default is
  **sediment**: stale layers that settle because adding feels safe and
  removing feels risky.
- **No-ops.** A sentence the model already obeys by default pays load to
  say nothing. The test is model-relative: does this sentence change
  behavior compared with the default? Settle a disagreement by running
  the document, not by debate (`SKILL.md`, Step 4). Delete a failing
  sentence whole. A leading word too weak to beat the default (*be
  thorough*) is a no-op too; the fix is a stronger word (*relentless*).

## Checklist

- [ ] Each pointer: leading word first, one trigger per distinct case.
- [ ] Each step ends on a checkable completion criterion.
- [ ] Reference only some cases need sits behind a pointer.
- [ ] Each behavior is stated as a positive target; a prohibition stands
      only as a paired guardrail.
- [ ] No line restates the environment, repeats a meaning held
      elsewhere, or fails the no-op test.
