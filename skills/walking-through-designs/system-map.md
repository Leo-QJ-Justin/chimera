# Walking Through Designs — the system map

> Sibling of `SKILL.md`. **Load when:** you are about to write or change
> `project/walkthroughs/system-map.yaml`.

Copy the folder [design-walkthrough](../../skeletons/design-walkthrough/)
to `project/walkthroughs/`. Its `system-map.yaml` is a complete made-up
example: keep the keys, replace the content. Then:

```bash
uv run project/walkthroughs/build.py
```

It writes `system-map.html`, one file that opens offline by double-click,
or lists every error and writes nothing. The YAML, the mockup and the
page go into the same commit. Never edit the page. An earlier draft map
or mockup becomes a pointer to this folder.

## Ponder it

Look at the whole map before following a case, and again after every
change that came from the mockup or the actor table:

- What wakes each part? What would be lost without it? Do two parts do
  one job, or does one do two?
- Is a part in the wrong column or row? An arrow across a column is an
  agreement with someone else: do they know?
- Who writes each store, who reads it, and what does one row mean?
- Does each name mean one thing, everywhere?
- What is still `proposed` or `open`, and what waits for it?
- Which state can a case enter and not leave?

## What goes in

- **Parts:** the names the system design uses, one part per module,
  store, outside system or person. More than about fifteen parts means
  two levels: draw one map per area.
- **Position:** a column is who owns the part; a row is how often it runs
  or how long it lasts. Choose the rows so that a part in the wrong row
  is a visible mistake.
- **Status:** `given`, `decided`, `proposed`, `open`, `future`. A part
  is `decided` only after your human partner said so.
- **Connections:** the arrow follows the data. A lookup is one arrow,
  from the store to the reader.
- **Decisions:** every open question that would change the drawing, with
  its options, which one is drawn, and who or what it waits on. The
  finding that raised it names the decision and does not repeat it.
- **States, only when a case waits in stages:** every stage it can be in.
  The page builds the actor table from them.
- **Walkthroughs:** the first is the normal path. The others branch from
  a step (`from: W1#decide`) and either end or join again (`rejoin`).
  Join again when the choices from there are the same, and say in the
  step before what the person now knows that they did not; walk on to an
  ending when the choices differ. A branch keeps its parent's values:
  when it is about another case, set its own.
  A walkthrough nobody agreed to yet gets `status: proposed`.
- **`records`, `reads` and `sets`, when following values helps:** what a
  step needs and what it adds. This is how the build finds a step that uses a value nobody has set.
- **Code:** once files exist, list them on the part. The page then says
  which files to open to change it, and the build fails when one moves.

## One home

The map owns the parts, their connections and the walkthroughs.
`project/design.md` links to it instead of repeating them in its module
table and data flow, and keeps what the map does not hold: contracts,
safeguards, risks. Rules stay in their own document; a step names its
rule (`rule: R4`) and the build checks that the rule exists.

## Data to look at

Give a step `data.before` and `data.after` with real values: the email
and the fields taken from it, the row before and after cleaning. For an
image, a table or a chart, save a picture beside the map and name it in
`data.picture`. Where data is confidential, the committed map holds
made-up values that show the same difficulty, and says so.
