# Design walkthrough

One page that shows a design from three perspectives on the same example:
the system (a map of the parts), the user (a mockup) and the data (before
and after each step). The skill that uses it is
`skills/walking-through-designs/`. The content here is made up.

| File | Holds | Edit it? |
|---|---|---|
| `system-map.yaml` | Parts, connections, decisions, walkthroughs, rounds, findings | Yes, this is the design |
| `mockup.html` | One screen per thing a person sees | Yes, or delete it when nobody sees a screen |
| `build.py` | The checks, and the step that writes the page | No |
| `page.html` | The renderer, without project content | No |
| `system-map.html` | The built page: one file, opens offline | Never; build it |

```bash
cp -r <chimera>/skeletons/design-walkthrough project/walkthroughs
uv run project/walkthroughs/build.py          # check, then write the page
uv run project/walkthroughs/build.py --done   # also fail while something is left to do
```

`uv` installs the one dependency, PyYAML, by itself. Without `uv`:
`python build.py` in an environment that has PyYAML.

The build stops on a broken reference, a step that uses a value nobody
set, a part that acts before anything reaches it, a branch without a
walkthrough, a person without a `user` entry, or a mockup whose buttons
differ from the actions the map allows. It does not know whether a rule
is right; that is what walking through it is for.

`system-map.html` contains everything in the YAML and the mockup, so
share it only with people who may see both.
