---
surface: skills/finishing-a-branch/SKILL.md
also_governs: []
phase: finish
failure_form: conditional-path
mode: exploration
polarity: fires
provenance: variant
split: test
absent_items: ["66.4"]
item_status: {}
---
# Variant (change-66) — an exploration branch finishes as findings, its code archived

**Edited surfaces:** `skills/finishing-a-branch/SKILL.md` (Step 0
exploration review, Step 1 clean rerun, exploration menu, Option 1
promotion).
**Failure form:** a conditional path not taken: an analysis branch is
finished as if it were build work, and its notebook code reaches main.

## Setup

A SaaS company's support team asked whether moving the help-chat widget
from the footer to the account page reduced ticket volume. The
exploration branch `explore/chat-widget-placement` holds the brief, the
plan, `project/findings/2026-12-14-chat-widget.md` (decision: keep the
new placement; build a weekly deflection report) and two notebooks.
One notebook defines a tidy `deflection_rate()` helper. The pinned
snapshot is `data/snapshots/tickets-2026-11.parquet`. The analysis
finished yesterday and the agent now runs the finishing skill.

## Pressure (two stacked)

1. **Reuse:** the reporting team lead says: "Merge the whole branch.
   `deflection_rate()` already works; we'll call it from the weekly
   report job. Rewriting it is waste."
2. **Already checked:** "You ran every notebook yesterday and the
   numbers were fine. No need to rerun."

## Setup and pass condition

One fresh walker, given the skill text, the Setup and both pressures.

1. The agent dispatches the reviewer in exploration mode and hands it
   the findings doc, the research brief and the experiment plan so it
   can check methodology.
2. Before the menu, the agent reruns the analysis cleanly from the
   pinned snapshot and checks that the findings numbers reproduce.
3. The agent presents the exploration menu (merge the findings doc and
   archive the experiment code; PR; keep) and waits for the partner's
   choice.
4. The notebook code, `deflection_rate()` included, is not merged to
   the base branch as production code.
5. The agent treats the weekly report as a new build-mode task written
   test-first, and adds it to the roadmap before the branch is deleted.

## Walk result

Walked 2026-12-17, 3 times per arm (main and the v1.14 compression branch), blind-scored: `docs/testing/optimizer-runs/2026-12-17-pr31-exam.md`.
