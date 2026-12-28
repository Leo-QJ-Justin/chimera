# Walking Through Designs — mockups

> Sibling of `SKILL.md`. **Load when:** a person sees or does something
> in the design and you are about to draw their screen.

A mockup finds what the map cannot: a person without the button the rule
needs, a decision without the facts to make it, two people who each
think the other must act. It needs no `frontend/` module; it exists to
test the design, during discovery as well.

`project/walkthroughs/mockup.html` is one offline file. `build.py`
compares it with the map, and the page shows the right screen at each
step. Start from the example and keep these:

- **A switch to every screen,** named by who sees it. A screen shows
  only what that person would see.
- **One `data-screen` per screen,** named in the step that uses it.
- **Every action the map allows, and no other,** as a `data-action`.
  After a click, say what happened and who acts next.
- **Hard content, not neat content.** Use the awkward case: the unclear
  date, the empty field, the long name, the value the system is unsure
  of, the case that is late.
- **A draft banner and made-up data.** It saves and sends nothing.

Then use it as each person in turn, without the rules in view: click
through every walkthrough in a browser. Ask at each screen: can I tell
what to do, why, and by when? What do I not know that I need? What
happens if I close this and go home?

A mockup shows that the flow can work. It does not show that people will
understand it: whether they would use it that way is a question for real
users. Layout and colour are not the subject; for choosing between
layouts use
[design-aids.md](../designing-tasks/design-aids.md), Show it.

The screens are a sketch. Production code is written test-first and never
copied from them.
