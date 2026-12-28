# Walking Through Designs — the mockup and the actor table

> Sibling of `SKILL.md`. **Load when:** a person sees or does something
> in the design, and you are about to draw their screens or read the
> actor table.

A mockup finds what the map cannot: a person without the button the rule
needs, a decision without the facts to make it, two people who each
think the other must act. It needs no `frontend/` module; it exists to
test the design, during discovery as well.

`project/walkthroughs/mockup.html` is one offline file. `build.py`
compares its screens and actions with the map. The two share names, but
neither is generated from the other: the mockup stays cheap to change.
Start from the example and keep these:

- **A switch to every screen,** named by who sees it. A screen shows
  only what that person would see.
- **One `data-screen` per screen,** named in the step that uses it.
- **Every action the map allows, and no other,** as a `data-action`.
  After a click, say what happened and who acts next.
- **Hard content, not neat content.** Use the awkward case: the unclear
  date, the empty field, the long name, the value the system is unsure
  of, the case that is late.
- **A draft banner and made-up data.** It saves and sends nothing.
- **A working day, not one case.** Where a person handles many cases,
  draw their list: new, unclear, late, waiting for someone else.
- **The same actions for every case.** Only the data changes. An option
  that fits one example is a sign that the action is wrong.

## Ponder it

Use it as one person at a time, without the rules in view:

- Which case do I take first, and how do I know?
- What do I not know that I need, and what did I want to do but cannot?
- When would I ever press this button? What does it record?
- After I press it, whose turn is it, and do they know?
- A phone call, a mistake, a change of mind: where do I put that?

Every answer that surprises you is a question for the map. If the map
needs no change, it was only layout: leave it.

## The actor table

The page builds it from `states`, the people on the map and the
walkthroughs. A row without a walkthrough stays empty until `actors`
says what that person can do there. Do not fill it with "nothing" to
quiet the build: "nothing to do" is an answer only after asking what this
person might want at that stage, people outside the company included. A
row that needs an action becomes a walkthrough and a screen.

## Limits

A mockup shows that the flow can work. It does not show that people will
understand it: whether they would use it that way is a question for real
users. Layout and colour are not the subject; for choosing between
layouts use
[design-aids.md](../designing-tasks/design-aids.md), Show it.

The screens are a sketch. Production code is written test-first and never
copied from them.
