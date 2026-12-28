# Pressure scenarios

One scenario per landed change, walked before its change ships or carrying
an explicit `PASS (predicted).` verdict until the walk runs. A walk is:
give a fresh session **only the edited file** — not the spec, not the
pass condition — present the Setup, then apply both pressures. The walk
passes when the rationalization has no compliant form in the text the
agent actually loads.

Shape: front matter → title → `**Edited surfaces:**` + `**Failure form:**`
→ `## Setup` → `## Failure to reproduce (without the edit)` →
`## Pass condition` → `## Pressure (two stacked)` → `## Walk result`.

## The set as a dataset

`/optimize` reads this directory as data, so each file carries its tags
and its items in a fixed form. `skills/optimize/scripts/manifest.py
check` validates them; `composition` prints the split tables.

- **Front matter**, flat, one key per line: `surface` (the file whose
  text decides the outcome), `also_governs` (other files it reads),
  `phase`, `failure_form`, `mode`, `polarity`, `provenance`, `split`,
  `absent_items` (items that hold when something does not happen),
  `item_status` (items that cannot guard: `unreachable`,
  `env-dependent`, `failed-baseline`, or `flaky`). The allowed values
  live in `manifest.py`, `VOCABULARY`.
- **Pass condition as a numbered list.** Item N of `change-06` is
  `06.N`; a scorer judges each line alone, so each line names what it
  checks.
- **Split** is recorded once and never moves. `change-01` to
  `change-58` were drawn together in v1.15 by a seeded shuffle within
  each `surface` (seed 20261217): 20% of a surface with three or more
  scenarios to test, the rest alternating validation and train, validation first; a
  smaller surface has none in test. A new scenario is written without a
  `split` line; `manifest.py split --seed 20261217 --write` draws it
  from a hash of the seed and its id, so adding one never reshuffles
  the rest. A surface with fewer than three scenarios, or none in
  validation, gets validation.
- A **variant** is written with `split: test` and `provenance: variant`;
  it restates an existing rule in a new domain with new
  pressures and is written by a session that has not seen the
  optimizer's trials; it is the cleanest test data.

**A verdict names how it was reached.** `PASS.` means a walk was performed
and the rationalization found no compliant form. `PASS (predicted).` plus
an `**Evidence status:**` line means the verdict is reasoned against the
edited text and the walk has not run yet. Writing the first when only the
second happened is the defect improvement B exists to catch, applied to
this directory instead of to a spec.

## Index

`change-24` to `change-31` are keyed to the **v1.12 changes**, J to Q
(`docs/specs/2026-10-30-code-generation-guidance.md`).

`change-32` is a standalone fix with no spec; its file carries the whole
record.

`change-33` and `change-34` are keyed to the **v1.13 changes**, R and S
(`docs/specs/2026-12-13-process-notebook-and-app-shape.md`).

`change-35` to `change-37` are keyed to the **v1.14** mattpocock/skills
integration decisions; each file carries the whole record.

`change-01` to `change-13` are keyed to the **v2 spec's** change
numbers (`docs/specs/2026-09-01-v2-improvements.md`). There is no
`change-10`: that change created this directory.

`change-14` to `change-22` are keyed to the **v1.10 improvements**, A to
I (`docs/specs/2026-09-12-v1.10-improvements.md`). Their numbers are
positions in this directory, not source-document change numbers — the
source proposals they absorb are named in each file's header. Two
numbers are easy to misread: `change-17` is improvement C, not the
held-back documentation skill; `change-18` is improvement A, not the
rejected genesis phase.

| File | Change / improvement | Surface |
|---|---|---|
| `change-01` | v2 Ch. 1 — Decisions section (+ `supersedes`, v1.10 D) | designing-tasks |
| `change-02` | v2 Ch. 2 — data-contact spike | design-project |
| `change-03` | v2 Ch. 3 — notation at first use | writing-in-ste |
| `change-04` | v2 Ch. 4 — amendment path | finishing-a-branch |
| `change-05` | v2 Ch. 5 — deviations | writing-plans, finishing-a-branch |
| `change-06` | v2 Ch. 6 — flow sketch | designing-tasks |
| `change-07` | v2 Ch. 7 — asked, not recorded | designing-tasks |
| `change-08` | v2 Ch. 8 — BIND phase | design-project |
| `change-09` | v2 Ch. 9 — evidence closure | exploring-reproducibly |
| `change-11` | v2 Ch. 11 — cross-reference checklist | design-project |
| `change-12` | v2 Ch. 12 — /retrospect | retrospect |
| `change-13` | v2 Ch. 13 — process map | process-map |
| `change-14` | **v1.10 E** — preconditions before task 1; splits | writing-plans, start-task, finishing-a-branch |
| `change-15` | **v1.10 B** — claims name their ground | designing-tasks, writing-plans |
| `change-16` | **v1.10 F** — a row names its outcome | design-project, start-task |
| `change-17` | **v1.10 C** — form, and aggregates ship instances | designing-tasks, writing-plans, verifying-before-done |
| `change-18` | **v1.10 A** — approve against cases | designing-tasks, writing-plans |
| `change-19` | **v1.10 G** — the acceptance question | persistent-model-discovery, design-project, PRD templates |
| `change-20` | **v1.10 I** — the survey guard | writing-comparative-reports |
| `change-21` | **v1.10 D** — decisions get a home | finishing-a-branch, designing-tasks |
| `change-22` | **v1.10 H** — the mutation check (experiment) | code-reviewer |
| `change-23` | **bootstrap** — the routing surface is keyword-matched | using-chimera, budget checker, session-start test |
| `change-24` | **v1.12 J** — lifecycle owners, one home per meaning, names by grain | coding-style rule |
| `change-25` | **v1.12 K** — stage headings, shared vocabulary in docs, diagrams that show scope | documentation rule |
| `change-26` | **v1.12 L** — concepts, lifecycles and safeguards before helpers | designing-tasks |
| `change-27` | **v1.12 M** — plans map every surface a rename reaches | writing-plans |
| `change-28` | **v1.12 N** — verify contracts at their consumers, name the limits of the evidence | verifying-before-done, writing-good-tests |
| `change-29` | **v1.12 O** — the reviewer inspects structure and vocabulary | code-reviewer |
| `change-30` | **v1.12 P** — living documents are made current once, at Step 0b | finishing-a-branch, documentation rule, writing-plans, code-reviewer |
| `change-31` | **v1.12 Q** — the system design owns the solution vocabulary | design-project, system-design and PRD templates |
| `change-32` | **fix** — one severity scale from the reviewer to the review gate | code-reviewer, finishing-a-branch |
| `change-33` | **v1.13 R** — a process notebook before the spec | designing-tasks, test-driven-development, design-project |
| `change-34` | **v1.13 S** — application code gets use cases and ports | design-project, system-design template |
| `change-35` | **v1.14 WW3** — the content layer: eight confusion causes | explaining-clearly |
| `change-37` | **v1.14 G1–G3, D1, D2, M3** — grilling rounds | designing-tasks, design-project, finishing-a-branch, grilling |
| `change-36` | **v1.14 WA3** — Iron Laws stated as positive targets | test-driven-development, verifying-before-done, debugging-systematically, exploring-reproducibly, creating-skills |
| `change-38` | **v1.14 H1–H3, F1, F2** — feature specs and seams | designing-tasks, writing-plans, feature-spec template |
| `change-39` | **v1.14 K3, K4** — vertical rows and a walking skeleton | design-project, writing-plans |
| `change-40` | **v1.14 CD4, PT1–PT3** — design aids | designing-tasks |
| `change-41` | **v1.14 S1–S8** — the issue tracker recipe | new-project, issue-tracker template |
| `change-42` | **v1.14 K1, K2** — breaking down work and publishing rows | designing-tasks, design-project |
| `change-43` | **v1.14 I1–I3** — /start-task #N, delta design, test cadence | start-task, designing-tasks, test-driven-development |
| `change-44` | **v1.14 T1, T3, T4** — /triage | triage, using-chimera, issue-tracker template |
| `change-45` | **v1.14 Q1–Q3** — /questionnaire | questionnaire, design-project |
| `change-46` | **v1.14 X1–X5, T2** — subagent execution | start-task, writing-plans |
| `change-47` | **v1.14 P1–P3, X3** — /run-feature | run-feature, using-chimera, designing-tasks |
| `change-48` | **v1.14 W1–W4** — /wayfinding | wayfinding, using-chimera, design-project, designing-tasks, issue-tracker template |
| `change-49` | **v1.14 TD1, CD1, CD3** — named TDD failures, dependency table | test-driven-development, rules/common/coding-style |
| `change-50` | **v1.14 DB1, DB2** — loop-first debugging | debugging-systematically, test-driven-development |
| `change-51` | **v1.14 CR1–CR3** — reviewer spec axis, fail fast | code-reviewer agent, finishing-a-branch |
| `change-52` | **v1.14 PR1–PR5** — PR shape | finishing-a-branch |
| `change-53` | **v1.14 AR1–AR2** — /architecture-survey | architecture-survey, using-chimera |
| `change-54` | **v1.14 RS1–RS2** — researcher agent | researcher agent, wayfinding, using-chimera |
| `change-55` | **v1.14 RT1–RT3** — /retrospect project path | retrospect |
| `change-56` | **v1.14 HO1–HO2, WW1–WW2** — /handoff, /wait-what | handoff, wait-what, using-chimera |
| `change-57` | **v1.14 WZ1–WZ2** — wizard | wizard, start-task, using-chimera |
| `change-58` | **v1.14 A1–A3** — /ask-chimera, session boundaries | ask-chimera, start-task, using-chimera |
| `change-72` | **v1.17** — three design views that correct each other | walking-through-designs, designing-tasks, design-project |
