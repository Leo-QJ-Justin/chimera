# Changelog

All notable changes to chimera are documented here. Format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versioning
follows [SemVer](https://semver.org/).

## [Unreleased]

### Added
- **`walking-through-designs` skill:** draw a design as several views on
  one page (always a system map; a clickable mockup, a table of what each
  person can do at every stage, or a drawing of the data where the design
  needs it) that take turns. What one shows changes the others; the agent
  fixes what agreed requirements settle, asks about the rest, and goes on
  until no view shows anything new. `/design-project` runs it before the
  PRD and again at system design; `designing-tasks` runs it when a task
  adds or reshapes a flow. Walked in `change-72`.
- **`skeletons/design-walkthrough/`:** the page behind it. One YAML map
  feeds every tab, and a project adds tabs of its own in any form. The
  build refuses broken references, dead ends, values used before they are
  set, and a mockup whose buttons differ from the actions the map allows;
  it lists each trial result that is not what a walkthrough expects. Two
  made-up examples: a loan desk people use and a photo pipeline. Checked
  by `tests/test-design-walkthrough.py`.

### Changed
- **Mockups during discovery:** design-aids and `/wayfinding` no longer
  limit mockups to projects with a `frontend/` module.
- **System design template:** a project with a system map links to it
  instead of repeating the parts and the data flow.

### Fixed
- **EDA playbooks:** four statements that were wrong. Unequal variances
  go to Welch's ANOVA and Games-Howell, not Kruskal-Wallis. The largest
  Lyapunov exponent has no universal cutoff and needs 100 x
  embedding-dimension points. A forecast feature must be known at the
  forecast origin, not merely lagged by one step. The reason to prefer
  precision-recall under imbalance is corrected: ROC does not flatter a
  model that never predicts the minority class, accuracy does.

## [1.16.0] - 2026-12-18

The mattpocock/skills integration (v1.14), the measured optimization
loop `/optimize` (v1.15) and host portability (v1.16) in one release:
the process-map labels v1.14 to v1.16 all ship as 1.16.0. Chimera now
installs on Claude Code, GitHub Copilot, Codex and OpenCode.

### Changed
- **Compression by a measured loop** (row 26): the words a build task
  loads (L, weighted by how often each file loads) fell from 10,075 to
  9,700 (3.7%) and the build bundle from 6,487 to 5,962 words, with
  every guarded pass item still holding. Mode- and project-specific
  text moved to Load-when siblings: `designing-tasks/features.md`
  (feature spec, delta design) and `exploration.md` (research brief),
  `writing-plans/exploration.md` (experiment plan),
  `test-driven-development/ml-and-promotion.md` (ML scope, Promotion
  Rule), `finishing-a-branch/exploration.md` (exploration review,
  suite, menu, promotion line). Kept cuts ratcheted their ceilings
  down. Method, baseline, every trial and its verdict:
  `docs/testing/compression-log.md`.
- **`/retrospect` project path** (RT1–RT3): the gate "would this bite
  a different project?" now routes a "no" to suggested project fixes by
  lesson type: a fact or preference to memory or CLAUDE.md; a
  repeatable mechanical mistake to a check plus whatever runs it (an
  unwired existing check is the finding); a missing guardrail; a
  judgment mistake to a `.claude/rules/` rule; tool economy;
  information access. The overlap grep covers both paths, and coverage
  that existed but did not fire is the finding. Picked fixes become an
  Amendment or a `task` issue; they are recorded under `## Project
  fixes`. RT4 (reviewer-only rules) stays deferred. Walked in
  `change-55`.
- **PR shape** (PR1, PR2, PR4, PR5): `finishing-a-branch/pr-body.md`
  gives the PR a Conventional Commits title and five sections: Why,
  Summary (one smallest view), Evidence (real before/after output and
  the rerun command), Decided without you (every ruling and
  Deviation), Review focus (changed tests, CI and config first, then
  the judgment hunks) with a one-way/two-way Risk line. The repo
  template stays the outer frame; an item asking for credentials is
  left out. Before the menu, Step 1 puts size (aim under 200 lines,
  split offered over 400), unrequested changes and weakened checks to
  the partner. A local merge leaves the same record on the issue, or in
  the merge commit body. PR3 needed no change. Walked in `change-52`.
- **code-reviewer spec axis** (CR1, CR3): spec findings come first, in
  their own section, each quoting the spec line as Missing, Extra or
  Wrong; a Missing or Wrong at HIGH blocks, so clean code that builds
  the wrong thing does not merge. The reviewer stops with `Cannot
  review` on a base that does not resolve, an empty diff or a missing
  spec path; Step 0 re-dispatches instead of showing a menu. Deviations
  get an answer section; exploration reviews walk the brief. CR2: the
  Fowler smell list stays out. Walked in `change-51`.
- **`debugging-systematically` rewritten loop-first** (DB1, DB2):
  redact secrets; Phase 1 builds one command that is red on the reported
  symptom, deterministic, fast where tightening allows and
  agent-runnable, before any theory; minimise; 3 to 5 ranked falsifiable
  hypotheses; tagged one-variable probes; the correct output settled
  (a value choice is asked) before the fix; a regression test at a
  correct seam, or the missing seam raised; the three-failed-fixes stop
  kept; the commit names the winning and ruled-out hypotheses; a
  findings entry is offered. Walked in `change-50`.

### Added
- **Codex and OpenCode hosts** (v1.16): Chimera now installs on Codex
  (plugin directory, Claude-format manifest and hooks) and OpenCode
  (`skills` and `instructions` paths in `opencode.jsonc`).
  `scripts/install-agents.py` derives each host's agent files from
  `agents/*.md`, which stays the one source. Each entry point carries
  `agents/openai.yaml`, Codex's form of `disable-model-invocation`. The
  branch nudge reads the file headers of a Codex `apply_patch`.
  `/new-project` writes an `AGENTS.md` pointer to CLAUDE.md, and the
  project template tells a host that does not expand `@` imports to read
  the rule files. `tests/test-host-contracts.py` checks the invocation
  policy, plugin-root placeholders, relative links and derived agents;
  `creating-skills` requires it to pass. README, update procedure and
  smoke matrix cover all four hosts. Live runs on Codex and OpenCode are
  pending (smoke section 7).
- **Held-out test variants** (`change-60` to `change-71`): twelve
  scenarios written blind to the v1.14 compression branch, in new
  domains, `split: test`, one of them a stays-quiet control. First used
  to judge that branch: `docs/testing/optimizer-runs/2026-12-17-pr31-exam.md`.
- **`/optimize`** (v1.15): a measured edit loop for skill text. A run
  file is pre-registered and approved first (objective, weights,
  margin, walks, stop rules, seed). Calibration walks validation 3
  times and train once on the baseline, and records flaky items and
  the guard's simulated false revert and detection rates. Each trial
  makes one edit, screened by 1 walk of the affected train scenarios
  and guarded by 3 blind-scored walks of the affected validation
  scenarios: rule a reverts on a strict or always-held item failing
  2 of 3 walks, rule b on a paired scenario difference whose one-sided
  95% bootstrap lower bound falls below the margin. The test split is
  read once per run. The discipline stack (Iron Laws, rationalization
  tables, red flags lists, quoted sentences) is never cut. Scripts in
  `skills/optimize/scripts/` (manifest, walk, objective, analyze,
  overlap), stdlib only, tested by `tests/test-optimizer.py`. Walked
  in `change-59` (RED 4/7, GREEN 7/7). Spec:
  `docs/specs/2026-12-17-optimize.md`.
- **The scenario set as a dataset**: every pressure scenario carries
  front matter (surface, phase, failure form, mode, polarity,
  provenance, item statuses, split) and numbered pass-condition items;
  `manifest.py check` keeps it valid. Splits: train 13, validation 39,
  test 6 scenarios, seed 20261217; a recorded split never moves.
  Budgets: using-chimera 650, build 6525, tabular-eda 8375.
- **`/ask-chimera` and session boundaries** (A1–A3): `/ask-chimera`
  reads the branch, plan, `git log`, ledger, handoffs and the claimed
  issue, places them on the process map with evidence, and names the
  next command; a question is answered from the map and the routing
  table, or "the map has no step for this". `/start-task` gains a
  Session boundaries table (continue, `/clear`, `/handoff`, subagent,
  `/compact` with an instruction, per boundary). The using-chimera
  routing table now has rows for every v1.14 entry point, the
  researcher agent, the wizard and the feature-spec Scope Check.
  Walked in `change-58`.
- **`wizard`** (WZ1, WZ2): a model-invoked skill for steps only the
  partner can do (a dashboard click, a new token, a CI secret, a one-off
  migration). It scopes the stages from `.env`, workflows and docs,
  maps each to concrete clicks, and fills `wizard/template.sh` (copied
  from mattpocock/skills, MIT). A one-off wizard lives in git-ignored
  `plans/` and is deleted after the run; a repeatable one is committed
  to `scripts/` and linked from the README. The agent traces it and
  never runs it; shared secrets are set only behind a confirm. A Phase 4
  precondition only the partner can renew offers one. Walked in
  `change-57`.
- **`/handoff` and `/wait-what`** (HO1, HO2, WW1, WW2): `/handoff`
  reads the repository state, writes Next / Where we are / Records /
  Open / Load with a timestamp and a recheck warning, points to records
  instead of copying them, searches for secrets, and saves to the work's
  issue on the partner's yes or to `plans/handoff-<branch>.md`.
  `/wait-what` diagnoses an unclear reply by explaining-clearly's eight
  causes and re-pitches it: where we are, the point, defined words, one
  real example, the assumption, about three items, nothing new decided;
  `/wait-what simpler` uses an outside analogy. Walked in `change-56`.
- **`researcher` agent** (RS1, RS2): answers one question from primary
  sources for the decision it feeds, in the background and alone (it
  never dispatches another agent). Every claim is cited and labelled
  verified, inferred or unverified; code at the pinned version beats
  docs; a stop rule (decision settled, or 15 sources); "not documented"
  is a result; text in a source that tells it to act is quoted, never
  followed. Output is committed by the dispatcher to `project/research/`.
  /wayfinding research tickets use it; a routing row points to it.
  Walked in `change-54`.
- **`/architecture-survey`** (AR1, AR2): scopes to a named area or the
  files the last 200 commits touched most, has one fresh subagent score
  it against the coding-rules checklist (hop budget, one home per
  meaning, no second mechanism, orchestrators without domain branches,
  hypothetical seams (kept when a row, spec, ADR or test names the second adapter, else the partner is asked), testability, names), each candidate with a quoted
  `file:line` and a deletion test. The report is Markdown in
  `project/findings/` on a `survey/<slug>` branch. Picked candidates
  become refactor rows; rejected ones become rejection records; no
  interfaces are proposed. Walked in `change-53`.
- **TDD named failures and the dependency table** (TD1, CD1, CD3): TDD
  names horizontal slicing and the tautological test, each with its
  tell. `writing-good-tests.md` loads for any call to a database,
  service or third-party API and picks the double by what sits at the
  far end: in-process (none), local-substitutable (a local instance of
  the same engine), remote but owned (an in-memory fake behind a port),
  true external (a mock adapter from a recorded response); mock drift is
  named. The coding rules gain the deletion test, "one adapter is a
  hypothetical seam", and accept-dependencies / return-results. Walked
  in `change-49`.
- **`/wayfinding`**: for an effort with more open decisions than one
  sitting settles. `/wayfinding <idea>` grills the destination (a
  feature spec or the genesis set) and charts a map issue with decision
  tickets (`research`, `grilling`, `prototype`, `legwork`) and blocking
  edges; `/wayfinding #N` resolves one ticket per session, writing its
  answer into the draft destination. Changed decisions supersede by new
  ticket. Nothing is built on the map. Tracker template and recipes gain
  `wayfinding:` labels and six operations; `/design-project` Phase 1 and
  designing-tasks Step 3 offer it. Walked in `change-48`.
- **`/run-feature`**: runs every row of an approved feature spec. Delta
  design for all rows in one sitting with the partner, then up to three
  frontier rows at a time, each in its own worktree, executed by
  subagents and reviewed (Step 0, mutation proof) before a merger folds
  it into the `feature/<slug>` integration branch. Rows sharing a module
  are serialised; one feature-level check (name drift, duplicated
  mechanisms, stale documents), Step 0b once, and one PR to main that
  the partner merges. Walked in `change-47`.
- **Subagent execution** (`start-task/subagent-execution.md`): an
  option in `/start-task` Phase 4, offered for a long plan, an absent
  partner or a `ready-for-agent` issue. One implementer per task from a
  brief file, a report with RED/GREEN evidence, a task review with spec
  and quality verdicts, three fix rounds then a ruling, a ledger in
  `plans/`. Ordinary ambiguities are ruled and logged; must-ask items
  pause their task. Walked in `change-46`.
- **`/questionnaire`**: when a decision waits on facts another person
  holds, grill your partner about the send (who receives it, what must
  come back), then write one-question-per-item, most-important-first.
  Sent as an assigned tracker issue on the partner's yes, or drafted in
  `plans/`; the answered copy is committed to `project/research/`.
  `/design-project` Phase 1b routes waiting commitments to it. Walked in
  `change-45`.
- **`/triage`**: sorts issues other people filed. It reads, searches the
  code by concept and `project/out-of-scope/`, verifies (reproduces a
  bug), then routes on the partner's choice: new row, Amendment path,
  bug, needs info, or wontfix. Briefs, triage notes and rejection records
  in `triage/triage-records.md`; every comment carries an AI disclaimer
  and is posted on the partner's yes. Tracker template and recipes gain
  `needs-triage`, `needs-info`, `wontfix` and three operations. Walked
  in `change-44`.
- **`/start-task #N`:** with a tracker recipe, the input may be an issue;
  a blank input lists ready work. The issue is claimed (assigned,
  `in-progress`) before design and closed after integration.
- **Delta design:** a row under an approved feature spec gets a row note
  with only the decisions the feature spec left open, not a full task
  spec.
- **Test cadence:** the type checker and touched test files during a
  task; the full suite before each plan-task commit when it takes under
  a minute, else once, at verify. TDD's Verify GREEN now says the
  same. Walked in `change-43`.
- **Breaking down work** (`designing-tasks/breaking-down.md`): one home
  for splitting a feature spec or a roadmap into vertical rows,
  expand-contract ordering for a shared-interface change, one grilling
  round on row size and edges, and publishing the accepted rows to the
  tracker: blockers first, mode and state labels, phase milestones, FR
  links instead of copied text, feature rows as sub-issues, issue
  numbers written back to the roadmap. Walked in `change-42`.
- **Issue tracker recipe:** `/new-project` Phase 4b picks the tracker
  from the git remote (GitHub, GitLab, a described tool such as Jira, or
  local markdown in `project/issues/`) and writes
  `project/issue-tracker.md` from the new template: labels (`task`,
  `spike`, `bug`, `gate`, `ready`, `in-progress`, `blocked`), the
  mapping (phase → milestone, feature → parent issue, gate → blocking
  issue), and one recipe per operation. Remote labels are created only
  on the partner's yes. Walked in `change-41`.
- **Design aids** (`designing-tasks/design-aids.md`, loaded on demand):
  design it twice for a public, hard-to-change interface; a logic demo
  (pure module plus a double-click HTML page) for a rule the partner
  must try; variants or a mockup for a UI where `frontend/` exists. All
  live on a never-merged `prototype/<name>` branch with the verdict in
  Decisions. Walked in `change-40`.
- **Vertical rows:** `/design-project` Phase 4 makes row 1 a walking
  skeleton through every module (ML: the whole pipeline on a small sample,
  with a baseline); each later row adds one behavior. Replaces "rows from
  system-design modules in dependency order". Walked in `change-39`.
- **Plan task size:** a thin vertical increment that ends green and
  committed, so each commit is a resume checkpoint; not session length.
- **Feature specs** (`templates/feature-spec.md`): when a task spans
  several PRs, `designing-tasks` writes one feature spec (problem,
  solution, new FRs, seams, decisions, rows). On approval its FRs go to
  the PRD and its rows to the roadmap; each row gets a task spec that
  inherits the feature's seams. Walked in `change-38`.
- **Seams in the task spec:** the module interfaces tests observe or
  swap, confirmed with the human partner before approval.
- **Levels of work** in the glossary: feature, feature spec, row, task
  spec, plan task.
- **Grilling rounds** replace one-question-per-message in
  `designing-tasks` Step 3 and `/design-project`: each round asks every
  question whose prerequisites are settled, numbered, with a
  recommendation "yes" accepts. Facts are looked up, not asked; a word
  that conflicts with Terms or Concepts is challenged next round;
  decisions are written to the spec as they land. Walked in `change-37`.
- **`/grilling`**: the same rounds on any plan or idea outside the loop;
  nothing is saved.
- **ADR promotion at Step 0b:** a decision that is hard to reverse,
  surprising without its context and a real trade-off also gets an ADR.
- **`explaining-clearly`** (model-invoked): before a person reads a
  question, decision request, spec, PR body or report, the agent checks
  it against eight confusion causes and applies one fix per cause. It is
  the content layer; `writing-in-ste` stays the style layer. Walked
  RED/GREEN in `change-35`.
- **`creating-skills/writing-for-agents.md`**: pointers, the two loads,
  disclosure by case, completion criteria, leading words, positive
  targets and pruning, adapted from mattpocock/skills. Loaded before
  drafting or judging any agent-read wording.

### Changed
- **"Subagents must not commit" becomes "nothing reaches main without
  review"** in `templates/CLAUDE.user.md` and `writing-plans`: a subagent
  may commit on its task branch; only a reviewed branch merges.
- **Iron Laws are stated as positive targets** in sentence case, with
  the prohibition kept as the paired guardrail: "Every production line
  starts as a failing test." The rationalization tables and red flags
  are unchanged. Pressure-walked in `change-36`.
- **TDD's Final Rule is narrowed:** a partner may exempt only throwaway
  prototypes, generated code or configuration; production code has no
  exception. Both pressure walkers had read the old "no exceptions
  without your partner's permission" as allowing test-after production
  code.
- **`creating-skills` covers every agent-read file**: agents,
  `CLAUDE.md`, `AGENTS.md` and rules-pack files, not only skills. The
  description rule is now one trigger per distinct case, leading word
  first; synonyms of one case are one trigger.
- **`/retrospect`** writes its spec to the consuming project's
  `project/findings/` (row 1 missed this path) and judges steering text
  against the writing-for-agents reference.
- Budget ceilings: build 5700, tabular-eda 7700, creating-skills 900,
  on the owner's ruling that the compression pass comes last.
- **Vocabulary.** "Depth budget" is now **hop budget**; the task spec's
  Interfaces element is now **Value forms**; bare "boundary" is replaced
  by module interface, seam, edge, scope, transaction scope, limit values
  or decision limits, keeping only "deterministic boundary". The
  system-design module table's `Boundary` column is now `Determinism`,
  and the profilers' "The Boundary" section is "Decision limits". The
  coding rules define **seam**. PRD Terms and system-design Concepts
  tables gain an `Avoid` column for ruled-out synonyms. New
  `docs/glossary.md` lists the names.
- **Project records live in `project/`.** Skills, templates and the
  process map write the PRD to `project/requirements.md`, the system
  design to `project/design.md`, the TRD to
  `project/technical-requirements.md`, and the roadmap, specs, ADRs and
  findings under `project/`, matching the Repo Template. `/new-project`
  creates `project/specs`, `project/findings` and `project/adr`.
  A project that already keeps its records in `docs/` keeps those paths
  (`using-chimera`, Precedence). The Repo Template's `CLAUDE.md` path
  mapping is removed.
- **Repo Template knows three more record folders:** `research/`
  (knowledge gathered from outside), `issues/` (local tracker) and
  `out-of-scope/` (rejected requests). The layout check refuses them
  inside `docs/`, and sends a stray `research/` or `knowledge/` folder to
  `project/research/` instead of `project/findings/`.

### Fixed
- **Host-only assumptions in skill text**: skills reach plugin files by
  relative links instead of `${CLAUDE_PLUGIN_ROOT}`, which only Claude
  Code expands in skill text (`/ask-chimera`'s process map,
  `/design-project` templates and skeletons, `/new-project` templates and
  the rules copy). `/run-feature` no longer assumes background dispatch;
  `/architecture-survey` names no Claude-only agent type; session
  boundaries name `/new` for OpenCode and steer `/compact` only where the
  host takes an instruction.

## [1.13.0] - 2026-12-13

Process notebooks and application shape. A build task that depends on an
unobserved external system, or adds or reshapes a staged process, first
runs that process once against the real systems in a notebook. The spec
then carries what the notebook observed, and production reproduces its
stage outputs. Application and hybrid projects get a Use cases section
in the system design and a tested vertical slice to start from. Spec:
`docs/specs/2026-12-13-process-notebook-and-app-shape.md`.

No new skill, no new command. Step 1b is conditional and loads its
procedure on demand.

### Added
- **Process notebook before the spec** (v1.13 R). A build task runs a
  process notebook at `designing-tasks` step 1b when it depends on an
  unobserved external system, or adds or reshapes a staged process.
  - The brief is approved first.
  - Then one self-contained notebook runs against the real systems, with
    the same engine, identity type and network route as production. It
    keeps its outputs and saves each stage output as a fixture.
  - The spec gains an Evidence section with a live checks table. Each
    open live check becomes a plan Precondition.
  - Production reproduces the stage outputs: equality, a replayed
    recorded response, or an evaluation metric at least the notebook's.
  - The procedure loads on demand from
    `designing-tasks/process-notebook.md`.

  Walked as `change-33`.
- **Repo template skeleton.** `skeletons/repo-template/` is the folder
  layout itself:
  - core folders (`project/`, `src/`, `tests/`, `scripts/`, `notebooks/`,
    and gitignored `plans/` and `outputs/`);
  - opt-in modules (`agent`, `ml`, `web`, `deploy`, `sphinx`);
  - `scripts/check_layout.py`, which fails on a folder outside core plus
    the enabled modules and names the folder the file belongs in;
  - deny rules for `--no-verify`, `git push` and reads of
    `evals/heldout/`.

  `notebooks/` is core so that any project can hold a process notebook.
- **App slice skeleton** (v1.13 S). `skeletons/app-slice/` is one tested
  vertical slice, "approve a held item":
  - a pure policy in `core/`;
  - a use case that owns its `ItemStore` port;
  - SQLite (`sqlite3`) and FastAPI adapters;
  - one composition root.

  The contract tests run one case set against the fake and the SQLite
  store. The production adapter carries only the port's methods; the
  tests seed and read through fixtures.

### Changed
- **System design: Use cases section** (v1.13 S). Application and hybrid
  projects fill an actor / action / use case / ports / adapters /
  delivery edge table; ML/data projects delete it. A port is added only
  for a second implementation, a useful fake, or an important test
  boundary. Walked as `change-34`.
- **Data-contact spike trigger** (v1.13 R). `/design-project` Phase 1a
  also fires for a system the project runs against: identity, network
  path, target engine.
- **Budgets:** build 5600 → 5650 and tabular-eda 7600 → 7650 words, for
  the step 1b pointer and the Promotion Rule sentence. This follows an
  owner ruling on 2026-12-13: the outcome lands first, and a compression
  pass follows.
- **`/new-project`** adds `notebooks/` to any project that needs one,
  not only ML and hybrid projects.

### Fixed
- **One severity scale from the reviewer to the review gate.** The
  `code-reviewer` exploration rubric labelled three findings IMPORTANT,
  a severity its summary table and verdict rules did not have; they are
  now HIGH. `finishing-a-branch` Step 0 acted on Critical / Important /
  Minor, names the reviewer never emits, and had no rule for MEDIUM; it
  now acts on the reviewer's own names in both modes: CRITICAL fix now,
  HIGH fix before the menu, MEDIUM and LOW fix or list each unfixed one
  above the menu (human ruling 2026-12-01). Walked as `change-32`.

### Deferred
- **Compression pass** on the build and tabular-eda bundles, back under
  their v1.12 ceilings: the next release.
- **`/design-project` Phase 5 names `skeletons/app-slice/`** for
  application and hybrid projects: with the compression pass, which
  frees the words (the entry point is at 2,499/2,500).
- **A second Phase 1a walk** on a project with no API input (only a
  network path and a target engine): when a genesis run is seen skipping
  the spike for system premises.
- **A repeat ML/data walk of the Use cases section**: when a genesis run
  is seen deleting AI properties for a non-language model.
- The spec's seven deferred candidates (import-boundary contract and
  others), each with its trigger in the spec's Deferred table.

## [1.12.0] - 2026-10-31

Code-generation guidance: generated code expresses its real workflow,
uses one coherent vocabulary, and carries only mechanisms its current
requirements justify. From refactoring rounds on one field project run
under chimera; spec: `docs/specs/2026-10-30-code-generation-guidance.md`.
Four principles: readability is the places a reader visits; one concept,
one name, one home; start from the simplest model and let a safeguard
earn its place; documents outside the code are made current once, at
the finish.

No new skill, no new command, no new mandatory phase. Two conditional
references carry the procedure.

### Changed
- **Coding rules** (J): lifecycle owners keep setup, loop and completion
  visible; one rent rule per layer; *One home per meaning* (one
  authoritative representation, store once, derive the rest); *Name by
  meaning and grain* (identifier grain, separate statuses, one meaning
  per root word, public renames are compatibility decisions); safeguards
  enter only for an observed failure or a silent or irreversible one the
  deployment allows.
- **Documentation rules** (K, P): stage headings for multi-stage
  workflows; documents use the code's names and state what one row
  means; diagrams show repetition scope, containment and sequential or
  parallel work; documents outside the code are updated once, at Step
  0b.
- **designing-tasks** (L): reads the existing vocabulary first; the flow
  sketch answers grain, lifecycle owner, commit scope and failure policy
  before helpers; adding a mechanism beyond the simplest model is the
  human's call, and a declined proposal is listed visibly. Procedure in
  the new conditional `shaping-workflows.md`.
- **writing-plans** (M): a `## Contract Changes` slot maps every surface
  a rename or representation change reaches, with a compatibility
  decision per public surface. Procedure in the new conditional
  `contract-changes.md`.
- **verifying-before-done, writing-good-tests** (N): evidence rows for a
  renamed contract, a backend query, a rendered diagram and a
  readability claim; reports name what they did not exercise; placement
  tests only for a written architecture rule.
- **code-reviewer** (O, P): a structure-and-vocabulary rubric whose
  failure mode is the reader's path; stale documents listed for Step 0b,
  not reported as findings.
- **finishing-a-branch** (P): Step 0b walks the diff for stale documents
  before the Decisions walk.
- **Genesis** (Q): the system design owns the solution vocabulary in a
  new Concepts table (identifiers with grain, separate statuses, shapes
  and tables with one owner, no shared root word in two senses); PRD
  Terms hold domain terms only; edge modules; the data flow shows
  per-item scope, commits and safeguards, and lists added mechanisms for
  the owner.
- Budgets: build bundle 5,300 to 5,600, tabular-eda 7,500 to 7,600,
  verifying-before-done 700 to 750, finishing-a-branch 1,150 to 1,200;
  reason recorded in `tests/check-skill-budgets.py` and
  `docs/testing/prompt-compression.md`.

### Added
- Pressure scenarios `change-24` to `change-31`, each walked on the old
  and the new text and graded blind.
- `docs/testing/genesis-vocabulary/`: a scored harness for how genesis
  settles vocabulary and boundaries.

### Deferred
- A code-skeleton one-shot test (stage 2 of the source-project test),
  until a genesis change scores clearly ahead on its design stage.
- `check-skill-budgets.py --enforce` does not fail on a skill file
  missing from its registry (review-gate finding; predates v1.12):
  when a registered reference is next added or moved.

## [1.11.0] - 2026-09-19

Chimera loads in GitHub Copilot (VS Code Copilot Chat and Copilot CLI)
from the same repository and layout. Study:
`docs/research/2026-09-19-copilot-compatibility.md`; spec:
`docs/specs/2026-09-19-copilot-compatibility.md`.

### Changed
- The four commands are now entry-point skills
  (`skills/{start-task,design-project,new-project,retrospect}/SKILL.md`)
  with `disable-model-invocation: true` and their argument hints; the
  `commands/` directory is gone. Copilot hosts surface skills, not
  markdown commands, and Claude Code documents commands as the older
  format. Each is registered in `tests/check-skill-budgets.py` as a
  conditional load.
- `hooks/branch-nudge.py` reads camelCase and array path keys, filters on
  `tool_name` where the host ignores matchers (VS Code), and returns a
  `systemMessage` beside the stderr line.
- `hooks/session-start` emits the flat `additionalContext` key beside the
  envelope (Copilot CLI reads the flat key) and no longer names the
  Skill tool.
- `hooks/hooks.json` carries `"version": 1` and the PreToolUse matcher
  includes `MultiEdit`.
- Agents declare `include-custom-instructions: true` so Copilot CLI
  subagents see the project CLAUDE.md and rules.
- `creating-skills` format rules admit the two entry-point frontmatter
  fields and name the three registries a new skill joins.
- README, update procedure and smoke matrix cover the two Copilot hosts;
  the smoke matrix gains a `/retrospect` section.

### Deferred
- Copilot CLI live verification (argument substitution, agent tool-name
  spelling, hook loading) — when the CLI is installed.

## [1.10.1] - 2026-09-19

Alignments from the v1.10.0 release smoke run (`docs/testing/smoke.md`).
No new behavior; the matrix now states what the commands and skills do,
and one skill sentence closes a gap the run exposed.

### Changed
- `docs/testing/smoke.md` — the manual sections must run interactively
  (in print mode the model rationalized past two approval gates and the
  reviewer dispatch); Section 5 accepts a committed analysis script in
  place of a notebook; Section 6 expects Phase 5 to scaffold and commit
  without a further gate, and the `Boundary` column only when a module
  is marked probabilistic, matching `/design-project` and the
  system-design template.
- `skills/finishing-a-branch` Step 0b — a decision whose home needs the
  human partner's answer is asked for before the menu, not beside it.

## [1.10.0] - 2026-09-12

Nine improvements from the 2026-09-09/10/11 field retrospectives. The
source proposed fourteen changes; four were one principle instrumented at
four lifecycle points and three were a second principle, so they
consolidate to nine. Spec:
`docs/specs/2026-09-12-v1.10-improvements.md`. Two organizing principles:
**prose is not reviewable, cases are** — a rule, a form or a shape is
approved against concrete instances; and **a claim in a spec names what
makes it true** — an instance citation, or a named validator.

No new skill, no new command, no new mandatory phase, no new artifact a
project must produce. Every improvement edits a file that already runs.

### Added
- `skills/finishing-a-branch/post-loop-paths.md` — the exception paths
  (Amendment, **Split**, discard confirmation, **Step 0b dispositions**,
  the option table), split out of the ordinary integration path for
  conditional loading.
- `skills/finishing-a-branch` **Step 0b**, between the review gate and
  the suite run: every Decisions entry is marked task-local or rewritten
  in place into the living document that governs it; a decision changing
  an established convention gives every artifact encoding the old answer
  a disposition — moves now, or gets a roadmap row. The menu comes after.
- `skills/writing-plans` **`## Preconditions`** in the plan header, and
  `/start-task` Phase 4 runs them before Task 1. A failed precondition
  stops the phase so the plan is reordered while that is free.
- `skills/persistent-model-discovery` **question 7, Acceptance**: what an
  absence does, to which unit (the smallest the consumer joins on), and
  whether the source can supply the value at all.
- `agents/code-reviewer` **mutation check** (conditional experiment,
  revisit after ten build reviews): coverage of new behavior is proven by
  reducing it to identity on a scratch copy and reporting the tests that
  turn red, with an inconclusive guard for editable installs.
- `docs/testing/pressure-scenarios/README.md` — index and walk
  instructions; `change-14` to `change-22` are the nine new scenarios, and
  `change-23` covers the bootstrap routing surface.
- `tests/check-skill-budgets.py` — per-file, per-description and cumulative
  workflow-bundle context budgets, wired into `smoke.md` section 0.
  `--enforce` fails; `--report` measures without failing.
- `docs/testing/prompt-compression.md` — the measurements, the two bases
  the ceilings are set on, the preservation evidence and its stated gap.
- `NOTICE.md` — one home for upstream attribution. The compression pass
  stripped the per-skill `> Adapted from …` blockquotes from eight skills;
  they cost context on every session load for information the running agent
  never uses, so they are consolidated here rather than restored. Names all
  three MIT upstreams including `danyuchn/asd-ste100-skill`, which the
  README had never named, plus per-file provenance. Linked from the README
  header and its License section.

### Changed
- `designing-tasks`: new section **Approve Against Cases, Not Prose** — a
  rule is shown as 3+ traced inputs, a bulk artifact is produced one unit
  first and ruled on; an accepted correctness-path heuristic names a
  concrete input it gets wrong. Self-review gains the **instance check**
  and the **enforcement check**. The Interfaces bullet is corrected —
  **a type is not a form**. Behavior and Method bullets require every
  aggregate to ship the failing instances behind it, under a stated cap.
  Decisions entries gain a fourth field, *supersedes*.
- `writing-plans`: forms in the per-task Interfaces block; bulk artifacts
  split at one unit in Task Right-Sizing; form words added to No
  Placeholders.
- `verifying-before-done`: an aggregate whose instances cannot be listed
  is not verified.
- `/design-project` + `/start-task`: a roadmap row names its outcome, not
  its method — sharpening the existing "queue, not a plan" rule, which a
  named comparator passed. The PRD self-check and both PRD templates
  define "required"/"essential"/"mandatory" as exactly the values whose
  absence stops acceptance.
- `writing-comparative-reports`: Part 2 admits surveys of outside
  solutions, which have no profile to be fed from; a survey adopts a
  mechanism only through a cited instance from this project's own
  evidence, and carries a required ruled-out section.
- `finishing-a-branch` Amendment path widens from "every document" to
  "every artifact that encodes the amended behavior" — fixtures,
  labelled data, tests, prompts, generated configuration.
- `docs/testing/smoke.md`: section 0 validates `marketplace.json`, checks
  that the two version files agree, and enforces skill, description,
  reference, and cumulative workflow context budgets; the user-agnostic
  grep now scans `docs/testing` and `docs/specs`, where project detail
  actually leaks in.
- Skill prompt compression removes repeated summaries and examples while
  preserving the pressure-tested rules. The ordinary build path falls from
  7,940 to 5,235 words (34 percent); tabular EDA falls from 8,964 to 7,238.
  Most of that is reallocation rather than deletion: detailed test guidance
  and statistical-test guidance now load only when their observable
  triggers fire. Measurements, ceilings and preservation evidence live in
  `docs/testing/prompt-compression.md`.
- `using-chimera` is **not** compressed. A pass reduced it to 136 words to
  meet the 150-word always-loaded rule; that was reverted and the ceiling
  raised to 500 instead. Its routing triggers are the keyword-matching
  surface, and the compressed form replaced them with bare labels. Restoring
  it costs 322 words and the build bundle still fits. Scenario `change-23`
  now pressure-tests the routing surface; the session-start test asserts a
  floor and no ceiling, so restoring a trigger keyword is not a failure.
- Evidence vocabulary: a pressure-scenario verdict now says how it was
  reached. `PASS.` means a walk ran; `PASS (predicted).` plus an
  `**Evidence status:**` line means the verdict is reasoned against the
  edited text. All ten scenarios added in this release are predicted, and
  `prompt-compression.md`, the scenarios README and the main README were
  swept to stop asserting walks that did not happen.
- `.claude-plugin/marketplace.json` version corrected from `1.8.1` — it
  had drifted a release behind `plugin.json`, which nothing checked.

### Deferred
- A `writing-technical-documentation` skill → **a second documentation
  task on a materially different toolchain.** Its three general moves are
  absorbed into improvements A, B and D; the remainder names one
  toolchain and one page shape.
- A prior-art survey phase at genesis → **two of the next three genesis
  runs producing a commitment, with a cited instance, that the brainstorm
  missed.** The method already exists and is already routed; only the
  guard shipped.
- Document status markers → **improvement D's fold proving insufficient
  after one full project.**

All skill, description, reference, and ordinary workflow context budgets
pass `tests/check-skill-budgets.py`. Two ceilings are deliberate
exceptions with their reasons recorded beside them: `using-chimera` at 500
words (a 13-route table cannot fit 150), and the conditional references,
whose ceilings are round numbers with headroom rather than current size
plus a margin.

## [1.9.0] - 2026-09-01

Thirteen changes from the first full-project retrospective (a pipeline
project run entirely under chimera), plus the three adoptions the parent
repos (Superpowers, BMAD, ECC) still owed. Spec:
`docs/specs/2026-09-01-v2-improvements.md`. The organizing principle: an
evidence phase closes with binding constraints — evidence → constraint →
implications — never with findings or verdicts alone.

### Added
- `skills/writing-comparative-reports` — the report contract and the
  profile-to-brief recipe for any many-instance investigation (corpus
  profiling, tool comparison, log analysis); routed from using-chimera.
- `agents/corpus-profiler.md` — mechanical corpus profiling per that
  contract, the non-tabular sibling of `eda-profiler` (which gains only
  a dispatch note).
- `skills/persistent-model-discovery` — six questions locking grain,
  immutability, corrections, and consumers into an approved
  `docs/technical-requirements.md` when its trigger fires; one PRD line
  and no file otherwise.
- `commands/retrospect.md` — the learning loop formalized: friction
  events → quality gate (observed, reusable, overlap grep, form check)
  → verdicts → improvement spec in the consuming project. Invoked,
  never hooked.
- `docs/process-map.md` — the living process map, auto-loaded via
  CLAUDE.md and updated in the same commit as any flow change.
- `docs/testing/pressure-scenarios/` — one scenario per change, derived
  from its observed failure: setup, failure to reproduce, pass
  condition, two stacked pressures, failure-form mapping. Every skill
  edit walks its scenarios before landing.

### Changed
- `/design-project`: Phase 1 splits into DISCOVER → 1a DATA-CONTACT
  SPIKE (PRD gated on profiling when a real corpus exists) → 1b BIND
  (evidence converted into approved commitments) → 1c PRD; Phase 2
  records the Tier-1 ADR pointing at the TRD; reference-integrity lines
  added to the 1b/1c/2/3 self-checks.
- `designing-tasks`: build-mode specs carry a Decisions section and a
  flow sketch checked against the depth budget (two files per traced
  call when the project defines none); FR contents are re-presented for
  item-level re-confirmation; correctness-path heuristics and scope
  renegotiations are asked as explicit questions, never only recorded.
- `writing-plans` + `finishing-a-branch`: plans carry a `## Deviations`
  section appended at the moment a departure is made; the list is
  briefed to the code-reviewer as questions to judge.
- `finishing-a-branch`: Amendment path for post-merge scope corrections
  (tests and every doc stating the amended behavior move in the same
  commit), routed from using-chimera.
- `exploring-reproducibly` + `code-reviewer`: every adopt decision
  closes with `Constraint:` and `Implications:` lines, or an explicit
  "no design consequence".
- `writing-in-ste`: notation gets a plain-word reading at first use
  (rule row + process step).
- Templates: both PRDs gain a required "Commitments realized" section;
  system design gains the TRD preamble line.
- `docs/research/2026-08-03-prd-trawl-bmad.md` §7: the
  "length scales with stakes" rejection qualified — the TRD trigger
  scales scope (whether an artifact applies), never rigor.

## [1.8.1] - 2026-08-10

Corrects the partitioning shipped hours earlier in 1.8.0. No capability
is added or removed; the same material now lives in one artifact instead
of two. Reasoning:
`docs/research/2026-08-10-ai-architecture-trawl.md` §5.

### Changed
- `templates/architecture-ai.md` is **removed**. Its content folds into
  `templates/system-design.md`, which gains a `Boundary` column on the
  module table (deterministic or probabilistic, with the output contract
  named for anything probabilistic), an **External interfaces** table
  beside the internal module contracts, and an **AI properties** section
  — memory in four layers, evaluation in three, cost with its arithmetic
  — deleted for projects with no model component.
- The model, embedding, retrieval-store, and framework choices are Phase
  2 ADR topics named in `/design-project`, not template sections. They
  were recording a decision, its reasoning, and its rejected alternative
  beside the ADR that already held all three.

Why: memory, evaluation, and cost are whole-system properties, the same
kind of thing as the risk table already in system design. The remaining
sections each had a home already — ADRs for the technology choices, the
module table for the boundary and the interfaces. Two architecture
artifacts now: ADRs answer why this and not that, system design answers
what the system is.

## [1.8.0] - 2026-08-10

Trawl of `sagarika29/ai-system-architect` (MIT). Verdicts and the two
rejected devices: `docs/research/2026-08-10-ai-architecture-trawl.md`.

### Added
- `templates/architecture-ai.md` — the decisions an LLM, embedding, or
  retrieval component forces: the deterministic-versus-probabilistic
  boundary, then model, embeddings, retrieval store, framework,
  interfaces, memory in four layers, deployment, evaluation in three
  layers, and cost with visible arithmetic. Filled at `/design-project`
  Phase 2 whenever the system has such a component — a condition, not a
  project type, so an application and an ML/data project can both use it.
  "None" is a recorded decision; a blank section is a gap. The template
  names which decisions must exist; the ADRs hold their reasoning.
- Risk register in `templates/system-design.md`: risk, likelihood,
  impact, mitigation, and **detection signal**, ranked by expected cost,
  with at least one non-technical row. A mitigation with no detection
  signal is a hope, and where a roadmap gate row checks the risk, the
  signal names that row.
- Confidence field on every ADR — `[High]`, `[Moderate — depends on X]`,
  `[Low — verify before committing]` — and a Phase 2 self-check that
  fails uniform confidence: if every tag reads High, the tradeoffs were
  not examined.

### Changed
- Every deferral — debt-register entry, deferred roadmap item, future
  improvement — is now written as **trigger condition → change →
  unlock**. A deferral with no trigger never gets revisited, because
  nothing says when to look.

### Deferred
- **AI Application scaffold / LLM-RAG skeleton** — trigger: a second
  project needs the same retrieval-and-serving shape → change: extract
  the skeleton from the first one that ships → unlock: `/design-project`
  Phase 5 scaffolds AI applications the way it already scaffolds ML
  pipelines. `templates/architecture-ai.md` is the contract such a
  skeleton must satisfy.
- **Count and geospatial EDA playbooks** — trigger: reference material
  with real technique for either topic lands → change: draft from it in
  the established playbook form → unlock: full topic coverage in
  `exploring-reproducibly`.
- **Mechanical genesis-doc validator** — trigger: a filled PRD reaches
  an approval gate with a missing section or a broken FR reference →
  change: a script in `tests/` that greps for required sections, FR IDs
  with Done-when lines, and assumption-index round-trip, failing closed →
  unlock: the prose self-checks stop being the only guard.

## [1.7.0] - 2026-08-09

Seven amendments distilled from a field run of 1.6.0 — a `/design-project`
pass over an existing document corpus. Provenance and the one deviation
that was declined:
`docs/research/2026-08-09-genesis-amendments-from-field-use.md`.

### Added
- `writing-in-ste` skill — Simplified Technical English as the register
  for genesis documents and any text an agent must parse without a human
  to resolve ambiguity. Ported (not referenced) from
  `danyuchn/asd-ste100-skill`, MIT, which repurposes ASD-STE100 Issue 9;
  the standard's approved-word dictionary is not reproduced. Wired into
  the `using-chimera` routing table and every `/design-project` phase
  gate, with the rewrite pass running before approval, never after.
- `## Terms` table in both PRD templates — one row per term that is not
  common English, one meaning each. This reverses the Glossary rejection
  recorded in the BMAD trawl: STE's one-word-one-meaning rule needs an
  anchor, and without one domain nouns drifted between documents in the
  field run.
- `### Issue schedule` in `templates/prd-ml.md` — the eight properties
  that specify a forecast (issue frequency, issue time, as-of cutoff,
  target set, resolution, lead-time range, output shape, re-issue
  policy), the fixed-event-versus-rolling shape, and a worked example
  with concrete timestamps. The as-of cutoff is the leakage contract; a
  system that leaves it unstated cannot be audited for leakage.
- **Distill mode** for `/design-project` — offered at Phase 0 when an
  authoritative corpus already exists. Distilled PRDs open with a
  precedence header naming the source documents in order. Approval gates
  are unchanged: distillation changes the input, not the discipline.
- **Gate rows** in the roadmap — exploration rows realizing `-`, whose
  deliverable is a written go/no-go note, placed after the rows they
  gate, under the header rule "a slipped gate beats a false-green gate".
  Plus critical-path and parallel-rows footer notes.

### Changed
- ADRs carry three more fields: a status vocabulary that keeps live
  disagreement visible (`proposed`, `accepted, under challenge`), a tier
  label tied to reversal cost that doubles as the build-order argument,
  and a reversal-cost line in Consequences. Small reversible technology
  choices consolidate into one table ADR; deliberate shortcuts go in a
  debt-register ADR with expiry dates reviewed at each gate row.
- `templates/system-design.md` data flow is a mermaid `flowchart`
  (schedules a `gantt`); ASCII arrows are kept only for a single linear
  chain, and repo layout stays a text tree.

## [1.6.0] - 2026-08-03

### Added
- Requirements in the PRD templates: globally numbered `FR-N` blocks,
  each carrying at least one testable `Done when` line. They are the
  first thing in the genesis chain a task can be verified against —
  previously a requirement was restated in new words at every hop from
  PRD prose to verification checklist.
- Inline `[ASSUMPTION: ...]` tags with an index in both PRD templates, a
  guard metric beside every success measure, and an open-questions
  section at PRD altitude.
- `templates/prd-ml.md` gains a Prediction target section (unit of
  analysis, label definition, prediction window, exclusions, known
  prevalence) and states that the promotion threshold is set by the first
  exploration task, not at genesis — model quality never becomes an FR.
- Four-point PRD self-check (substance, done-ness, scope honesty, ID
  integrity) before `/design-project`'s Phase 1 approval gate, matching
  the self-review steps `designing-tasks` and `writing-plans` carry.
- `docs/research/2026-08-03-prd-trawl-bmad.md` — trawl of BMAD-METHOD
  (BMad Code, LLC, MIT), whose PRD template chimera's was originally
  modelled on, with adopt/reject verdicts per device.

### Changed
- `docs/roadmap.md` tables gain a `Realizes` column carrying the
  requirement IDs a row delivers. Task specs name the `FR-N` they realize
  and inherit its `Done when` lines as acceptance criteria;
  `verifying-before-done` builds its requirements checklist from those
  lines; `/start-task` Phase 6 amends the PRD when a task renegotiated a
  requirement. Every touchpoint is conditional on `docs/prd.md` existing,
  so loop runs in repos without genesis docs are unaffected, and
  exploration rows realize no requirements — they inherit the metric,
  baseline, and guard metric instead.

## [1.5.0] - 2026-08-03

### Added
- Zero-storage provenance in the ML Pipelines scaffold: chunked-sha256
  content fingerprint of the processed table recorded per run and checked
  at evaluation, `load_split_frames` replay of any run's exact split
  frames from roots and recipes, seeded Optuna samplers in every family
  tuner, and an `environment.json` package record per run.
- Scaffold technical documentation: `docs/pipelines.md` (per-pipeline
  reference) and `docs/extending.md` (nine recipes covering where a new
  metric, plot, trainer family, or pipeline stage goes).
- Coding-style rules pack (`rules/common/`, `rules/python/`), distributed
  by copy into `.claude/rules/chimera/` via `/new-project` and auto-loaded
  through CLAUDE.md imports; the code-reviewer agent treats rules
  violations as reportable findings. Chimera's own root CLAUDE.md imports
  the pack it ships.
- Per-topic EDA playbooks in `skills/exploring-reproducibly/`: a generic
  spine and a statistical-test appendix shared by four topic playbooks
  (tabular, time series, text, images), wired into `SKILL.md` alongside
  `analysis-style.md`. Externally sourced techniques carry an
  `[external]` marker until exercised in a shipped analysis; count and
  geospatial playbooks remain deferred pending reference material.
- EDA trawl research corpus under `docs/research/` (four documents:
  stated practice, practiced technique across four coursework branches,
  external curriculum cross-check, and the topic coverage map with
  recorded scope decisions).

### Changed
- Scaffold docstrings and comments rewritten in a professional library
  voice: Google-style docstrings throughout, no design-doc or planning
  references, comments state reasons at decision points. Verified
  comment-only via docstring-stripped AST equivalence.
- Scaffold abstraction cleanup: single environment record, shared
  `read_table` reader, trainer-registry if-chain inlined, dead code
  removed. Scaffold test count: 319.

## [1.4.0] - 2026-08-01

### Added
- Per-family tuning/evaluation protocol in the ML Pipelines scaffold,
  keyed on each trainer's own `uses_val_in_fit` declaration (R1.10):
  families whose fit never reads a validation split (`logreg`,
  `random_forest`) tune and fit on train+val pooled and select on an
  honest k-fold CV estimate (`cv_<metric>` in `best.json`); early-stopping
  families (`lightgbm`, `xgboost`, `torch`) keep the standing-val
  protocol.
- Procedure-level cross-validation (R1.11): `cross_validate` runs each
  family's whole training procedure per fold — fresh trainer, per-fold
  early-stopping carve (chronological tail under temporal mode) — and
  `selection.basis: cv` puts every family on the same CV yardstick so
  different families rank against each other in one output directory
  without touching test.
- Declarative, config-overridable search spaces (R1.12): each family
  declares `TUNABLE` (name → default range) in its own class body;
  `trainer.tune.space` narrows any range or drops a name with `false`;
  `tune.metric` is a project metric alias and a null `tune.direction` is
  inferred per metric, so an error metric cannot be silently maximised.

### Changed
- Trainer families are self-contained (R1.12): `sklearn_common.py` is
  dissolved and every family is one hop from `BaseTrainer`, declaring its
  full ML surface — `train`, `predict`, `predict_proba`, `evaluate`,
  `hyperparameter_tune`, `save`, `load`, `log_model` — in its own class
  body, enforced by `__dict__` contract tests. There is no shared Optuna
  sweeper: each family's tuner scores trials by the procedure it ships
  (pooled families via procedure CV, standing-val families on a carved
  20% holdout), in project metric aliases.
- The training pipeline is a pure orchestrator (R1.13): protocol knowledge
  moved into three per-family methods (`fit_frames`, `evaluate_run`,
  `selection_key`) and `pipeline.py` no longer reads `uses_val_in_fit`.
  Trainers stay tracker-free and receive plain values, never config
  objects.
- Booster tuning trials now early-stop against their carved holdout
  instead of training the full `n_estimators`, so tuned winners differ
  from historical runs; the `selection_cv` stage timer became `evaluate`
  (`time_evaluate_s`). Scaffold test count: 309.

## [1.3.0] - 2026-07-31

### Added
- `skeletons/ml-pipelines/` — self-contained ML Pipelines scaffold: four
  config-driven pipelines (data, training, inference, evaluation), each
  with `classes/`, `modules/`, and its own Hydra `configs/` directory,
  over an in-tree `core/` utils package (MLflow tracking with explicit
  run IDs and a JSONL metrics sidecar, run artifacts with latest/best
  pointers, split-membership persistence, seeding, logging, timing,
  pydantic config). Per-family trainers (`logreg`, `random_forest`,
  `lightgbm`, `xgboost`, `torch`) behind one `BaseTrainer` contract with
  per-family Optuna spaces and Hydra `trainer` config group; curated
  MLflow flavor model logging (no autolog); leakage-as-architecture
  boundaries (data pipeline never splits or fits; training owns split,
  fitted preprocessing, model; evaluation consumes the inference
  pipeline's predictions). 241 tests ship with the scaffold.
- Diagnostic artifacts, split by what they need: model-based figures
  (training curves from per-iteration history including booster eval
  curves, feature importances/coefficients, config-gated SHAP) draw
  post-fit in the training pipeline; prediction-based figures (confusion
  matrix, ROC/PR/calibration, residuals) draw in the evaluation pipeline
  and embed in `report.md`. Everything mirrors to MLflow via the
  whole-run-dir upload; `shap` is the optional `explain` extra.
- `skeletons/README.md` — scaffold inventory, pipeline contracts,
  evaluation protocol decision table, scaffolding steps.
- Design provenance: `docs/specs/2026-07-30-pipeline-skeletons-design.md`
  (D1–D13 + revisions R1.1–R1.9) and five evidence trawl reports under
  `docs/research/`.

### Changed
- `/design-project` Phase 5 now scaffolds ML/data and hybrid projects
  from `skeletons/ml-pipelines/` (copy → rename `src/PROJECT/` → set
  pyproject name).

### Deferred
- AI Application scaffold (second skeleton type, R1.1).

## [1.2.1] - 2026-07-30

### Changed
- User-agnostic sweep: all operational surfaces (skills, agents, commands,
  templates) and design docs now speak in role terms (the analyst, the
  maintainer, your human partner) with no personal names or references to
  past conversations. Author metadata in the plugin manifests is the only
  remaining personal reference. Regression guards added: a user-agnostic
  rule in `creating-skills` and a grep check in the smoke matrix.

## [1.2.0] - 2026-07-30

### Added
- `skills/exploring-reproducibly/analysis-style.md` — the analysis
  style contract (dash as structure never prose, de-hyphenated compounds,
  Observations & Findings cell format, decision tables before code,
  mandatory limitations close, chart conventions). Mined from the Micron
  and Mindef assessment corpora (see docs/research/).
- `eda-profiler` agent — mechanical first-pass dataset profiling (shape,
  info, missing/cardinality frame, duplicate checks, robust describe
  screens, target distribution), returning a draft in the style contract
  with judgment calls flagged as questions, never decided. Wired into
  exploring-reproducibly as an offer after Pin Everything.

### Deferred
- Per-topic EDA playbooks (tabular, count, time series, geospatial,
  text) — awaiting additional reference material before drafting.

## [1.1.0] - 2026-07-30

### Added
- `creating-skills` skill — skill authoring synthesized from Anthropic's
  skill-creator, Superpowers' writing-skills, and ECC's learn-eval gate:
  should-this-exist verdict (Create/Absorb/Automate/Drop), format rules,
  match-the-form-to-the-failure doctrine, and a test-before-deploy gate.
  Makes chimera self-sufficient for skill authoring; the external
  skill-creator plugin can be disabled. Routed from the bootstrap
  ("Creating or editing a skill").

## [1.0.0] - 2026-07-29

Initial release. A self-contained personal harness built per the
[v1.0 design spec](docs/specs/2026-07-29-chimera-v1-design.md): 8 skills,
3 commands, 1 agent, 2 hooks, 5 templates.

### Added
- **Skills** — `using-chimera` (bootstrap/router, injected every session),
  `designing-tasks`, `writing-plans`, `test-driven-development`,
  `exploring-reproducibly`, `verifying-before-done`,
  `debugging-systematically`, `finishing-a-branch`. Seven adapted from
  Superpowers (Jesse Vincent, MIT) with mode-awareness added;
  `exploring-reproducibly` written from scratch (pinned data, seeds,
  findings log, stopping rules, promotion rule).
- **Mode system** — every task declares build | exploration at kickoff;
  every loop stage has mode-specific behavior.
- **`/start-task`** — the loop: gate → mode → design → plan → execute →
  verify → finish (review gate inside), with a 3-attempt circuit breaker
  and plan-file resume.
- **`/design-project`** — project genesis: PRD (app-shaped, or ML-shaped
  via CRISP-DM phases 1-2), architecture ADRs, system design (module I/O
  contracts), roadmap backlog.
- **`/new-project`** — thin scaffolding (CLAUDE.md from template,
  gitignore, docs skeleton); never overwrites without a diff + approval.
- **`code-reviewer` agent** (read-only tools) — confidence gates,
  pre-report proof requirements, "zero findings is a valid review",
  false-positive skip list (adapted from Everything Claude Code, affaan-m,
  MIT), plus build and exploration (methodology) rubrics.
- **Hooks** — SessionStart bootstrap injection on `startup|clear|compact`;
  warn-only branch nudge on source edits on main/master (never blocks;
  resolves the edited file's git context; `CHIMERA_SILENCE_NUDGE=1` mutes).
- **Templates** — `CLAUDE.user.md`, `CLAUDE.project.md`, `prd-app.md`,
  `prd-ml.md`, `system-design.md`.
- **Tests & docs** — hook test scripts under `tests/`;
  `docs/update-procedure.md` (three-layer plugin update path);
  `docs/testing/smoke.md` (manual end-to-end matrix).
