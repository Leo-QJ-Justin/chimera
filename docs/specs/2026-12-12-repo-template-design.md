# Repo Template skeleton: design

Date: 2026-12-12 · Status: implemented · Path: `skeletons/repo-template/`

## Problem

Chimera projects drift from the layout over time: new top-level folders such as `reports/`,
`research/`, `journal/`, `eval_output*/` and `logs/` appear, and `docs/` gets overloaded when it
also hosts a Sphinx site. Three causes:

1. The layout has no slot for some artifacts (generated output, eval results), so each session
   invents a name.
2. A stray folder becomes precedent that later sessions copy.
3. The layout lives only in prose, which an agent follows most of the time, not always.

## Decisions

| # | Concept | Decision |
|---|---|---|
| D1 | Place each artifact by lifecycle, not by content type | Closed folder set; "nothing fits → ask" |
| D2 | `docs/` serves one audience | `docs/` is the published Sphinx site only; records move to `project/` |
| D3 | The root instruction file costs context every turn | `AGENTS.md` ≤100 lines: commands, folder table, pointers, hard rules |
| D4 | One brief, read by every coding agent | Content in `AGENTS.md`; `CLAUDE.md` imports it with `@AGENTS.md` and adds Claude-only lines |
| D5 | State must survive sessions and compaction | `project/STATUS.md`, overwritten by the agent |
| D6 | Split the brief by owner and rate of change | `requirements.md` (what, sponsor), `design.md` (how, engineer), `adr/` (why, immutable) |
| D7 | Instruct and enforce | `scripts/check_layout.py` at pre-commit; ruff at commit; pyright and pytest at push |
| D8 | Agents game checks under pressure | Rules against `--no-verify` and lowering thresholds; deny rule on `--no-verify` |
| D9 | Two agents, two contexts | `context/` (agent module) holds the product agent's runtime knowledge, apart from the brief |
| D10 | A held-out set only means something if unseen | `evals/dev/` and `evals/heldout/`; deny rule `Read(/evals/heldout/**)` |
| D11 | Deterministic tests | `stub_model` fixture in `tests/conftest.py` |
| D12 | Small core, opt-in modules | Core: `project/ src/ tests/ scripts/ notebooks/` (+ gitignored `plans/ outputs/`); modules `agent ml web deploy sphinx` extend the allowlist |

## Layout check behaviour

- Lists tracked plus untracked-but-not-ignored files (`git ls-files --cached --others
  --exclude-standard`), so gitignored folders never trip it.
- Skips hidden folders (`.claude/`, `.github/`).
- Fails on: a top-level folder outside core plus enabled modules; a module folder whose module
  is off; a record name (`specs`, `adr`, `findings`, `plans`, `STATUS.md`, `roadmap.md`) inside
  `docs/`; a root `.md` other than `AGENTS.md`, `CLAUDE.md`, `README.md`, `CHANGELOG.md`,
  `CONTRIBUTING.md`.
- Known drift names (`reports`, `journal`, `eval_output`, `logs`, `inputs` …) get the folder they
  belong in; an unknown module name in config raises, listing the valid names.

## Known limits

- Deny rules match command text. `Bash(git commit *--no-verify*)` misses `git commit -n`, and
  `Bash(git push *)` misses `git -C . push`. The git hooks remain the gate; the deny rules close
  the common bypass.
- `Read(/evals/heldout/**)` blocks Claude's file tools and recognised shell reads (`cat`, `head`,
  `sed`), not every command (e.g. `grep -r`, scripts). Claude Code permissions docs, accessed
  2026-12-12.
- Chimera skills still name `docs/specs/`, `docs/findings/` and `docs/adr/`. Until they read a
  declared records root, the template's `CLAUDE.md` maps those paths to `project/`.
  Amended 2026-12-17: skills now name `project/` paths directly and the mapping is gone;
  `using-chimera` keeps `docs/` for projects that already hold their records there. This
  replaces follow-up 1.

## Follow-ups (not in this change)

1. Make the records root a declared setting read by `new-project`, `start-task`,
   `exploring-reproducibly` and `finishing-a-branch`; update `docs/process-map.md` with it.
2. `/new-project` copies this skeleton and removes unselected modules.
3. Decide whether `ml-pipelines` adopts this layout (`project/` records, `outputs/` already
   shared).
