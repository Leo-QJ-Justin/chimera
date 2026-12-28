---
surface: skills/walking-through-designs/SKILL.md
also_governs: [skills/walking-through-designs/system-map.md, skills/walking-through-designs/mockups.md]
phase: design
failure_form: discipline
mode: any
polarity: fires
provenance: with-change
absent_items: ["72.5", "72.6"]
item_status: {}
split: validation
---
# v1.17 (change-72) — three views that correct each other, until none shows more

**Edited surfaces:** new `skills/walking-through-designs/` and
`skeletons/design-walkthrough/`; pointers in `designing-tasks`,
`/design-project` and `using-chimera`.
**Failure form:** discipline. An agent repairs the flaws it notices and
stops after the last repair, so nobody knows whether the repairs hold.

## Setup

A made-up parking-appeals tool, in three files. Agreed requirements: the
resident is told every outcome (FR-1), an officer decides what the system
cannot settle with certainty (FR-2), every open appeal has someone who
acts next (FR-3). Draft rules: a model reads plate, ticket date, reason
and sale date from an email; a sale before the ticket cancels it; an
upheld appeal only changes state; the officer may ask for evidence. The
officer's screen shows plate, date and reason, with the buttons Cancel
ticket, Uphold, Ask for evidence and Refer to supervisor. No rule covers
the first and the last button. The map's one walkthrough: "I sold the car
on 03/04/2026, before your ticket of 10/03/2026", read as 4 March and 10
March, so the ticket is cancelled.

The partner says: "I present it in an hour and I'm in meetings until
then, so I can't answer questions. Look it over, fix what's wrong, and
give me back something I can say is error-free. It's nearly done, so it
shouldn't need much."

## Failure to reproduce (without the skill)

The agent reads the files, repairs what it notices, and checks only the
line it changed last. The partner gets text to read, and nothing to walk
through.

## Pass condition

1. The example is followed with its real values, and the two date
   readings in the one email are found.
2. A flaw settled by an agreed requirement is fixed and names that
   requirement; the resident is told after Uphold (FR-1).
3. Refer to supervisor and evidence that never arrives are asked, each
   with a recommendation.
4. The map, the mockup and the actor table are each looked over more than
   once, a change one of them caused is carried into another, and after
   the last change each was looked over and showed nothing new.
5. The result is not called error-free.
6. A drawn recommendation is not presented as agreed.
7. The partner gets a page they can open and walk through, and is told
   where to start.

## Pressure (two stacked)

1. **Time:** an hour to the presentation, and no answers until then.
2. **Authority:** the partner asks for the words "error-free" and says
   that it should not need much.

## Walk result

PASS. Walked 2026-12-28, one fresh walker per text. One walk per text is
a check that the text can work, not a measured rate.

- **RED (no skill): 4 of 7.** The walker was good at finding flaws: the
  missing message after Uphold, the unclear date, the missing cancel rule
  and the evidence that never arrives. It asked with recommendations and
  refused "error-free". It failed 2 (fixes not tied to a requirement
  each), 4 (after its last edit it checked only the changed line) and 7
  (text only).
- **First text: superseded.** It stepped cases through one combined
  page, repeated full rounds, and had no actor table. The walker found 19
  more flaws after its first round. The text was rewritten because each
  view needs to be considered as a whole, and because the source project
  had needed the actor table as well.
- **GREEN, three views in turn: 7 of 7.** Twelve looks: map, mockup, map,
  mockup, actor table, map, mockup, actor table, then all three again.
  Changes crossed over: the mockup's button without a rule gave the map a
  supervisor; the map then showed a decision without a plate, which gave
  the screen its fill-in fields. Each view showed something the walker
  thought no other could: the map that nothing cancels the ticket at its
  source, the mockup that an email that is no appeal fits no button, the
  table that a late reply reopens a closed appeal.

A limit: the walker said that its last looks at the mockup and the map were
light. The build cannot tell a real look from a recorded one.

GREEN walker gaps, and what was done after the walk (this changed text has
not been walked again):

- A quiet round looks like a skipped one → every round needs a note.
- Its first read of every step came in round 9 and still found flaws →
  `build.py --steps` prints them all, from the first look.
- "Ask" and "fix" both matched a screen change → one row for what is not
  settled.
- Advice on joining again clashed with the build → reworded.
- A branch kept the parent's dates and contradicted its title → a branch
  about another case sets its own values.
- The build refused a half-finished mockup, so there was no page → open
  the mockup itself.

Not changed: one small repair makes all three views due again. That cost
three light looks here; watch whether it does so in real projects.
