---
name: using-chimera
description: Use when starting any conversation in a chimera-equipped project - establishes how to find and use chimera skills and commands before any response or action
---

# Using Chimera

Chimera is your development harness: an opt-in loop with two modes.
**Task** = one trip through the loop (app feature, pipeline, EDA pass,
experiment, spike). **Mode** = build (code we keep) or exploration (an
answer we act on).

## The Rule

If there is even a 1% chance a chimera skill or command applies, invoke it
BEFORE any other response or action - including clarifying questions. If it
turns out wrong for the situation, you don't have to follow it through.

Announce "Using [skill] to [purpose]". If a skill has a checklist, create a
todo per item.

(A subagent dispatched for a specific task ignores this skill.)

## Routing

| Situation | Invoke |
|---|---|
| New project idea (greenfield) | `/design-project` |
| Start any unit of work (feature, pipeline, analysis, experiment, spike) | `/start-task` |
| Scaffold chimera files into a repo | `/new-project` |
| About to write implementation code (build mode) | chimera:test-driven-development |
| About to run analysis/experiments (exploration mode) | chimera:exploring-reproducibly |
| Bug, test failure, unexpected behavior | chimera:debugging-systematically |
| About to claim done / fixed / passing | chimera:verifying-before-done |
| Work complete, deciding integration | chimera:finishing-a-branch |
| Small behavior change to already-merged work | chimera:finishing-a-branch (Amendment path, in post-loop-paths.md) |
| Creating or editing a skill, agent, CLAUDE.md or rule | chimera:creating-skills |
| A design with several parts, users or changing data; finding logic flaws | chimera:walking-through-designs |
| Writing a question, spec or PR body a person must follow | chimera:explaining-clearly |
| Writing a genesis doc, spec, or text an agent must parse | chimera:writing-in-ste |
| Profiling a corpus, comparing tools, analyzing logs — any many-instance investigation | chimera:writing-comparative-reports |
| An effort with more open decisions than one sitting settles | `/wayfinding` |
| Work spanning several PRs (a feature) | `/start-task`; its Scope Check writes the feature spec |
| Run all rows of an approved feature spec | `/run-feature` |
| Stress-testing a plan or idea outside the loop | `/grilling` |
| Sorting issues other people filed | `/triage` |
| A decision waits on facts another person holds | `/questionnaire` |
| A decision waits on outside facts | `researcher` agent |
| A step only your partner can do | chimera:wizard |
| Session ends mid-work | `/handoff` |
| Your partner did not follow a reply | `/wait-what` |
| Where am I, what comes next | `/ask-chimera` |
| Where to refactor | `/architecture-survey` |
| Retrospective on how chimera itself performed; turning project friction into plugin improvements | `/retrospect` |
| Shrinking skill text, or a rule failing its scenarios | `/optimize` |

Process skills come first; they set the approach.

## Red Flags

| Thought | Reality |
|---|---|
| "This is just a simple question" | Questions are tasks. Check the routing table. |
| "Quick change, no need for the loop" | Quick changes on main are fine - but the moment it becomes a task, /start-task. |
| "I remember how this skill works" | Skills evolve. Read the current version. |
| "The skill is overkill here" | Simple things become complex. Invoke it; drop it only if truly wrong. |
| "I'll just explore the code first" | Skills tell you HOW to explore. Check first. |
| "It's exploration, discipline doesn't apply" | Exploration has its own discipline: chimera:exploring-reproducibly. |

## Precedence

User instructions (CLAUDE.md, direct requests) > chimera skills > defaults.
Direct-on-main docs/chore edits need no ceremony - discipline is opt-in by
entering the loop, and strict once inside. Records live in `project/`, or
in `docs/` where a project already keeps them.
