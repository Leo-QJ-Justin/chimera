---
name: ask-chimera
description: Where am I in the Chimera loop and what comes next - or how does Chimera handle a given situation - answered from the process map and this project's state
argument-hint: "[a question about Chimera | blank for where am I]"
disable-model-invocation: true
---

# /ask-chimera

**Input**: $ARGUMENTS — where the host does not substitute this token, the
input is the text typed after the command.

The process map, `${CLAUDE_PLUGIN_ROOT}/docs/process-map.md`, is the
current shape of the whole loop and ships with the plugin. Answer from
it and from the project's files, never from memory of Chimera. This
command answers; it starts no work.

## Blank input: where am I, what is next

1. **Read the state.** The branch and `git status`; `git log
   --oneline -5`; `project/roadmap.md`; in `plans/`, the plan, a ledger
   and any `handoff-*.md`; with `project/issue-tracker.md`, the issue
   claimed for this branch and the ready work per its "List ready
   work" recipe. Read only what exists. Where the plan's checkboxes and
   `git log` disagree on which task is done, say so.
2. **Place it on the map.** Name the map section and step, with the
   evidence: "§2 execution, plan task 3 of 5: tasks 1-2 are committed,
   the plan lists 5". Where two places fit, name both and what would
   tell them apart.
3. **Say what comes next:** the step, and the one command or skill
   that runs it. At a session boundary, add the advice from the
   Session boundaries table in `/start-task`.

## A question: how does Chimera handle this

Find the situation on the map and in the using-chimera routing table.
Answer with the map section, the command or skill that handles it, and
one line on what it does. Where several routes come close and none is
exact, name each and what picks between them. Where nothing covers it,
say so: "The map has no step for this." Never invent a step.

Answer in about five lines: the place or the route first, then the
evidence, then the next command.

**Done when** the answer names a map section, cites the files that
placed it there, and ends with one command or skill to run, or says
the map has no step for it.
