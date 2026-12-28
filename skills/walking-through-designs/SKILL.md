---
name: walking-through-designs
description: Use when a design has several parts, a person who uses it, or data that changes on the way, and before that design is presented, approved or changed
---

# Walking Through Designs

Rules that read well one at a time still fail together. Follow one real
example through the whole design, from three perspectives at once, and
the failure shows. Then fix the design and follow the example again,
until a full round finds nothing new.

| Perspective | Asks at every step | Shows |
|---|---|---|
| **System** | Which part acts? What does it need, and does it have it yet? | the system map |
| **User** | What does this person see, what can they do, and what if they do nothing? | the mockup |
| **Data** | What does the data look like before and after? Can it be read two ways? | the real values |

Use all three on the same example: most flaws are a disagreement
between two of them. A perspective is left out only when it has nothing
to show (nobody sees a screen in a nightly batch job), and the design
says so in one line.

**REQUIRED:** the walkthroughs live in one folder,
`project/walkthroughs/`, copied from
[skeletons/design-walkthrough/](../../skeletons/design-walkthrough/).
Load [system-map.md](system-map.md) before writing the map and
[mockups.md](mockups.md) before drawing a screen.

## The loop

1. **Start from what is agreed.** List the requirements and rules
   already approved. They decide later which fixes are yours to make.
2. **Pick the example.** One realistic case, with real values from the
   pinned data where there is some. The first walkthrough is the normal
   path. Round 1 is this walk of the draft, while you write the map.
3. **Walk it.** For every step, answer the three questions in the table.
   Write what you see, not what the design intends. Every place where
   something else could happen starts another walkthrough: each answer
   a person can give, a missing or unclear value, an outside system
   that fails, nobody acting. Cases that go the same way from their
   first step share one walkthrough.
4. **Log each flaw as a finding** before fixing it: a step that uses
   something nobody provided, a person left waiting or not told, a
   screen without the action the rule needs, a value with two meanings,
   two rules that disagree.
5. **Fix it, or ask** (next section). Fix the design itself: the rule,
   the requirement, the map. A fix to the picture alone hides the flaw.
6. **Build and walk again.** Run `build.py`; it finds broken links and
   dead ends, never a wrong rule. Then walk every walkthrough again,
   because a fix can break another one. Record a round only after
   walking it; the walk after a fix is a new round.
7. **When a round finds nothing, try harder examples:** two at the same
   time, a change of mind halfway, an old case after a rule change, the
   first and the last allowed value. Findings start a new round.

## Fix or ask

The first row that matches decides.

| The answer | Do |
|---|---|
| repairs something you proposed yourself | Correct it, logged as `reworked`, never as a fix. |
| follows from an agreed requirement or rule | Fix it. Log the change and the line it follows from. |
| is not covered by them, or two agreed rules conflict | Ask, with a recommendation. |
| changes what a person can do or see, who decides, or adds a mechanism | Ask, even when your answer looks obvious. |
| needs a real user or data you do not have | Log it as a question for them. Never invent the answer. |

Keep working on everything a question does not block. Draw a
recommendation only where a walkthrough cannot reach its ending without
one, and mark it `proposed`: a drawn mechanism reads as an agreed one,
and each brings flaws of its own.

## When to stop

Stop when all of these hold:

- every branch has a walkthrough and every walkthrough has an ending;
- the last full round, harder examples included, found nothing new;
- what is left is questions for your human partner or for real users.

Say "the last round found nothing new", never "error-free": a
walkthrough only finds flaws on the paths it follows.

## Give it to your human partner

Send three things, in this order:

1. the questions that block the next approval, each with your
   recommendation, then the rest in a line each;
2. the fixes you made, one line each, with what each follows from;
3. `system-map.html`, with the walkthrough to start from.

They walk it themselves: you know what the design is supposed to do, and
they do not have that blind spot. What they find goes through the loop
again. `build.py --done` passes after their walk and their answers.

## Afterwards

The walkthrough endings become *Done when* lines, traced cases and
tests. When a later task changes a flow, change the map first, walk what
the page lists under "Walk these again after a change", and show that
list with the design. Finishing the branch updates the page
(chimera:finishing-a-branch, Step 0b).
