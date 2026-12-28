---
name: walking-through-designs
description: Use when a design has several parts, a person who uses it, or data that changes on the way, and before that design is presented, approved or changed
---

# Walking Through Designs

Rules that read well one at a time still fail together, and no single
picture shows every failure. Draw the design as three views and let them
correct each other: what one shows changes the design, and a changed
design shows something new in the others.

| View | Shows | Reveals |
|---|---|---|
| **System map** | every part, what passes between them, and what the data looks like at each step | a part with no job, a missing arrow, a value nobody provides or that reads two ways, a path with no ending |
| **Mockup** | what each person has in front of them, usable by clicking | an action they need and lack, a choice that makes no sense, a form that fits one case only |
| **Actor table** | every state a case can be in, against every person | a person nobody thought about at that stage, and what happens when someone does nothing |

Leave a view out only when it has nothing to show (a nightly batch job
has no mockup and no actor table), and say so in one line.

**REQUIRED:** the views live in `project/walkthroughs/`, copied from
[skeletons/design-walkthrough/](../../skeletons/design-walkthrough/).
Load [system-map.md](system-map.md) before drawing the map and
[mockups.md](mockups.md) before drawing the mockup or reading the actor
table.

## The loop

1. **Start from what is agreed.** List the approved requirements and
   rules. They decide later which fixes are yours to make.
2. **Draw the map**, with one realistic case followed through it, real
   values included where there are some.
3. **Look over one view as a whole.** First ponder it without following a
   case, with the questions in its file. Then follow every walkthrough
   in it, every step in one go: `build.py --steps` prints them. Write
   what you see, not what the design intends.
4. **Log each flaw as a finding, then fix it or ask** (next section).
   Fix the rule or requirement and the map, not only the view that
   showed the flaw: a button added to the mockup alone hides it.
5. **Carry the change into the other views.** From mockup or table to
   map: what part, arrow, field, state or path must exist for this to be
   possible? From map to mockup and table: who sees this new state or
   value, and what can they do?
6. **Build, then look over the next view:** map, mockup, actor table,
   map again. Draw the mockup only after a first look over the map.
   Record a round only after looking, with a note of what you looked at.
   When the build refuses a half-finished mockup, open `mockup.html`
   itself.
7. **When all three are quiet, try harder cases:** two at the same time,
   a change of mind halfway, an old case after a rule change, the first
   and the last allowed value.

Never draw the views once and check that they match: three views that
agree can be wrong together. Each turn asks what this view shows that
the last one could not.

## Fix or ask

The first row that matches decides.

| The answer | Do |
|---|---|
| repairs something you proposed yourself | Correct it, logged as `reworked`, never as a fix. |
| follows from an agreed requirement or rule | Fix it. Log the change and the line it follows from. |
| is not settled by them: a gap, two rules in conflict, a new action, a new mechanism, someone else who decides | Ask, with a recommendation, even when your answer looks obvious. |
| needs a real user or data you do not have | Log it as a question for them. Never invent the answer. |

Keep working on everything a question does not block. Draw a
recommendation only where a walkthrough cannot reach its ending without
one, and mark it `proposed`: a drawn mechanism reads as an agreed one,
and each brings flaws of its own.

## When to stop

Stop when all of these hold:

- since the last change to the design, every view has been looked over
  and none showed anything new, harder cases included;
- every branch has a walkthrough, every walkthrough has an ending, and
  every row of the actor table has an answer;
- what is left is questions for your human partner or for real users.

`build.py` lists what is still missing. It finds broken links and dead
ends, never a wrong rule. Say "the last look over each view found
nothing new", never "error-free".

## Give it to your human partner

Send three things, in this order:

1. the questions that block the next approval, each with your
   recommendation, then the rest in a line each;
2. the fixes you made, one line each, with what each follows from;
3. `system-map.html`: ask them to look over the map first, then use the
   mockup as each person.

You know what the design is supposed to do; they do not have that blind
spot. What they find goes through the loop again.
`build.py --done` passes after their look and their answers.

## Afterwards

The walkthrough endings become *Done when* lines, traced cases and
tests. When a later task changes a flow, change the map first, walk what
the page lists under "Walk these again after a change", and show that
list with the design. Finishing the branch updates the page
(chimera:finishing-a-branch, Step 0b).
