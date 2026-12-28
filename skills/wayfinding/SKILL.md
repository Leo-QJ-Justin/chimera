---
name: wayfinding
description: Chart an effort too foggy for one sitting as a map of decision tickets, resolved one per session into a feature spec or the genesis set
argument-hint: "[loose idea to chart | map #N to work the next ticket]"
disable-model-invocation: true
---

# /wayfinding

**Input**: $ARGUMENTS — where the host does not substitute this token, the
input is the text typed after the command.

Some efforts arrive in fog: more open decisions than one design sitting
settles, and some of them hang on answers nobody has yet. Wayfinding
finds the way. It charts the open decisions as a **map** of **decision
tickets** on the issue tracker, then resolves one ticket per session
until nothing is left to decide.

**Plan, never build.** Every ticket ends in a decision, never in
shipped code. The destination is always a Chimera document: a feature
spec, or the genesis set `/design-project` writes. Building starts after
it is approved, through rows and `/start-task`. The pull to start
building means one of two things: the map is done (check "When the way
is clear"), or this session drifted from its ticket. Go back to it.

## The map

The map is one issue labelled `wayfinding:map`. Its tickets are its
child issues. Use the recipes in `project/issue-tracker.md`; with no
tracker, use the local markdown recipes in
[trackers.md](../new-project/trackers.md) and create
`project/issues/`. A recipe file written before wayfinding existed
lacks wayfinding: show your partner the addition, and on their yes copy
in the `wayfinding:` label rows and the map's Mapping row from
`templates/issue-tracker.md` and the six operations from "Create a map"
to "Resolve a ticket" from trackers.md, create the five labels
(`wayfinding:map`, `wayfinding:research`, `wayfinding:grilling`,
`wayfinding:prototype`, `wayfinding:legwork`) and commit the file. The map body:

```markdown
## Destination
<the document this map ends in, and what "clear" means: one or two lines>

## Notes
<domain; standing preferences; skills each session reads>

## Decisions so far
- [<ticket title>](link): <one-line gist> - <section of the draft>

## Not yet specified
<suspected questions too vague to ticket yet; all in scope>

## Out of scope
- [<closed ticket title>](link): <why it is past the destination>
```

The map is an index. Each decision lives once, in the **draft** of the
destination document:

- **Feature:** a draft feature spec from `templates/feature-spec.md` at
  `project/specs/YYYY-MM-DD-<slug>.md`, with
  `> Status: draft - wayfinding map <link>` under its title. Each answer
  goes in the section it settles: Solution, Requirements, Seams,
  Implementation decisions, Decisions, Rows or Out of scope. A Decisions
  entry cites the research file behind it.
- **Genesis:** the documents `/design-project` writes, each answer in
  its phase's home: evidence to `project/research/`, commitments and
  requirements to the draft PRD, an architecture choice to the
  Decisions table of the draft system design. Each draft carries the
  same Status line until `/design-project` approves it.

A decision that is hard to reverse, surprising without its context, and
a real trade-off also gets an ADR in `project/adr/`. Commit the draft as
docs commits on the default branch; pull first, because other sessions
may be working the same map. Re-read the map body just before each
edit for the same reason. In everything your partner reads,
name tickets by title with the link inside, never a bare `#42`.

## Tickets

A ticket body holds one question, sized to one session:
`## Question` then the decision it settles. Its type is a label,
`wayfinding:<type>`; tickets carry no row labels (`task`, `ready`):
they are decisions, not rows.

| Type | Who | Resolve it by |
|---|---|---|
| `research` | agent alone | the `researcher` agent answers from primary sources, or a subagent reads a sample of the data; findings committed to `project/research/YYYY-MM-DD-<slug>.md` (Phase 1a evidence) |
| `grilling` | with your partner | grilling rounds per chimera:designing-tasks Step 3; new terms go to Terms or Concepts as they land (Phase 1b commitments, ADR choices) |
| `prototype` | with your partner | a design aid per [design-aids.md](../designing-tasks/design-aids.md) on a `prototype/<name>` branch: a logic demo for how it behaves or a state model; Show it for how it looks; for whether a flow works, chimera:walking-through-designs |
| `legwork` | either | work that must happen before a decision can: get access, provision a service, move data so its shape shows. The answer records what was done and the facts later tickets need |

A grilling or prototype ticket resolves only in a live exchange with
your partner; never answer your own question. A prototype branch starts
from the default branch, is linked from its ticket, and is deleted when
the map closes.

A fact that only another person holds is a `research` ticket resolved
by `/questionnaire` instead of a subagent. Link the questionnaire from
the ticket, which stays claimed. When the answers arrive, your partner
runs `/wayfinding #<map>` naming that ticket; that session commits the answers
and resolves it.

Blocking uses the tracker's native dependency where it has one. A
ticket is unblocked when every ticket that blocks it is closed; the
**frontier** is the open, unblocked, unassigned tickets, read live from
each blocker's state, lowest number first.

**Ticket or fog:** ticket a question you can state precisely now, even
if blocked. A question you cannot yet phrase that sharply goes in Not
yet specified; never pre-slice it.

## /wayfinding <idea> — chart the map

1. **Name the destination.** Grill until the destination document and
   its "clear" condition are settled; the destination fixes the scope.
2. **Find the frontier.** Grill again, breadth-first across the whole
   effort, for the open decisions and the first steps takeable now. If
   no fog shows (the way is clear and fits one sitting), there is no
   map: route to `/start-task` or `/design-project`.
3. **Create the map** and the empty draft; commit the draft.
4. **Create the tickets you can state now** as children of the map,
   then wire blocking edges in a second pass, once every ticket has a
   real number. The rest goes in Not yet specified.
5. **Start the research tickets**: claim each, then one subagent each,
   in parallel. Review each report, commit it, resolve the ticket.
6. Stop. Charting is one session; it resolves no other ticket.

## /wayfinding #N — work the map

Resolve one ticket per session, plus any number of research tickets
run by subagents beside it.

1. Load the map body, not every ticket.
2. Take the ticket your partner named, else the first frontier ticket.
   **Claim it** before any other work: assign yourself and comment
   `claimed <date and time>`. Re-read the ticket; if an earlier claim
   comment is there, another session has it: comment `released`, leave
   the assignee (sessions may share one login), and take the next
   frontier ticket. A ticket your partner named to resume, such as a
   questionnaire's, keeps its earlier claim.
3. Resolve it by its label's type. Read closed tickets and the draft as
   needed.
4. Write the answer into the draft, commit it, comment the gist and the
   commit link on the ticket, close it, and add its line to Decisions
   so far.
5. Redraw the map: add the tickets this answer surfaced (create, then
   wire); move fog it made specific out of Not yet specified into
   tickets; close a ticket that now sits past the destination and list
   it under Out of scope.

**Changed decisions.** Never edit a closed ticket or reopen it. A
changed decision is a new ticket, and settling it is this session's one
ticket. Its answer replaces the old text in the draft, and its Decisions
row names the old entry under Supersedes. Mark the old line in Decisions
so far `superseded by <new ticket>`; an ADR gets a new ADR that
supersedes it. Every closed ticket whose answer rested on the old
decision gets a new ticket to re-check it. A destination that moves
means grilling the Destination again, or a new map.

## When the way is clear

No open tickets and nothing in Not yet specified: present the draft for
approval. A feature spec takes the chimera:designing-tasks Scope Check
path (FRs to the PRD, rows per breaking-down.md). Genesis resumes
`/design-project` at its next unfinished phase, which cites the answers
and never re-litigates them. Remove the Status line, close the map
with a link to the approved document, and delete its prototype
branches. The map is not the feature's parent issue: rows publish under
a new one, per breaking-down.md.
