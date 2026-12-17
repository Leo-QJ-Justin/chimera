# chimera

Self-contained personal harness for Claude Code and GitHub Copilot (VS
Code, CLI): a mode-aware development loop with project-genesis and
scaffolding entry points. Skills are adapted from
[Superpowers](https://github.com/obra/superpowers) (Jesse Vincent, MIT) and
the review agent from
[Everything Claude Code](https://github.com/affaan-m/everything-claude-code)
(affaan-m, MIT), and `writing-in-ste` is ported from
[`danyuchn/asd-ste100-skill`](https://github.com/danyuchn/asd-ste100-skill)
(MIT), and the writing-for-agents reference adapts
[mattpocock/skills](https://github.com/mattpocock/skills) (Matt Pocock,
MIT) — cut down to a bare-minimum workflow set and made mode-aware for
mixed software/ML work. Full provenance: [NOTICE.md](NOTICE.md).

**Posture: strict inside the loop, frictionless outside it.** Chimera never
blocks work done directly on `main` (docs, chores, quick fixes). Discipline
is opt-in by entering the loop — and enforced once inside.

## The model

**Two altitudes:**

- **Genesis** (`/design-project`): brainstorm → data-contact spike
  (corpus profiled before design) → BIND (evidence → commitments) → PRD
  (app-shaped, or ML-shaped via CRISP-DM phases 1-2) → architecture +
  tradeoffs (ADRs) → system design (modules with I/O contracts) →
  roadmap (task backlog).
- **Loop** (`/start-task`): gate → mode → design → plan → execute → verify
  → review → finish. One roadmap row at a time.

The current shape of every flow is the living map at
[docs/process-map.md](docs/process-map.md), updated in the same commit
as any change that alters a flow.

**Two modes**, declared per task ("code we'll keep, or an answer we'll act
on?"):

| Stage | Build mode | Exploration mode |
|---|---|---|
| Design | task spec (module I/O contracts) | research brief (+ "what result changes what decision?") |
| Plan | implementation plan, tests per task | experiment plan + stopping rule |
| Execute | strict TDD | pinned data, seeds, findings log |
| Verify | fresh test run | clean rerun reproduces numbers |
| Review | code review | methodology review (leakage, bias, hygiene) |
| Finish | merge/PR | recorded decision; experiment code archived |

The bridge is the **promotion rule**: a winning experiment becomes a new
build-mode task, written test-first, with the experiment's numbers as
acceptance criteria. Spike code is never merged.

## Contents

- **14 skills** — `using-chimera` (bootstrap, injected each session),
  `designing-tasks`, `writing-plans`, `test-driven-development`,
  `exploring-reproducibly`, `verifying-before-done`,
  `debugging-systematically`, `finishing-a-branch`, `creating-skills`
  (skill authoring with a should-this-exist gate — replaces the external
  skill-creator plugin; its writing-for-agents reference covers every
  file an agent reads), `explaining-clearly` (eight confusion causes
  checked before a person reads a question, spec or PR body),
  `writing-in-ste` (the genesis-document register:
  one meaning per term, active voice, short sentences),
  `writing-comparative-reports` (report contract + profile-to-brief
  recipe for many-instance investigations), `persistent-model-discovery`
  (grain, immutability, corrections, consumers, acceptance locked into a
  TRD before the PRD), `wizard` (a bash script that walks your partner
  through steps only they can do: dashboard clicks, tokens, CI secrets)
- **14 entry points** — user-invoked skills, never auto-loaded:
  `/design-project`, `/start-task`, `/new-project`, `/retrospect` (the
  learning loop: friction events → quality gate → improvement spec),
  `/grilling` (numbered question rounds on any plan, nothing saved),
  `/triage` (sort issues others filed into a row, the Amendment path,
  debugging or wontfix), `/questionnaire` (collect facts a decision
  waits on from the one person who holds them), `/run-feature` (all
  rows of an approved feature spec in parallel worktrees, merged into
  one integration branch, one PR), `/wayfinding` (chart an effort too
  foggy for one sitting as decision tickets, resolved one per session
  into a draft feature spec or the genesis set), `/architecture-survey`
  (score git hot spots or a named area against the coding rules; picked
  refactors become roadmap rows), `/handoff` (a timestamped handoff
  that points to records, for the next session), `/wait-what` (re-pitch
  a reply that did not land: diagnosed, then repaired with context,
  defined words and one example), `/ask-chimera` (where am I in the
  loop and what comes next, answered from the process map and the
  project's state), `/optimize` (edit skill text in a measured loop:
  one edit per trial, kept only when blind-scored scenario walks hold,
  a held-out test set read once).
  Plugin skills are namespaced on Claude Code and VS Code
  (`/chimera:start-task`) and bare on Copilot CLI (`/start-task`)
- **4 agents** — `code-reviewer` (read-only on the working tree;
  confidence-gated; "zero findings is a valid review"; build + exploration
  rubrics; proves new-behavior coverage by an executed mutation),
  `eda-profiler` (mechanical first-pass dataset profiling, drafted in the
  analysis style contract; judgment calls returned as questions), and
  `corpus-profiler` (its non-tabular sibling: heterogeneous corpora,
  report regenerated from a committed script), and `researcher` (one
  question answered from primary sources, a citation per claim, written
  to `project/research/`, run in the background)
- **2 hooks** — SessionStart bootstrap injection (`startup|clear|compact`
  on Claude Code; once per session on Copilot hosts); warn-only branch
  nudge on source edits on main (never blocks; `CHIMERA_SILENCE_NUDGE=1`
  to mute; filters on tool name itself where the host ignores matchers)
- **7 templates** — `CLAUDE.user.md`, `CLAUDE.project.md`, `prd-app.md`,
  `prd-ml.md`, `system-design.md` (a Concepts table of the names the
  design adds, modules and contracts, a Use cases table for application
  and hybrid projects, plus an AI
  properties section — memory, evaluation, cost — for systems with a
  model component), `feature-spec.md` (one capability across several
  roadmap rows: new FRs, seams, decisions, rows), `issue-tracker.md` (how
  this repository's tracker does each operation the skills name; written
  by `/new-project`)
- **3 skeletons** — `skeletons/ml-pipelines/` (config-driven ML
  pipelines), `skeletons/repo-template/` (the folder layout and its
  check) and `skeletons/app-slice/` (one tested application slice: use
  case, port, adapters, composition root); see
  [skeletons/README.md](skeletons/README.md)
- **1 rules pack** — `rules/common/` + `rules/python/`, copied into each
  project by `/new-project` (see [Rules](#rules))

## Rules

`rules/` holds explicit coding rules in ECC's format — short imperative
files that state WHAT to do, where skills state HOW. `common/` is
language-agnostic; `python/` extends it with `paths:` frontmatter.

They travel by copy, not by plugin load, so other harnesses and a plain
`git clone` see the same files. `/new-project` copies them to
`.claude/rules/chimera/` and imports them from the project CLAUDE.md. For
an existing project:

```bash
mkdir -p .claude/rules
cp -r "${CLAUDE_PLUGIN_ROOT}/rules" .claude/rules/chimera
```

Copy whole directories — `common/` and `python/` share filenames, so a
flattened copy loses one.

## Install

Claude Code:

```bash
/plugin marketplace add Leo-QJ-Justin/chimera
/plugin install chimera@chimera
```

GitHub Copilot in VS Code — add the marketplace in `settings.json`, or use
Command Palette → "Chat: Install Plugin From Source" with the repo URL:

```json
"chat.plugins.marketplaces": ["Leo-QJ-Justin/chimera"]
```

GitHub Copilot CLI (VS Code also picks up CLI-installed plugins):

```bash
copilot plugin marketplace add Leo-QJ-Justin/chimera
copilot plugin install chimera@chimera
```

All three read this repository's Claude-format layout unchanged. The
differences that show: the entry points appear as `/chimera:<name>` on
Claude Code and VS Code and as `/<name>` on the CLI; `$ARGUMENTS` is
substituted on Claude Code and appended as trailing prompt text on VS
Code; VS Code fires the branch nudge on every tool call and the script
filters by tool name. The `.claude/rules` copies load on every host; VS
Code also honors their `paths:` scoping.

Copy `templates/CLAUDE.user.md` over `~/.claude/CLAUDE.md` (merge with any
existing preferences). New projects get their CLAUDE.md via `/new-project`.

Updating an installed chimera: see
[docs/update-procedure.md](docs/update-procedure.md).

## Design documents

- [Workflow inventory](docs/specs/2026-07-29-workflow-inventory.md)
  — the bare-minimum workflow set every artifact traces to
- [v1.0 design spec](docs/specs/2026-07-29-chimera-v1-design.md)
  — every artifact defined, with rationale
- [Vocabulary](docs/glossary.md) — one name per concept across skills,
  agents, templates and rules
- [Reference research](docs/research/) — deep-mining reports over
  Superpowers and ECC (consult before re-reading those repos)

## Testing

`bash tests/test-branch-nudge.sh && bash tests/test-session-start.sh` for
the hooks; `python3 tests/check-skill-budgets.py --enforce` for per-file,
per-description and cumulative workflow context budgets (`--report` to
measure without failing); [docs/testing/smoke.md](docs/testing/smoke.md)
for the manual end-to-end matrix;
[docs/testing/pressure-scenarios/](docs/testing/pressure-scenarios/) for
the per-change failure scenarios skill edits are walked against before
landing — or, where a walk has not yet run, carrying an explicit
`PASS (predicted).` verdict that says so;
[docs/testing/genesis-vocabulary/](docs/testing/genesis-vocabulary/) for
the scored test of how `/design-project` settles vocabulary and
boundaries, re-run after any change to genesis or its templates.

What a skill costs to load is a first-class constraint: the ordinary build
path is budgeted as a whole, and heavy references load only when their
trigger fires. Measurements, ceilings and their basis:
[docs/testing/prompt-compression.md](docs/testing/prompt-compression.md).

## Roadmap

Deferred items carry their promotion criterion in the release that deferred
them, so the roadmap is the current CHANGELOG's `Deferred` section rather
than a separate list. As of v1.13.0:

- **A `writing-technical-documentation` skill** — when a second
  documentation task on a materially different toolchain converges on the
  same shape.
- **A prior-art survey phase at genesis** — when two of the next three
  genesis runs produce a commitment, with a cited instance, that the
  brainstorm missed. The survey *guard* already ships.
- **Document status markers** — if improvement D's per-task fold proves
  insufficient over a full project.
- **A RED-gate TDD hook** (PreToolUse block on source edits without an
  observed failing test) — still unbuilt; it would exceed what either
  reference harness enforces.
- **A code-skeleton one-shot test** — Stage 2 of the v1.12 source-project
  test (a generated code skeleton compared with the shipped code) runs when
  a genesis change scores clearly ahead of the current genesis on its
  design stage.
- **An import-boundary contract** for application projects — when review
  finds business logic that imports a framework or driver.
- **Further language rules packs** — `common/` and `python/` ship today;
  more when a project needs one.

## License

MIT. Chimera adapts MIT-licensed material from Superpowers (Jesse Vincent),
Everything Claude Code (affaan-m), and `danyuchn/asd-ste100-skill`
(danyuchn). Per-file provenance and the full attribution: [NOTICE.md](NOTICE.md).
