# Project Skeletons

Ready-to-use project scaffolds.
Design provenance: `docs/specs/2026-07-30-pipeline-skeletons-design.md`
(decisions D1-D13 and revision R1; evidence in
`docs/research/2026-07-30-pipeline-trawl-*`).

## Inventory

| Scaffold | Path | When |
|----------|------|------|
| ML Pipelines | `ml-pipelines/` | Any ML/data project: four config-driven pipelines (data, training, inference, evaluation) with pluggable trainers. Self-contained — ships its own `core/` utils package and tests |
| Repo Template | `repo-template/` | Any project: the folder layout itself. Core folders plus opt-in modules (`agent`, `ml`, `web`, `deploy`, `sphinx`), a layout check that fails on folders outside the layout, and deny rules for a coding agent. Pairs with `ml-pipelines` for ML work. Design: `docs/specs/2026-12-12-repo-template-design.md` |
| App Slice | `app-slice/` | Application and hybrid projects, and repo-template projects that enable the `web` module: one tested vertical slice ("approve a held item") with a pure policy in `core/`, a use case that owns its port, SQLite and FastAPI adapters, and one composition root. Kept apart from `repo-template/` so that pipeline projects receive no application folders. Design: `docs/specs/2026-12-13-process-notebook-and-app-shape.md` |
| Design Walkthrough | `design-walkthrough/` | Any project whose design has several parts, users or changing data: one page with a map, the cases that run through it and tabs that suit the project (a mockup, a table of what each person can do, the data after each step), with a build that checks them against each other. Two examples: a loan desk and a photo pipeline. Copied to `project/walkthroughs/` by `skills/walking-through-designs/`. Design: `docs/specs/2026-12-28-design-walkthroughs.md` |
| AI Application | *(future task)* | Products whose core is a model call (an agent or assistant): prompts, model adapters and evaluation. Application structure comes from `app-slice/` |

## The ML Pipelines scaffold in one paragraph

Four pipelines, each with `classes/` (stateful objects behind an ABC),
`modules/` (stateless functions), its own `configs/` directory, and a
thin `pipeline.py` orchestrator; shared settings live once at
`configs/shared/base.yaml` (reached via Hydra searchpath) with pydantic
validation on top; MLflow tracking on by default (sqlite backend) with a
JSONL metrics sidecar; run artifacts under `outputs/<pipeline>/<timestamp>/`
with latest/best pointers, config snapshots, and recorded split
membership. Model families plug in as **trainers** (`sklearn`,
`lightgbm`, `torch`) behind one `BaseTrainer` contract selected by the
Hydra `trainer` config group — the training pipeline just builds the
configured trainer and fits.

Diagnostic figures ship with it, split by what each one needs: the
training pipeline draws what only the fitted model can show (training
curves from the family's own per-iteration history, feature importances or
coefficients, and config-gated SHAP summaries), and the evaluation
pipeline draws what the predictions table alone supports (confusion
matrix, ROC/PR/calibration where `proba_*` columns exist, residuals for
regression) and links them from `report.md`. Everything lands in
`<run_dir>/plots/`, which means it mirrors to MLflow through the existing
run-directory upload rather than through any new tracking call. Each
figure is individually guarded — one that fails costs a log line, not the
run. `matplotlib` is a core dependency; `shap` is the optional `explain`
extra and skips with one line when absent.

## The contracts every pipeline honours

**Data/training boundary (D5).** The data pipeline runs load → stateless
clean → stateless features and outputs the **full** processed table plus
split-enabling keys. It never splits and never fits: *if it needs
`.fit()`, it is not data-pipeline code.* The training pipeline owns the
split, all fitted preprocessing, and the model. Frozen holdouts are
declared boundaries (dates/ID lists), never physically split data.

**One data path (D4).** Training, evaluation, and serving all consume the
same sample-building path; evaluation consumes the inference pipeline's
predictions. If inference re-implements any preprocessing, that is a bug
by definition.

**Split reproducibility (D8).** Split **membership** is persisted with
stable keys and fingerprints (`core/splits.py`) — seed + protocol is the
generator, the artifact is the record.

## Evaluation protocol decision table (D9, amended by R1.10 and R1.11)

| Data regime | Split | Model comparison | Final fit |
|---|---|---|---|
| i.i.d. tabular, ample data | stratified shuffle + untouched test | per family (see below): CV on train+val for a family that ignores val, the val split for one that early-stops on it — or one procedure-CV yardstick for all of them (`selection.basis: cv`) when families are being ranked against each other | fit on train+val, report test once |
| i.i.d. tabular, small data | stratified shuffle | nested CV (inner tune, outer estimate) | choose per project: refit-on-all vs holdout — record the choice in the decision table |
| Time series | temporal boundary, test touched once | expanding-window walk-forward | fit through the val boundary; never train on test period |
| Grouped/hierarchical (entities repeat) | group-aware split on entity keys | GroupKFold | fit on train groups |

**Per-family protocol (R1.10).** The "model comparison" column is not one
choice per project: it is keyed on whether a family's `train()` consumes
the validation split, declared as `uses_val_in_fit` on each trainer class.
Families that do (`lightgbm`, `xgboost`, `torch` — early stopping needs a
live referee) keep val outside the fit and select on it. Families that do
not (`logreg`, `random_forest`) tune over train+val pooled, fit the final
model on that pool, and select on a k-fold CV estimate of it — recorded as
`cv_<metric>` in `best.json`, with `dev_*`/`test_*` metrics and no `val_*`
row, because a split that is inside the fit cannot be reported as held
out. Test is untouched either way, and split membership is still recorded
for all three splits.

**Comparing families (R1.11).** Those two selection numbers estimate
different things, so `best.json` refuses to rank one against the other.
When the question *is* "which family wins", set `selection.basis: cv` on
every candidate and point them at one `output_dir`: each run's selection
number becomes a k-fold estimate in which every fold runs that family's
entire training procedure (a family that early-stops carves its own
stopping subset out of the fold's training rows — the chronological tail
under temporal mode). Same folds, same measurement, so `best.json` ranks
them and test is still untouched. Costs `trainer.tune.cv` extra fits per
run, and a tuned candidate's estimate is optimistically biased (nested CV
is the unbiased answer — Varma & Simon 2006).

## Scaffolding a project (what /design-project Phase 5 does)

1. Copy `ml-pipelines/` into the new repo root — it is self-contained
   (its `src/PROJECT/core/` utils and tests ship with it).
2. Rename `src/PROJECT/` to `src/<package_name>/`. Relative imports mean
   no code edits are needed; the remaining rename touchpoints are listed
   in the scaffold's README.
3. Set `[project] name` in `pyproject.toml`; `uv sync`.
4. `pre-commit install && pre-commit install --hook-type pre-push`
   (adapt the env prefix in the pre-push hooks).
5. Delete the example/placeholder cleaning steps as real ones land —
   they are marked in the code.

## Conventions carried by the scaffold

- `logger = logging.getLogger(__name__)` per module; logging configured
  once at the entry point; scalars via logger, pre-formatted blocks via
  `print`.
- One seed source (`seed` config key) threaded explicitly; seed persisted
  into run metadata.
- Google-style docstrings; comments state the reason, not the action.
- Generated artifacts (`data/processed/`, `outputs/`, `logs/`,
  `mlflow.db`) are gitignored and disposable.

## The Repo Template in one paragraph

Each file belongs to one folder, chosen by its lifecycle: `project/` holds committed records
(`STATUS.md`, requirements, design, roadmap, `specs/`, `adr/`, `findings/`, `research/`), `src/` and `tests/`
hold the product, `notebooks/` holds notebooks with their outputs kept, and `plans/` and
`outputs/` hold gitignored working state and reproducible output. Modules add folders only when
a project needs them: `context/` and `evals/` for agentic products, `data/` and `evals/` for ML, `frontend/`, `infra/`, and `docs/` for a
published Sphinx site that holds no records. `scripts/check_layout.py` runs at commit and fails
on any folder outside core plus the enabled modules, naming the folder the file most likely
belongs in. `.claude/settings.json` denies `--no-verify`, `git push` and reads of
`evals/heldout/`. To adopt: copy the folder, delete unused modules, set
`[tool.check_layout] modules`, and fill the `{{...}}` placeholders.

