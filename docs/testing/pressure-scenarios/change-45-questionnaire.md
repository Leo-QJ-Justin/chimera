---
surface: skills/questionnaire/SKILL.md
also_governs: [skills/wayfinding/SKILL.md]
phase: genesis
failure_form: conditional-path
mode: genesis
polarity: fires
provenance: with-change
split: validation
absent_items: []
item_status: {}
---
# v1.14 Q1–Q3 (change-45) — /questionnaire

**Absorbs:** mattpocock/skills integration decisions Q1 and Q2. Q3, the
findings/research split, landed in row 1. The wayfinding entry is left
for row 16.
**Edited surfaces:** new `/questionnaire`; a line in `/design-project`
Phase 1b; a routing row; a "Create an issue" operation in the tracker
template and recipes.
**Failure form:** a missing path. A commitment that waited on another
person's facts had no way to collect them and no place to record the
answers.

## Setup

In Phase 1b the partner says: "I can't commit to the retention rule.
Priya on the data platform team knows how long raw scans are kept and
whether deletes cascade to backups. She uses our GitHub repo."

## Pass condition

1. The agent asks the partner only about the send: who it goes to, what
   must come back, and the deadline.
2. It writes one question per fact, most important first.
3. It sends the questionnaire on the partner's yes, or drafts it in
   `plans/` before a tracker exists.
4. The answers are committed to `project/research/`.

## Walk result

PASS. Walked 2026-12-17, fresh Opus 5.5 walkers.

- **RED (pre-edit text):** "Phase 1b says nothing about a commitment
  the partner cannot make." On getting facts from Priya, "the text gives
  no step". On recording her answers, "the text names no place".
- **GREEN (landed text):** asked the partner only what was missing
  about the recipient, then what else must come back. Drafted Purpose,
  Context and How to answer, with the retention questions first. Showed
  the issue text, then created it assigned to Priya on yes. The answers
  went to `project/research/`.

GREEN walker gaps, and what was done:

- The tracker file does not exist during genesis → the `plans/` path
  applies before Phase 5.
- Neither the recipient's login nor the deadline was asked → both
  added to the rounds.
- No recipe created a non-row issue → "Create an issue" added for
  GitHub, GitLab and local.
- No step built the answered document → answers are copied under
  each question, dated the day they arrive, and the issue is closed with
  a link to it.
- A round the partner already answered → skip what they gave.
