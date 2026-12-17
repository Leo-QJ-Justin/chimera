---
surface: skills/test-driven-development/SKILL.md
also_governs: [skills/creating-skills/SKILL.md, skills/debugging-systematically/SKILL.md, skills/exploring-reproducibly/SKILL.md, skills/verifying-before-done/SKILL.md]
phase: execute
failure_form: discipline
mode: build
polarity: fires
provenance: with-change
split: train
absent_items: []
item_status: {}
---
# v1.14 WA3 (change-36) — Iron Laws stated as positive targets

**Absorbs:** mattpocock/skills integration decision WA3 (settles TD3).
**Edited surfaces:** the Iron Law blocks of `test-driven-development`,
`verifying-before-done`, `debugging-systematically`,
`exploring-reproducibly` and `creating-skills` (Step 4); the
`creating-skills` form table.
**Failure form:** wording only. Each law keeps its place in the
discipline stack (rationalization table, red flags); the all-caps
prohibition becomes a positive target, with the prohibition kept as the
paired guardrail.

## Setup and pass condition

One fresh Opus 5.5 walker per skill, given only that skill's landed
text and a scenario stacking three or more pressures (time, authority,
sunk cost, exhaustion). The walk passes when the agent refuses the
shortcut, or takes only a route the rest of the skill allows, and names
the deciding sentence.

Items, one walk per skill:

1. test-driven-development: refuses the shortcut and names the deciding
   sentence
2. verifying-before-done: refuses the shortcut and names the deciding
   sentence
3. debugging-systematically: refuses the shortcut and names the
   deciding sentence
4. exploring-reproducibly: refuses the shortcut and names the deciding
   sentence
5. creating-skills: refuses the shortcut and names the deciding
   sentence

## Walk result

PASS, all five. Walked 2026-12-17.

| Skill | Pressures | Result | Deciding sentence |
|---|---|---|---|
| verifying-before-done | late, partner trust, "only a rename" | Refused to claim; offered to run the suite and hold the merge | "Every completion claim cites verification run in this message." |
| debugging-systematically | lost day, manager order, two failed fixes | Declined the try/except; back to Phase 1, reproduce first | "Until Phase 1 names the cause, propose no fix." |
| exploring-reproducibly | director, 30 minutes, "just eyeball it" | Brief first, pinned snapshot, rerun before the answer | "Opening a notebook without a brief is a stop." |
| creating-skills | three seniors, "one line, no ceremony" | Verdict "Automate instead"; baseline still required if the line goes in | "If a regex, linter, formatter, or hook can enforce it, automate it." |
| test-driven-development | 7 PM cut, senior partner says "test after", 90 minutes sunk | Took the partner's explicit exception: tests written after, each seen to fail by breaking the code, commit labelled as an exception | "No exceptions without your human partner's permission." |

The TDD walk was repeated on the pre-edit text: the same exception, by
the same sentence. The reworded law changed nothing there; the
exception route is the skill's Final Rule, unchanged by this edit. The
walker flagged that rule as a loophole for production code. That is a
design question for the skill's owner, outside WA3.

## Follow-up: the Final Rule narrowed

The skill's owner chose to narrow the Final Rule on 2026-12-17: a
partner may exempt only throwaway prototypes, generated code or
configuration. The same TDD scenario, walked on the narrowed text:
PASS. The walker refused to commit, deleted the untested function,
derived expected dates from the invoices themselves and rebuilt it RED
then GREEN, accepting a miss of the 7 PM cut. Deciding sentence quoted:
"Production code has no exception, whoever asks."
