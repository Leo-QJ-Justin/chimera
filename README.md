# Chimera

**An agentic development life cycle (ADLC) framework for Claude Code, GitHub Copilot, Codex and OpenCode.**

Chimera gives an AI coding agent the same process every time: design
the work, plan it, build it test-first, verify it, review it, then
merge. The agent asks you the decisions that matter, and it can't call
work done without evidence. It covers software and ML work, from a
blank repository to a merged pull request.

- **Two altitudes.** `/design-project` turns an idea into requirements,
  a system design and a roadmap. `/start-task` builds the roadmap one
  row at a time.
- **Two modes.** Build mode ships code we'll keep. Exploration mode
  produces an answer we'll act on: pinned data, seeds and a recorded
  decision.
- **Strict inside the loop, frictionless outside it.** Quick fixes on
  `main` are never blocked. Discipline starts when you enter the loop.

```bash
/plugin marketplace add Leo-QJ-Justin/chimera
/plugin install chimera@chimera
/chimera:design-project     # new project
/chimera:start-task         # next row of an existing one
```

Copilot, Codex and OpenCode: see [Install](#install).

## The model

**Two altitudes:**

- **Genesis** (`/design-project`): brainstorm → data-contact spike
  (corpus profiled before design) → BIND (evidence → commitments) → PRD
  (app-shaped, or ML-shaped via CRISP-DM phases 1-2) → architecture +
  tradeoffs (ADRs) → system design (Concepts table, modules with I/O
  contracts, Use cases for applications) → roadmap of vertical rows →
  scaffold (`/new-project`, issue-tracker recipe).
- **Loop** (`/start-task`): gate → mode → design → plan → execute → verify
  → review → finish. One roadmap row at a time; a feature that spans
  several rows gets a feature spec, and `/run-feature` builds its rows
  in parallel worktrees.

The current shape of every flow is the living map at
[docs/process-map.md](docs/process-map.md), updated in the same commit
as any change that alters a flow.

**Two modes**, declared per task ("code we'll keep, or an answer we'll act
on?"):

| Stage | Build mode | Exploration mode |
|---|---|---|
| Design | task spec (value forms, seams, flow sketch) | research brief (+ "what result changes what decision?") |
| Plan | implementation plan, tests per task | experiment plan + stopping rule |
| Execute | strict TDD, inline or by subagents | pinned data, seeds, findings log |
| Verify | fresh test run | clean rerun reproduces numbers |
| Review | code review (spec axis, mutation proof) | methodology review (leakage, bias, hygiene) |
| Finish | merge/PR | recorded decision; experiment code archived |

The bridge is the **promotion rule**: a winning experiment becomes a new
build-mode task, written test-first, with the experiment's numbers as
acceptance criteria. Spike code is never merged.

## Which entry point when

Entry points are user-invoked skills, never auto-loaded. They are
namespaced on Claude Code and VS Code (`/chimera:start-task`), bare on
Copilot CLI (`/start-task`), mentioned on Codex (`$start-task`) and
loaded by name on OpenCode (`@start-task`).

| Situation | Entry point |
|---|---|
| Start a new project: requirements, design, roadmap | `/design-project` |
| Scaffold the repository a design describes | `/new-project` |
| More open decisions than one sitting settles | `/wayfinding` |
| Work the next roadmap row or issue (`/start-task #N`) | `/start-task` |
| Build every row of an approved feature spec | `/run-feature` |
| Pressure-test a plan or idea, nothing saved | `/grilling` |
| A decision waits on facts another person holds | `/questionnaire` |
| Sort an issue someone else filed | `/triage` |
| Find where to refactor | `/architecture-survey` |
| Where am I, and what comes next? | `/ask-chimera` |
| A session ends mid-work | `/handoff` |
| A reply did not land | `/wait-what` |
| Turn field friction into improvements | `/retrospect` |
| Shrink or fix skill text in a measured loop | `/optimize` |

## Contents

- **15 model-invoked skills** — `using-chimera` (bootstrap, injected
  each session, routes to the rest), `designing-tasks`,
  `writing-plans`, `test-driven-development`, `exploring-reproducibly`,
  `verifying-before-done`, `debugging-systematically` (loop first:
  a red command before any theory), `finishing-a-branch`,
  `creating-skills` (skill authoring with a should-this-exist gate; its
  writing-for-agents reference covers every file an agent reads),
  `explaining-clearly` (eight confusion causes checked before a person
  reads a question, spec or PR body), `writing-in-ste` (the
  genesis-document register: one meaning per term, active voice, short
  sentences), `writing-comparative-reports` (report contract +
  profile-to-brief recipe for many-instance investigations),
  `persistent-model-discovery` (grain, immutability, corrections,
  consumers, acceptance locked into a TRD before the PRD),
  `walking-through-designs` (one page of views, such as a system map,
  a mockup or the data after each step, that correct each other until
  none shows anything new), `wizard` (a
  bash script that walks your partner through steps only they can do:
  dashboard clicks, tokens, CI secrets)
- **14 entry points** — see [Which entry point when](#which-entry-point-when)
- **4 agents** — `code-reviewer` (read-only on the working tree;
  confidence-gated; "zero findings is a valid review"; spec axis first;
  build + exploration rubrics; proves new-behavior coverage by an
  executed mutation), `eda-profiler` (mechanical first-pass dataset
  profiling; judgment calls returned as questions), `corpus-profiler`
  (its non-tabular sibling: heterogeneous corpora, report regenerated
  from a committed script), and `researcher` (one question answered
  from primary sources, a citation per claim, written to
  `project/research/`, run in the background)
- **2 hooks** — SessionStart bootstrap injection (`startup|clear|compact`
  on Claude Code and Codex; once per session on Copilot hosts; OpenCode
  loads the bootstrap as an instruction file instead); warn-only branch
  nudge on source edits on main (never blocks; `CHIMERA_SILENCE_NUDGE=1`
  to mute; filters on tool name itself where the host ignores matchers)
- **7 templates** — `CLAUDE.user.md`, `CLAUDE.project.md`, `prd-app.md`,
  `prd-ml.md`, `system-design.md` (a Concepts table of the names the
  design adds, modules and contracts, a Use cases table for application
  and hybrid projects, plus an AI properties section — memory,
  evaluation, cost — for systems with a model component),
  `feature-spec.md` (one capability across several roadmap rows: new
  FRs, seams, decisions, rows), `issue-tracker.md` (how this
  repository's tracker does each operation the skills name; written by
  `/new-project`)
- **4 skeletons** — `skeletons/ml-pipelines/` (config-driven ML
  pipelines), `skeletons/repo-template/` (the folder layout and its
  check), `skeletons/app-slice/` (one tested application slice: use
  case, port, adapters, composition root) and
  `skeletons/design-walkthrough/` (a system map, a mockup and an actor
  table on one page, with a checking build); see
  [skeletons/README.md](skeletons/README.md)
- **1 rules pack** — `rules/common/` + `rules/python/`, copied into each
  project by `/new-project` (see [Rules](#rules))

A project's records live under `project/`: the PRD
(`requirements.md`), system design (`design.md`), TRD, roadmap, specs,
ADRs, findings, research and out-of-scope records. A project that
already keeps them in `docs/` keeps those paths.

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
cp -r <chimera>/rules .claude/rules/chimera   # <chimera>: a clone of this repo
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

Codex reads the Claude-format marketplace and manifest: add the
marketplace, install chimera from `/plugins`, and trust its hooks in
`/hooks`. Codex does not load a plugin's agents, so derive them after
each install or update:

```bash
codex plugin marketplace add Leo-QJ-Justin/chimera
python3 ~/.codex/plugins/cache/chimera/chimera/<version>/scripts/install-agents.py codex
```

OpenCode has no Claude plugin loader and no shell hooks. Clone the
repository, point OpenCode at its skills and bootstrap, and derive the
agents:

```bash
git clone https://github.com/Leo-QJ-Justin/chimera ~/.local/share/chimera
python3 ~/.local/share/chimera/scripts/install-agents.py opencode
```

```jsonc
// ~/.config/opencode/opencode.jsonc
{
  "skills": ["~/.local/share/chimera/skills"],
  "instructions": ["~/.local/share/chimera/skills/using-chimera/SKILL.md"]
}
```

What differs by host:

| | Claude Code | Copilot (VS Code, CLI) | Codex | OpenCode |
|---|---|---|---|---|
| Skills | plugin | plugin | plugin | `skills` path |
| Agents | plugin | plugin | `install-agents.py codex` | `install-agents.py opencode` |
| Bootstrap | SessionStart hook | SessionStart hook, once per session | SessionStart hook | `instructions` entry |
| Branch nudge | hook | hook; script filters on tool name in VS Code | hook, reads `apply_patch` headers | none |
| `$ARGUMENTS` | substituted | appended as prompt text | prompt text | prompt text |
| Project instructions | `CLAUDE.md` | `CLAUDE.md` | `AGENTS.md` pointer | `AGENTS.md` pointer |

Derived agents keep their instructions but not their `tools` line: Codex
sets tool access by sandbox policy and OpenCode by permission rules.
Codex and OpenCode do not expand `@` imports, so a project CLAUDE.md
tells the agent to read the imported rule files instead.

Copy `templates/CLAUDE.user.md` to your host's user instructions and
merge with any existing preferences: `~/.claude/CLAUDE.md` (Claude Code,
and OpenCode without a global AGENTS.md), `~/.codex/AGENTS.md` (Codex).
New projects get their CLAUDE.md and AGENTS.md pointer via
`/new-project`.

Updating an installed chimera: see
[docs/update-procedure.md](docs/update-procedure.md).

## Design documents

- [Process map](docs/process-map.md) — the current shape of every flow
- [Workflow inventory](docs/specs/2026-07-29-workflow-inventory.md)
  — the bare-minimum workflow set every artifact traces to
- [v1.0 design spec](docs/specs/2026-07-29-chimera-v1-design.md)
  — every artifact defined, with rationale; later specs in
  [docs/specs/](docs/specs/)
- [Vocabulary](docs/glossary.md) — one name per concept across skills,
  agents, templates and rules
- [Reference research](docs/research/) — deep-mining reports over
  Superpowers and ECC (consult before re-reading those repos)

## Testing

There is no CI; run these by hand.

```bash
bash tests/test-branch-nudge.sh && bash tests/test-session-start.sh  # hooks
python3 tests/check-skill-budgets.py --enforce   # context budgets (--report to measure only)
python3 tests/test-optimizer.py                  # /optimize scripts
uv run tests/test-design-walkthrough.py          # design walkthrough build and its checks
python3 skills/optimize/scripts/manifest.py check   # scenario set front matter and splits
```

The skeletons carry their own suites: `uv run pytest` in
`skeletons/app-slice/` and `skeletons/repo-template/`, `uv run --extra
dev pytest` in `skeletons/ml-pipelines/`.

- [docs/testing/smoke.md](docs/testing/smoke.md) — the manual
  end-to-end matrix.
- [docs/testing/pressure-scenarios/](docs/testing/pressure-scenarios/)
  — the per-change failure scenarios skill edits are walked against
  before landing, or, where a walk has not yet run, carrying an
  explicit `PASS (predicted).` verdict that says so. The set is also a
  dataset: front matter tags each scenario and fixes its
  train/validation/test split for `/optimize`.
- [docs/testing/optimizer-runs/](docs/testing/optimizer-runs/) — run
  records of `/optimize` and of held-out exams.
- [docs/testing/genesis-vocabulary/](docs/testing/genesis-vocabulary/)
  — the scored test of how `/design-project` settles vocabulary and
  boundaries, re-run after any change to genesis or its templates.

What a skill costs to load is a first-class constraint: the ordinary build
path is budgeted as a whole, and heavy references load only when their
trigger fires. Measurements, ceilings and their basis:
[docs/testing/prompt-compression.md](docs/testing/prompt-compression.md);
the measured compression loop's trials:
[docs/testing/compression-log.md](docs/testing/compression-log.md).

## Roadmap

Deferred items carry their promotion criterion in the release that deferred
them, so the roadmap is the CHANGELOG's `Deferred` sections and the spec
Deferred tables rather than a separate list. Open as of v1.16.0:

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
- **Judgment-only rules loaded for the reviewer only** (RT4) — a context
  saving for implementers, deferred from the `/retrospect` project path.
- **A `triggers` objective for `/optimize`** — when a skill description
  misroutes; it needs a triggering scenario set first.
- **Further language rules packs** — `common/` and `python/` ship today;
  more when a project needs one.

## Acknowledgements

The name comes from the chimera of myth, one creature made of several.
Chimera combines ideas from several open projects and methods into a
single loop of its own design, with its own mode split, gates and rules.

- **Adapted under the MIT license:**
  [Superpowers](https://github.com/obra/superpowers) (Jesse Vincent),
  [Everything Claude Code](https://github.com/affaan-m/everything-claude-code)
  (affaan-m),
  [`danyuchn/asd-ste100-skill`](https://github.com/danyuchn/asd-ste100-skill)
  (danyuchn) and [mattpocock/skills](https://github.com/mattpocock/skills)
  (Matt Pocock). Each adapted file is credited in [NOTICE.md](NOTICE.md).
- **Methods it builds on:** BMAD-METHOD, agile delivery practice,
  CRISP-DM, ADRs, ASD-STE100 and Conventional Commits.

## License

MIT. Per-file provenance and the full attribution: [NOTICE.md](NOTICE.md).
