# /triage — briefs, notes and rejection records

> Sibling of `SKILL.md`. **Load when:** a triage route writes a brief,
> triage notes or a rejection record.

## Brief

Posted on the issue for the New row, Amendment and Bug routes. It is
the contract the row's work starts from; the body and thread are
context. The issue may wait weeks while the code moves, so describe
behavior and interfaces, never file paths or line numbers.

```markdown
> *Written by an AI agent during triage.*

## Brief

**Route:** new row | amendment | bug
**Summary:** one line

**Current behavior:** what happens now; for a bug, the reproduction,
what it showed, and the function that fails, by name, not by file.

**Desired behavior:** what happens after the work, with edge cases and
error conditions.

**Interfaces:** the types, functions or config keys that change, by
name, and how.

**Done when:**
- [ ] a testable condition
- [ ] a testable condition

**Out of scope:** what this issue does not change.
```

A New row brief becomes the row's input; the task spec cites it. Its
Done when lines become the row's acceptance criteria unless an FR
already states them: then link the FR instead.

## Triage notes

Posted for Needs info. Record what is settled so no one asks it again;
every question names one fact the reporter can supply.

```markdown
> *Written by an AI agent during triage.*

## Triage notes

**Established so far:**
- the app is 2.3.1, on Windows
- the export fails only for reports over 10,000 rows

**Needed from you:**
- the exact error text the export shows
- whether a 9,000-row report exports
```

## Wontfix comment

```markdown
> *Written by an AI agent during triage.*

This is not planned: <one-sentence reason>. <Already built: where it
lives, by command or interface. Rejected: the full reasoning is in
project/out-of-scope/<concept>.md (link).>
```

## Rejection record

For a rejected request, not for one already built. One file per
concept, `project/out-of-scope/<concept>.md`, named for the concept the
project rejects, in kebab case. Where the PRD's Non-goals already names
it, use that name (`user-facing-themes.md`). A second request for the same concept is added to the
existing file.

```markdown
# User-facing themes

This project does not support user-facing themes, dark mode included.

## Why

The reason, in plain paragraphs: the constraint, the cost, and what the
project does instead. Name the interfaces involved.

## Requests

- #42 "Add dark mode"
- #87 "Night theme for accessibility"
```

A rejection that bounds the whole project is also linked from the PRD's
Non-goals section, so the next design session finds it.
