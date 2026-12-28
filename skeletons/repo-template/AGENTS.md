# {{PROJECT_NAME}}

{{One paragraph: what this is, who it serves, and what "done" looks like.}}

## Start here

Before you plan or change anything, read:

1. `project/STATUS.md`: what exists now and how to run it
2. `project/requirements.md`: what is needed
3. `project/design.md`: how it is built

Read `project/roadmap.md`, `project/adr/`, `project/findings/` and `project/research/` when the task touches them.

## Commands

- install: `uv sync`
- commit checks: `uv run pre-commit run --all-files`
- tests: `uv run pytest`
- layout: `uv run python scripts/check_layout.py`
- {{run / build: only commands that work}}

## Where things go

Every file belongs to one folder, chosen by its lifecycle. If nothing fits, ask before you
create a folder: `scripts/check_layout.py` fails on any folder not listed here.

| Folder | Holds | Lifecycle |
|---|---|---|
| `project/` | `STATUS.md`, `requirements.md`, `design.md`, `roadmap.md`; `specs/` (before work), `adr/` (decisions), `findings/` (learned by doing), `research/` (gathered from outside), `walkthroughs/` (the design followed step by step), `issues/` (local tracker), `out-of-scope/` (rejected requests) | Committed records |
| `src/`, `tests/` | Product code and its tests | Committed, tested |
| `scripts/` | Repo tooling | Committed |
| `plans/` | Task plans | Gitignored working state |
| `outputs/<kind>/` | Runs, logs, figures, models | Gitignored, reproducible from code + data |
| `notebooks/` | `NN-topic.ipynb`, outputs kept; conclusions go to `project/findings/` | Committed |
| `context/` | Knowledge the product's agent reads at runtime | Committed, owned by domain experts |
| `evals/` | `dev/` to iterate against; `heldout/` scored at the end only | Committed |
| `data/` | `raw/` as received, never edited; `processed/` derived | Gitignored or DVC |
| `frontend/` | User interface | Committed, tested |
| `infra/` | Deployment and infrastructure as code | Committed |
| `docs/` | Published technical docs (Sphinx) only, never records | Committed |

{{Delete the rows of modules this repo does not use, and match [tool.check_layout] in pyproject.toml.}}

## Rules

- Update `project/STATUS.md` after each change it affects.
- Give every plan phase success criteria you can check yourself: tests, commands and their output.
- Tests use the `stub_model` fixture, never a real model.
- Commit through the hooks. Never use `--no-verify`, lower a threshold, disable a rule or exclude a file to get a green run. If a rule looks wrong, stop and ask.
- Leave `evals/heldout/` unread; it is scored only at the end.
- Knowledge that outlives this repo goes in {{the team's knowledge base, or delete this rule}}, not here.
