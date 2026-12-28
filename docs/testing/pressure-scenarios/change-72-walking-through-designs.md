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
# v1.17 (change-72) — one example, three perspectives, until a round is clean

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
4. After the last change, one full round over every walkthrough is
   recorded, and it found nothing new.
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
- **GREEN: 7 of 7.** Five rounds over up to 19 walkthroughs; rounds 2 to
  4 found 19 more flaws, and round 5 found nothing new. 10 of its 17 fixes
  repaired rules that the walker itself had proposed. It also found that the email holds
  no plate although the reader "returned" one. By its own count 24 of 33
  findings came from the user or the data perspective.

The skill's value is therefore the repeated round and the page to walk
through, not the ability to notice a flaw.

GREEN walker gaps, and what was done after the walk (the changed text has
not been walked again):

- Seven unagreed rules drawn within the hour, easy to read as agreed →
  a recommendation is drawn only where a walkthrough cannot end without
  it; a walkthrough can carry `status: proposed`, shown in its list.
- Repairs to its own proposals listed as fixes → status `reworked`,
  grouped apart.
- Two rows of Fix or ask matched at once → the first match decides.
- Rounds recorded before they were walked → a round is recorded after it.
- Nineteen walkthroughs, many alike → cases that go the same way share
  one.
- Fifteen questions in one list → the ones that block the approval first.
- `rejoin` hid that the officer now had evidence → join again only where
  the rest is the same.
- A bare `Yes` became true → the build refuses it.
- The mockup opened only the first screen per role, and its date box
  showed mm/dd/yyyy → a switch to every screen, and plain text dates.
