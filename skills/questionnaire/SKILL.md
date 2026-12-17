---
name: questionnaire
description: Turn a decision you cannot answer alone into a questionnaire for the one person who holds the missing facts
argument-hint: "[the decision or topic]"
disable-model-invocation: true
---

# /questionnaire

**Input**: $ARGUMENTS — where the host does not substitute this token, the
input is the text typed after the command.

Some decisions wait on facts only another person holds: a data owner,
an operator, a stakeholder. A questionnaire collects them in one pass,
answered alone or in a meeting.

**Grill the send, not the subject.** Your human partner cannot answer the
subject; that is why the questionnaire exists. Ask them only about the
send, which they can always answer. Skip any part of a round they
already gave.

## 1. Who receives it

One round: the recipient's role, what they know that your partner does
not, how they relate to the project, and, if they use the tracker, their
login there. This sets the tone and how much
context the document carries.

**Done when** you can name what the recipient knows that your partner
lacks.

## 2. What must come back

One round: the decisions or facts your partner needs, what each one
unblocks (a commitment, a roadmap row, a gate), and the deadline.

**Done when** you hold a list of items, each tied to what it unblocks.

## 3. Write it

Questions target the gap between steps 1 and 2. Order them most
important first, since an async reader may give one pass. Group them
under headings once there are more than five. Each question asks one
thing and has an empty answer line under it. Add a one-line reason only
where the question could be misread or invites a throwaway answer.

```markdown
# <title>

**Purpose:** the decision riding on this.
**From:** <your partner> **To:** <recipient>
**How your answers are used:** <where they go>

## Context

One paragraph, enough to answer well.

## How to answer

Deadline and rough effort. "I don't know" and partial answers help;
flag what you are unsure of rather than skip it.

## <Theme>

### What load must the service handle at launch?

_Why this matters: it decides whether we size for bursts now._

>

## Anything else?

What did we not ask that we should know?
```

**Done when** every item from step 2 has a question.

## 4. Send and file

`<slug>` is the topic in kebab case.

- **`project/issue-tracker.md` exists and the recipient uses the
  tracker:** show the issue text, then create it with the "Create an
  issue" recipe on your partner's yes, assigned to the recipient.
- **Otherwise,** genesis before Phase 5 included: write
  `plans/questionnaire-<slug>.md` for your partner to send; `plans/` is
  not committed.
- **Answers back:** copy each answer under its question and commit the
  answered document to `project/research/YYYY-MM-DD-<slug>.md`, dated
  the day the answers arrived. Close the issue with a link to it. Knowledge from outside the
  project goes in `research/`; `findings/` is for what was learned by
  doing. Cite it from the record it unblocks.
