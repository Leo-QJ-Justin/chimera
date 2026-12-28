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
- **Walkthroughs:** the first is the normal path. The others branch from
  a step (`from: W1#decide`) and either end or join again (`rejoin`).
  Join again only where the rest is the same for this case; when the
  person now sees or decides something else, walk on to the ending.
  A walkthrough nobody agreed to yet gets `status: proposed`.
- **`reads` and `sets`:** what a step needs and what it adds. This is
  how the build finds a step that uses a value nobody has set.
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
