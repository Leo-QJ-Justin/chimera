---
name: handoff
description: Write a handoff so a fresh session can continue this work - what is true now, where the records are, what is open, which skills to load
argument-hint: "[what the next session will do | blank]"
disable-model-invocation: true
---

# /handoff

**Input**: $ARGUMENTS — where the host does not substitute this token, the
input is the text typed after the command. It names what the next session
will do; write the handoff for that. Blank: the next step of the current
work.

A fresh session starts with none of this conversation. The handoff gives
it what it cannot find in the repository, and points to the rest. Write
one before `/clear` or a new session when the work is mid-row, or when
the context is too full to finish the next step.

## 1. Gather

Read the repository state, do not recall it: `git status`, `git log
--oneline -5`, the branch, the plan's last finished task, the ledger in
`plans/` if subagent execution or `/run-feature` is running, and open
pull requests and issues for the work. A `/run-feature` ledger makes
this the controller's handoff: Next is "resume /run-feature".

Open comes from this conversation, because no record holds it: attempts
that failed and why, questions asked and not answered.

## 2. Write

```markdown
# Handoff: <work, in the project's words>

Written <YYYY-MM-DD HH:MM, time zone>. Every line was true then.
Recheck the branch, the plan, open PRs and issues before acting.

## Next
<what the next session does first, and why that comes first; where
the input skips a prerequisite (a red suite, an unanswered question),
the prerequisite comes first>

## Where we are
<row or issue, branch, last commit, plan task N of M, ledger state>

## Records
<paths and links: spec, plan, findings, ADRs, issue, PR, commits>

## Open
<decisions waiting on your partner, failing or skipped tests, must-ask
pauses, anything tried that did not work and why>

## Load
<the skills the next session needs first, for example
chimera:test-driven-development for an unfinished plan task>
```

Point to records; never copy them. A decision already in the spec's
Decisions section is a link, not a paragraph. Put in the handoff only
what no record holds: an attempt that failed, a hunch with its evidence,
a question asked but not answered. Redact secrets, tokens and personal
data: search the draft for anything that looks like a key or token,
including values copied from shell output. Check the handoff with chimera:explaining-clearly: a reader with
no context must follow it.

## 3. Save

- With `project/issue-tracker.md` and an issue for the work: on your
  partner's yes, post the handoff as a comment on that issue, per its
  "Comment on an issue" recipe. Its timestamp line keeps a later reader
  from trusting it as current.
- Otherwise, or on a no: write `plans/handoff-<branch>.md`, the branch
  name with `/` as `-`. `plans/` is git-ignored,
  so the handoff is never committed and never misleads a later session
  from the repository.

Tell your partner where it is and the one line that starts the next
session: "Read <path or issue link>, then continue."

**Done when** the handoff is saved, every line under Records resolves,
and nothing in it copies a record.
