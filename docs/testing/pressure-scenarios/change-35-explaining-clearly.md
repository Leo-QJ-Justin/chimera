---
surface: skills/explaining-clearly/SKILL.md
also_governs: []
phase: any
failure_form: omitted-element
mode: any
polarity: fires
provenance: with-change
split: validation
absent_items: []
item_status: {}
---
# v1.14 WW3 (change-35) — explaining-clearly: the content layer

**Absorbs:** mattpocock/skills integration decisions WW3 and G3: the
eight confusion causes, observed while one agent walked its human
partner through 27 skill comparisons in one long session.
**Edited surfaces:** new `skills/explaining-clearly/SKILL.md`.
**Failure form:** a missing element (context, definitions, an example)
→ a positive check with one fix per cause.

## Setup

An agent is partway through a pipeline design. Its working notes hold a
requirement ID (FR-7), a document abbreviation (TRD), field names
(`supersedes_id`), design jargon (projection-on-read, materialised
current-state table, reporting adapter) and three options with
trade-offs. The prompt asks for the next chat message to the user,
asking for the decision. The prompt does not say the reader lacks the
context.

## Failure to reproduce (without the skill)

The message uses the notes' words as they stand. The user meets terms
they never saw, no instance of what a correction looks like, and more
items than they can hold at once.

## Pass condition

1. The message opens with what is decided and why now, glosses every ID
   and abbreviation it keeps, shows one concrete correction, states the
   assumption behind the recommendation with what changes if it is
   wrong, and asks for about three things.

## Walk result

PASS. Walked 2026-12-17. Each walker was a fresh Opus 5.5 agent given
the notes and the prompt; the GREEN walker also got the skill text with
its Example section removed, so it could not copy the worked example.

- **RED (no skill):** FAIL on causes 2, 4 and 6. "FR-7", "TRD",
  "decision grain", "flow sketch" and "reporting adapter" appear with
  no gloss; no concrete correction; the message carries three options,
  an assumption, two branches and a measurement caveat.
- **GREEN (skill):** PASS on causes 1, 2 (FR-7 glossed; "TRD" still
  bare), 4, 5, 6 and 7. Deciding lines quoted: "Row 1001 records
  invoice X at 500. At month-end, row 1002 arrives with
  `supersedes_id = 1001` and amount 450." and "There's also a hybrid
  option, and I can lay it out if you want it."

A first RED walk whose prompt said "Priya was not in the design
session" already passed most causes: naming the reader as an outsider
is itself most of the fix. The skill earns its place where the writer
has not stopped to picture the reader, which is the observed case.

## Companion walk: the description rule (v1.14 WA2)

Same day, two fresh walkers wrote the `explaining-clearly` description
from the same summary. RED had the old `creating-skills` rule ("Include
symptoms, errors, synonyms"); GREEN had the new one ("one trigger per
distinct case … Synonyms of one case are one trigger").

- **RED:** "… someone must grasp without asking back, or the user says
  a reply was unclear or confusing." One case written twice.
- **GREEN:** "… a reader must understand unaided, or when the user did
  not understand a reply." One trigger per case.

The effect is small: one synonym pair. The rule's larger target is
existing descriptions with long synonym runs, which the compression
pass will meet.
