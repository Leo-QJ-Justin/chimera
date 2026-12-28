# Design walkthrough

One page per project that shows a design from several sides, each on its
own tab. Every page has a map of the parts, the cases that run through
them, and the open questions. The tabs in between suit the project. The
skill that uses it is `skills/walking-through-designs/`. Both examples
are made up.

| Example | For | Its tabs |
|---|---|---|
| `examples/equipment-loans/` | a design that people use | Map, Mockup, Actors, Walkthroughs, Questions |
| `examples/leaf-disease/` | a pipeline that works on data | Map, Photos, Training farms, Walkthroughs, Questions |

Open `system-map.html` in either folder to see the result.

| File | Holds | Edit it? |
|---|---|---|
| `build.py` | The checks, and the step that writes the page | No |
| `page.html` | The shared tabs, without project content | No |
| `system-map.yaml` | Parts, connections, walkthroughs, questions and changes | Yes, this is the design |
| `mockup.html` | One screen per thing a person sees | Only when people see screens |
| any other `.html` | A drawing of your own, listed under `tabs` | Yes, in any form |
| `results.json` | What a trial of the steps computed, named under `results` | No; run the script that writes it |
| `system-map.html` | The built page: one file, opens offline | Never; build it |

```bash
kit=<chimera>/skeletons/design-walkthrough
mkdir -p project/walkthroughs
cp $kit/build.py $kit/page.html $kit/examples/equipment-loans/* project/walkthroughs/  # or leaf-disease
uv run project/walkthroughs/build.py          # check, then write the page
uv run project/walkthroughs/build.py --steps  # also print every step, to read in one go
uv run project/walkthroughs/build.py --done   # also fail while something is left to do
```

`uv` installs the one dependency, PyYAML, by itself. Without `uv`:
`python build.py` in an environment that has PyYAML. To build an example
in place, name its folder: `uv run build.py examples/leaf-disease`.

A map needs only `title`, `parts`, `connections` and `walkthroughs`. The
rest is there when the design needs it: `records` and `states` for a case
that carries values or waits in stages, `actors` for the people at each
stage, `lanes` and `bands` to label columns and rows, `decisions`,
`findings`, `tabs` and `results`.

A tab of your own is a complete HTML file. The page puts the map and the
results in its `/*MAP_DATA*/null` slot. To open a walkthrough from it,
call `parent.postMessage({walk: "W1", step: 0}, "*")`.

The build stops on a broken reference, a step that uses a value nobody
set, a part that acts before anything reaches it, a branch without a
walkthrough, a person without a `user` entry, an expectation without a
result, or a mockup whose buttons differ from the actions the map allows.
It lists as left to do an unanswered question, a result that is not what
was expected, and a person nobody has answered for at some stage. It does
not read your own tabs, and it does not know whether a rule is right;
that is what walking through the design is for.

`system-map.html` contains everything in the sources, so share it only
with people who may see all of them.
