# {{Feature name}} — feature spec

> Written in Simplified Technical English (ASD-STE100 register): short
> sentences, active voice, simple tenses, one meaning per term.
> A feature spec covers one capability that spans several roadmap rows.
> A row with no feature spec above it gets a task spec instead.

## Problem
{{What hurts, for whom, today. Concrete and observable.}}

## Solution
{{What the feature is, how it addresses the problem, and what it
deliberately is not.}}

## Requirements added to the PRD
{{Each FR this feature adds, numbered after the PRD's last FR and copied
into `project/requirements.md` when this spec is approved. Same form as
the PRD.}}

### FR-{{N}}: {{short capability name}}
{{Actor}} can {{capability}} {{under conditions}}.
- Done when: {{a testable condition}}

## Seams
{{The module interfaces the tests observe or swap, confirmed with your
human partner before any row starts. Rows inherit them; a row that needs
a new seam asks for it.}}

| Seam | Module | Observed or swapped by tests | Rows |
|---|---|---|---|
| {{interface}} | {{module that owns it}} | {{what the test checks there}} | {{row numbers}} |

## Implementation decisions
{{Choices every row must follow: data shapes, ordering, error policy,
names from the Concepts table. No file paths: rows choose those.}}

## Decisions

| Decision | Rejected alternative | Revisit when | Supersedes |
|---|---|---|---|
| {{judgment call}} | {{what was not chosen, and why}} | {{the event that would reopen it}} | {{what it replaces, or none}} |

## Rows
{{The roadmap rows that realize this feature, each a vertical slice that
names its FRs and seams. Added to `project/roadmap.md` on approval.}}

## Out of scope
{{Bounds this feature does not cover.}}
