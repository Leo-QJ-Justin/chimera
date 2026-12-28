# Chimera improvement spec — 2026-12-28: walking through a design

> Written in Simplified Technical English (ASD-STE100 register). Audience:
> an agent that edits the chimera repository. Each section states a
> decision and its reason.

**Mode:** build. **Branch:** `claude/project-thread-8jttxy`. **Status:**
draft, for review in the pull request.

## Problem

Chimera designs in text: rules, tables, module lists. Each line can be
right while the whole is wrong. Two private projects, an application with
model calls and a machine-learning pipeline, used pictures of the design
during development. They showed three things:

1. A map of the parts, with one example followed through it, shows steps
   that miss an input and paths with no ending.
2. The map alone is not enough. A mockup shows flaws that the map cannot,
   because it takes the view of the person who uses the system.
3. A table of every state against every person showed five more gaps
   that neither the map nor the mockup had shown.
4. The views changed each other in turns. No single pass found all of it.
5. The two projects each had their own copy of the page and the build
   script. The copies had moved apart.

Chimera had no step that uses such pictures, and allowed a mockup only
where a `frontend/` module exists.

## What is added

| Piece | Path | Role |
|---|---|---|
| Skill | `skills/walking-through-designs/` | The loop, what to fix and what to ask, when to stop |
| Starter kit | `skeletons/design-walkthrough/` | One build and one page with tabs. Two examples: `equipment-loans` (people use it) and `leaf-disease` (a pipeline) |
| Test | `tests/test-design-walkthrough.py` | Plants one flaw per check and expects the build to refuse it |

Several views show one design, each on its own tab of one page:

- **system map,** always: the parts, what passes between them, the data at each
  step;
- **mockup,** when people see screens: what each person has in front of
  them;
- **a drawing of the project's own,** when a flaw would sit in the data:
  what the steps do to made-up cases. A trial script computes it;
- **actor table,** when a case waits in stages: every state against every person. The build makes the
  rows from all combinations, so that a gap is an empty row and not a row
  that nobody wrote.

`system-map.yaml` is the one source of names, connections and cases. The
page gives it to every tab, so that a changed name changes everywhere. A
tab of the project's own has a free form. A map needs only parts,
connections and walkthroughs; all else is optional.

## The loop

```mermaid
flowchart LR
  map[look over the map] -->|new states, paths, values| others[look over each other view]
  others -->|missing actions, forgotten people, damaged data| map
  map & others -->|a finding| fix[fix it, or ask the partner]
  fix -->|changed design| map
  others -->|no view shows anything new| partner[partner looks and answers]
  partner -->|findings| fix
```

The looks run one after another. Each look first considers the whole
view, then follows every walkthrough in it. A change makes the earlier
looks out of date, so the views are looked over again. No log of the
looks is kept.

## Where it runs

| Moment | What happens |
|---|---|
| `/design-project`, before the PRD | First loop, on a rough map sketched from the brainstorm, the data brief and the approved commitments, or from the distilled documents. Its results go into the PRD; the endings become *Done when* lines |
| `/design-project`, system design | The map is updated to the modules and walked again |
| `designing-tasks`, before the design is presented | When a task adds or reshapes a flow, or the project has a map |
| `finishing-a-branch`, Step 0b | Unchanged. It already updates documents that the diff made stale |

## Decisions

| Decision | Rejected | Trigger to revisit | Supersedes |
|---|---|---|---|
| Log only open questions and changes made without asking | A log of every look: it records a claim, not a look, and in the test it was filled in afterwards | Views are skipped in real projects | none |
| One page per project with a tab per view; the views take turns | One combined picture stepped through case by case: it hid the whole of each view. A file per view: the partner had to open several files to see one design | A view finds nothing in three projects | none |
| The actor table is built from the map; only empty rows are written by hand | A table written by hand, which repeats what the walkthroughs say | none | none |
| The agent fixes what an agreed requirement settles, and asks the rest | Ask about every flaw; or fix every flaw | A partner reverses a logged fix twice | none |
| Stop when every view, looked over since the last change, shows nothing new; never say "error-free" | A fixed number of looks | The views keep changing without the design improving | none |
| The map owns parts, connections and walkthroughs; the design document links to it | Both hold them | Generated sections prove useful | the module table and data flow, in projects with a map |
| A skill of its own, loaded on demand | Text in `/design-project` | none | none |
| Shared tabs for all projects, and tabs of the project's own that read the same map | The same fixed tabs everywhere: a pipeline has no screens or stages. A page per project: the copies moved apart | Two projects need the same new drawing | the per-project copies |
| A trial script computes what a data tab shows; the build compares it with what each walkthrough expects | Pictures drawn by hand, which show what the author believes | none | none |
| Mockups allowed without `frontend/` | Keep the limit | none | design-aids PT3 condition |
| Word ceilings raised by about 35 to 120 words in four places outside the skill | Cut other text first | The next compression pass | none |

## What the build checks, and what it cannot

It refuses: unknown or missing keys, values that YAML cuts or changes,
broken references, a value used before it is set, a part that acts before
anything reaches it, an action or branch that leads nowhere, a person
without a view, a mockup that disagrees with the map, a fix without its
basis, an expectation without a result, and a listed code file that does not exist. It reports, without
refusing: unused connections, a mockup screen the map does not know, an empty actor row, a trial result
that is not what was expected, and unanswered questions. It does not read
the project's own tabs.

It does not know whether a rule is right, whether people understand a
screen, or whether a view was really looked over again.

## Evidence

- `change-72`: one walk without the skill and one with it. Without it the
  agent found flaws well, but did not repeat a full round and gave nothing
  to look at. With it, the three views took turns twelve times and each
  showed flaws that the others had not. A second walk, on a pipeline
  with the present page, is recorded there too.
- A trial of the project's own tabs on the leaf design: a fresh agent drew
  photos after each step. They showed flaws it had not seen by reading:
  the ends of the leaf fell in no tile, and its own replacement for the
  leaf finder failed on weeds. The shared file found no flaws; it kept the
  names equal.
- `tests/test-design-walkthrough.py`: every planted flaw is refused.

## Deferred

| Item | Trigger |
|---|---|
| Generate the module table of the design document from the map | A project edits both and they disagree |
| Shared fragments for walkthroughs that repeat steps | A map passes 20 walkthroughs |
| Splitting one map into levels, with links between pages | A map passes 15 parts |
| Moving the two existing private maps to the shared page | Their next edit |
| Measuring the skill with repeated walks | The first `/optimize` run that touches it |
