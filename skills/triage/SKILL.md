---
name: triage
description: Sort issues other people filed - verify, route to a row, the Amendment path, debugging or wontfix, and write the brief
argument-hint: "[#N | blank to show what needs attention]"
disable-model-invocation: true
---

# /triage

**Input**: $ARGUMENTS — where the host does not substitute this token, the
input is the text typed after the command.

Issues that people file arrive outside the loop. Triage decides, with
your human partner, where each one enters it. Use the recipes in
`project/issue-tracker.md`; without that file, stop: "Run /new-project
first."

Every comment triage posts starts with this line, because a reporter
reads it as the maintainer's word otherwise:

```
> *Written by an AI agent during triage.*
```

## States

Triage adds three labels to the tracker's own (`task`, `spike`, `bug`,
`ready`, `blocked`):

| Label | Meaning |
|---|---|
| `needs-triage` | Taken up, not yet routed. Triage adds it to an unlabelled issue it opens and removes it when a route applies. |
| `needs-info` | Waits on the reporter; the triage notes say for what. |
| `wontfix` | Closed without work; the comment says why. |

A triaged issue leaves with one state label (`ready`, `needs-info` or
`wontfix`); a New row, Amendment or Bug issue also has its type label.

## Show what needs attention

With no input, list oldest first, with a count and one line each:

1. issues with no label;
2. `needs-triage`;
3. `needs-info` where the reporter answered after the last triage notes.

Your human partner picks one.

## Triage one issue

1. **Read.** The body, every comment, earlier triage notes. Do not ask
   again what earlier notes settled.
2. **Look.** Search the code for the requested behavior by its concept,
   not the reporter's words, and say where you looked. Read
   `project/out-of-scope/` and the PRD's Non-goals for an earlier
   rejection of the same concept.
3. **Verify.** A bug: reproduce it from the reporter's steps. A request:
   confirm the behavior is absent. Report confirmed (with the code path),
   failed, or not enough detail.
4. **Recommend a route.** One of the five below, with the evidence from
   steps 2 and 3. Wait for your human partner's choice.
5. **Grill, if the route needs decisions** (a new row's scope, a bug's
   expected behavior): grilling rounds per designing-tasks Step 3.
6. **Apply the route.** Show the labels and the comment before posting;
   post on your partner's yes.

| Route | When | Apply |
|---|---|---|
| New row | new behavior the project wants | brief; `task` or `spike`; a roadmap row per breaking-down.md; `ready` or `blocked` |
| Amendment | a small change to merged behavior | brief; `task`, `ready`; it runs the Amendment path (finishing-a-branch) |
| Bug | confirmed broken behavior | brief with the reproduction; `bug`, `ready`; no roadmap row: `/start-task #N` takes it and runs debugging-systematically first |
| Needs info | not enough detail to verify or decide | triage notes; `needs-info` |
| Wontfix | already built, or rejected | close with a comment; already built: name where it lives; rejected: commit a record per triage-records.md first, so the comment's link resolves |

Load [triage-records.md](triage-records.md) for the brief, the triage
notes and the rejection record.

## Override

When your human partner names the route ("#42 is wontfix"), state the
labels, comment and close you will apply, then act. Skip steps 2 to 5.

**Done when:** each issue taken up has one type label, one state label,
and the comment its route requires.
