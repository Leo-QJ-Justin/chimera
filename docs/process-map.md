# Chimera process map

> The current shape of the whole loop. Updated in the same commit as
> any change that alters a flow. (Ch. N) marks the v2 change that
> introduced an element; (v1.10 X) marks the v1.10 improvement, A to I,
> that introduced one, (v1.12 X) the v1.12 change, J to Q, and (v1.13 X)
> the v1.13 change, R or S, (v1.14) the mattpocock/skills
> integration, (v1.15) the measured optimization loop, and (v1.16) host
> portability (Claude Code, Copilot, Codex, OpenCode), (v1.17) design
> walkthroughs; a bare
> (v1.10) marks the same release's context-budget pass, which changed what loads rather than what the loop
> does.

## 0. Foggy efforts — /wayfinding (v1.14)

More open decisions than one sitting settles, at genesis or mid-project:
  chart: grill the destination (a feature spec, or the genesis set) →
  breadth-first grilling for the open decisions; no fog = no map →
  map issue (Destination, Notes, Decisions so far, Not yet specified,
  Out of scope) + empty draft of the destination →
  decision tickets as child issues (research / grilling / prototype /
  legwork), blocking wired in a second pass → research tickets resolved
  by parallel researcher agents (one question, primary sources, a
  citation per claim, a stop rule, no further agents) into
  project/research/ (v1.14)
  work: one ticket per session (research excepted): claim → resolve by
  type, with the partner for grilling and prototype; facts another
  person holds via /questionnaire → answer written into the draft and
  committed → gist on the ticket, closed, indexed on the map → fog
  graduates into tickets; a changed decision is a new ticket that
  supersedes, never an edit
  clear (no tickets, no fog): the draft is approved → feature spec via
  the Scope Check path, or /design-project resumes and cites it;
  nothing is built on the map

## 1. Project genesis — /design-project

Phase 0  TYPE             project type; existing repo?; brainstorm/distill
Phase 1  DISCOVER         brainstorm: problem, users, consumers, in
                          grilling rounds; /wayfinding offered when
                          the decisions outrun one sitting (v1.14)
   ↓
Phase 1a DATA-CONTACT SPIKE   (Ch. 2) fires when a real corpus or
   artifact format exists, or a system the project runs against
   (identity, network path, target engine) (v1.13 R):
   pin samples → name the priority authority doc →
   dispatch corpus-profiler (mechanical profile + handoff
   sections; judgment returned as questions) →
   close decision-blocking evidence gaps →
   human + main agent write the decision brief per the
   "profile → brief" recipe in writing-comparative-reports
   (population join, constraint move, reference implementation,
   bidirectional grounding, live conflicts, evidence labels)
   NOTE: genesis runs no prior-art survey of its own — that trigger
   is deferred. Whenever writing-comparative-reports IS used on
   outside products or published methods, its guard applies: a
   mapping by cited instance + a ruled-out section; the survey
   proposes, the evidence decides (v1.10 I)
   ↓
Phase 1b BIND             (Ch. 8) convert evidence into commitments,
   each as evidence → constraint → implications:
   • format/input requirements   • scope
   • persistent model — if external consumers / audit trail /
     migration-cost triggers fire → persistent-model-discovery
     skill → project/technical-requirements.md → human approval
     (untriggered: one line in the PRD, no file)
     seven questions: grain, immutability, corrections, consumers,
     scope, failure modes, acceptance — what an absence does, to
     which unit, and whether the source can supply it (v1.10 G)
   a commitment waiting on facts another person holds →
   /questionnaire: grill the send (who, what must come back), not
   the subject; sent as an assigned issue or a plans/ draft;
   answers committed to project/research/ (v1.14)
   self-check: commitments trace to evidence; violators have
   dispositions (Ch. 11)
   ↓
Phase 1c walkthroughs     (v1.17) when the idea has several parts,
   people who act, or changing data → walking-through-designs, before
   the PRD: a rough map (people, steps, screens; no modules) sketched
   from the brainstorm, brief and commitments, or the distilled corpus →
   views take turns, one tab each on one page: system map → mockup when
   people see screens → actor table (every state × every person) when a
   case waits in stages → a drawing of the project's own when the flaw
   would sit in the data, computed by a trial of the steps → map again;
   each is pondered as a whole, then followed case by case → findings logged → fixed when an agreed
   requirement settles it, else asked with a recommendation → the change
   is carried into the other views → until every view, looked over since
   the last change, shows nothing new → partner looks → endings feed
   *Done when*; one home: project/walkthroughs/
   ↓
Phase 1c PRD              written against brief + commitments;
                          cites them, never re-litigates them;
                          self-check: cited commitments exist,
                          FR IDs contiguous (Ch. 11);
                          "required" names exactly the values whose
                          absence stops acceptance (v1.10 G)
Phase 2  ARCHITECTURE     ADRs; one-line Tier-1 ADR points at the
                          TRD when one exists (Ch. 8, 11)
Phase 3  SYSTEM DESIGN    preamble states grain / immutability /
                          consumers per the TRD, verbatim (Ch. 8, 11);
                          Concepts table first: every name the design
                          adds, with kind, grain and owner; PRD Terms
                          hold domain terms only; both tables
                          list rejected synonyms as Avoid (v1.14);
                          edge modules; data
                          flow shows per-item scope, commits and
                          safeguards; added mechanisms listed for the
                          owner (v1.12 Q);
                          a system map is updated and walked again, and
                          owns the parts and connections (v1.17);
                          Use cases table for application and
                          hybrid projects: actor, action, use case,
                          ports, adapters, delivery edge; ML/data
                          deletes it (v1.13 S)
Phase 4  ROADMAP          queue of rows; gate rows; Realizes column;
                          a row names its outcome, never its method,
                          and a held proposal is a cited note (v1.10 F);
                          rows are vertical slices: row 1 a walking
                          skeleton through every module (ML: the whole
                          pipeline on a sample, with a baseline), each
                          later row one behavior (v1.14); rows ordered
                          and quizzed on size and edges per
                          designing-tasks/breaking-down.md (v1.14)
Phase 5  SCAFFOLD         skeleton; /new-project, whose tracker phase
                          picks the tracker from the git remote and
                          writes project/issue-tracker.md: labels,
                          mapping, one recipe per operation (v1.14),
                          and an AGENTS.md pointer to CLAUDE.md for
                          hosts that read only AGENTS.md (v1.16);
                          commit genesis; with a tracker, rows published
                          as issues, blockers first, on the partner's
                          yes, issue numbers written back (v1.14)

## 2. Build-mode task — /start-task

Phase 1: input may be an issue #N; blank lists ready work; the issue
  is claimed before design, through the tracker recipe (v1.14)
Phase 1: a row naming a parked branch re-validates its notes by
  trial rebase before design (v1.10 E)
   ↓
designing-tasks:
  explore context → re-present FR contents for re-confirmation
    (Ch. 1)
  step 1b process notebook, when the task depends on an unobserved
    external system or adds or reshapes a staged process: brief
    approved → notebook run against the real systems, outputs kept,
    no project imports → findings + stage-output fixtures; a premise
    it cannot settle is an open live check (v1.13 R)
  grilling rounds: every question whose prerequisites are settled,
    numbered, each with a recommendation "yes" accepts; facts looked
    up, only decisions asked; conflicting words challenged next
    round; decisions written to the spec as they land; /wayfinding
    offered when they outrun one sitting (v1.14)
  correctness-path heuristics and scope
    renegotiations are ASKED, never only recorded (Ch. 7); an
    accepted heuristic names an input it gets wrong (v1.10 A)
  a rule is presented as 3+ traced cases; a bulk artifact is
    produced one unit first and ruled on (v1.10 A)
  design aids, on demand: a public hard-to-change interface is
    designed twice by parallel subagents; a rule gets a logic demo
    (pure module + double-click HTML page); an open screen layout
    gets variants or a mockup, frontend/ or not (v1.17); all on a never-merged
    prototype/<name> branch, verdict in Decisions (v1.14)
  walkthroughs: a task that adds or reshapes a flow, or a project
    with project/walkthroughs/ → walking-through-designs before the
    design is presented: map changed first, then the other
    views looked over, the affected walkthroughs shown with the design
    (v1.17)
  scope check: work that spans several PRs is a feature → feature
    spec (templates/feature-spec.md): new FRs, seams, decisions,
    rows split per breaking-down.md; on approval FRs go to the PRD,
    rows to the roadmap and, with a tracker, to sub-issues of the
    feature's parent issue; each row gets a task spec that inherits
    its seams (v1.14)
  delta design: a row under an approved feature spec gets a row note
    — seams and Done when confirmed, only open decisions grilled
    (v1.14)
  task spec carries: Decisions section (Ch. 1) + flow sketch against
    the hop budget (Ch. 6); Seams, confirmed with the human partner
    before approval (v1.14)
  flow sketch answers grain, lifecycle owner, commit scope and
    failure policy before helpers; existing vocabulary read first;
    a safeguard the coding rules require is recorded with its
    failure; each mechanism beyond that is ASKED; a declined
    proposal is listed visibly with the failure it would prevent;
    shared root words keep one meaning (v1.12 L)
  value forms state the FORM of each value, not only its type;
    every aggregate ships the instances behind it (v1.10 C)
  STE register; notation defined at first use (Ch. 3)
  spec carries Evidence when step 1b ran: notebook, findings,
    fixtures, live checks table (v1.13 R)
   ↓
writing-plans:
  each plan task a thin vertical increment ending green and
    committed: a resume checkpoint (v1.14)
  plan carries an empty ## Deviations section (Ch. 5)
  plan carries ## Preconditions: every external resource with the
    one command that proves it live (v1.10 E)
  plan carries ## Contract Changes for a rename or representation
    change: every surface, old and new meaning, compatibility
    decision (v1.12 M)
  each open live check becomes a ## Preconditions row (v1.13 R)
   ↓
Phase 4 opens (both modes): preconditions run BEFORE task 1; a
  failure stops the phase — renew / reorder / split (v1.10 E); a
  renewal only the partner can do gets a wizard offer: a bash script
  from wizard/template.sh, one-off in plans/ or repeatable in scripts/,
  traced not run by the agent, then the preconditions rerun (v1.14)
   ↓
execution, inline by default; subagent execution on offer for a long
  plan, an absent partner or a ready-for-agent issue: one implementer
  per task from a brief file, report with RED/GREEN evidence, task
  review with spec and quality verdicts, three fix rounds then a
  ruling, ledger in plans/; ordinary ambiguities ruled and logged,
  must-ask items pause their task; implementers commit on the branch,
  never merge (v1.14)
   ↓
test-driven-development (execution):
  test cadence: type checker and touched test files during a task;
    the full suite before each commit when it takes under a minute,
    else once, at verify; /clear between rows is safe (v1.14)
  two named failures, each with its tell: horizontal slicing (more
    than one new test red at once) and the tautological test (v1.14)
  writing-good-tests.md loads ONLY for mocks/fakes, helpers or
    cleanup, artifact tests, or nontrivial expected values (v1.10);
    also for a call to a database, service or third-party API, where
    the far end's category picks the double: none in-process, a local
    instance of the same engine, an in-memory fake behind a port, or
    a mock adapter from a recorded response (v1.14)
  deviations logged in ## Deviations at the moment they are made
    (Ch. 5)
  a process notebook's stage outputs are acceptance criteria:
    equality, replayed recorded response, or metric at least the
    notebook's (v1.13 R)
   ↓
verifying-before-done
   ↓
finishing-a-branch:
  Step 0  code-reviewer briefed with spec + plan constraints + the
    deviations list framed as questions (Ch. 5); it proves
    new-behavior coverage by an executed mutation on a scratch
    copy — nothing moved = inconclusive (v1.10 H); a spec axis first,
    each finding quoting its spec line as Missing, Extra or Wrong, and
    a Missing or Wrong at HIGH blocks; a base that does not resolve or
    an empty diff returns "Cannot review", no verdict (v1.14)
  Step 0b documents the diff made stale are updated once, from the
    reviewer's stale-document list plus a walk of the diff; tasks
    leave them alone (v1.12 P); then every Decisions entry marked
    task-local or written into its living document, plus an ADR
    when hard to reverse, surprising and a real trade-off (v1.14);
    a convention
    change gives every artifact holding the old answer a
    disposition (v1.10 D)
  Step 1  green suite → size and scope asked before the menu: over
    400 lines a split offered, an unrequested change kept or moved out
    by the Split path, a weakened check asked; a removed commit reruns
    Step 0 and Step 1 (v1.14) → menu (merge / PR / keep); a PR gets a
    conventional title and Why / Summary / Evidence / Decided without
    you / Review focus + Risk, inside the repo template; a local merge
    leaves the same record on the issue (v1.14); after integration the
    issue is closed per the tracker recipe (v1.14)

Feature run — /run-feature (v1.14), build rows of an approved feature
  spec of three or more rows; the main session is the controller:
  delta design for every row with the partner, correctness-path
  choices asked up front → rows ready-for-agent →
  integration branch feature/<slug> in the main checkout, feature
  ledger (row states), shared context file (seams, decisions,
  Concepts rows) →
  per frontier row (computed from roadmap + ledger, never tracker
  counts), at most three running at once, in parallel, rows sharing a
  module serialised; each reviewed as it returns where the host runs
  subagents in the background, else per batch (v1.16):
    worktree row/<slug> from the integration tip → planner subagent →
    ignored files copied, preconditions in the worktree (fail = row
    held) → subagent execution → Step 0 review with mutation proof
  per clean row, one at a time: merger merges the integration tip in,
    full suite, behavior-changing resolution reviewed → fast-forward;
    a must-ask pause holds only its row →
  feature check (name drift, duplicated mechanisms, stale documents) →
  finishing-a-branch Steps 0b and 1, once → one PR to main, merged by
  the partner; a run that stops with rows open leaves a draft PR

## 3. Exploration-mode task — /start-task

Phase 1: a row naming a parked branch re-validates its notes by
  trial rebase before design (v1.10 E)
   ↓
designing-tasks → research brief with decision line
   ↓
writing-plans: experiment plan + stopping rule; ## Preconditions and
  an empty ## Deviations, as in build (Ch. 5, v1.10 E)
   ↓
Phase 4 opens (both modes): preconditions run BEFORE task 1; a
  failure stops the phase — renew / reorder / split (v1.10 E)
   ↓
exploring-reproducibly:
  playbook-stat-tests.md loads ONLY for an inferential claim, test
    selection, or a group judgment beyond the sample (v1.10)
  pin snapshot → eda-profiler (one tabular dataset) or
  corpus-profiler (heterogeneous corpus) (Ch. 2)
  findings doc closes with Decision + Constraint + Implications on
  every adopt, or "no design consequence" (Ch. 9)
  an aggregate whose instances cannot be listed is not verified
    (v1.10 C)
   ↓
code-reviewer (exploration rubric, checks the closure) (Ch. 9)
   ↓
finishing-a-branch: findings merge; experiment code archived

## 4. After the loop closes

A bug, test failure or result that makes no sense, at any point
   → debugging-systematically (v1.14): build a loop first — one
     command, already run, red on the reported symptom, deterministic,
     fast where tightening allows, agent-runnable → minimise →
     3 to 5 ranked hypotheses, each with a prediction → one-variable
     probes, debug lines tagged → which output is right, a value choice
     asked → regression test at a correct seam, first → three failed
     fixes stop for the architecture → cleanup; commit names the
     winning and the ruled-out hypotheses; a findings entry offered

Small behavior change to already-merged work
   → Amendment path in finishing-a-branch/post-loop-paths.md
     (Ch. 4), routed from
     using-chimera: no spec, no plan; tests move with the change;
     every ARTIFACT encoding the amended behavior moves in the same
     commit — docs, fixtures, labelled data, tests, prompts (v1.10 D);
     with no branch, that one commit is its Step 0b (v1.12 P)

An issue filed from outside the loop
   → /triage (v1.14): read, search the code by concept and
     project/out-of-scope/, verify (reproduce a bug); the partner
     picks a route: new row (brief, roadmap row per
     breaking-down.md), Amendment path, bug (brief with the
     reproduction, debugging first), needs info (triage notes), or
     wontfix (already built, or a rejection record linked from the
     PRD Non-goals when it bounds the project); every comment carries
     the AI disclaimer and is posted on the partner's yes

Where to refactor
   → /architecture-survey (v1.14): scope = a named area or the files
     the last 200 commits touched most; Concepts, Terms, ADRs and
     project/out-of-scope/ read first → one fresh subagent scores the
     scope against the coding-rules checklist, each candidate with a
     quoted file:line and a deletion test → evidence checked → report
     in project/findings/ on a survey/<slug> branch → partner verdicts:
     pick (a refactor row per breaking-down.md, published after merge
     with a tracker), reject (rejection record), not now; no interfaces
     proposed

Where am I, what comes next, or how Chimera handles a situation
   → /ask-chimera (v1.14): state read (branch, plan, git log, ledger,
     handoffs, the claimed issue) → placed on this map with evidence →
     the next command; a question is answered from this map and the
     routing table, or "the map has no step for this"
   session boundaries (start-task): continue → /clear (/new on
     OpenCode) → /handoff → subagent → /compact, with an instruction
     where the host takes one (v1.16); spec → plan continue,
     plan → execute continue or /compact keeping plan and Decisions,
     between plan tasks continue (/clear safe), mid-task and full
     /handoff, review a subagent, row merged /clear (v1.14)

A session ends mid-work
   → /handoff (v1.14): repository state read, not recalled; Next,
     Where we are, Records (pointers, never copies), Open (failed
     attempts, unanswered questions, from the conversation), Load;
     timestamped, secrets searched for and redacted → a comment on the
     work's issue on the partner's yes, else plans/handoff-<branch>.md

A reply the partner did not follow
   → /wait-what (v1.14): diagnose by explaining-clearly's eight causes
     → re-pitch: where we are, the point, words defined, one real
     example, the assumption; about three items, nothing new decided;
     "simpler" swaps the example for an outside analogy

Part of a task moves to a later row
   → Split path in finishing-a-branch/post-loop-paths.md: a named
     branch, never a stash; named in the inheriting row, the
     hand-off, and an execution amendment (v1.10 E)

## 5. The learning loop (chimera improving chimera)

Field use accumulates friction
   → /retrospect (Ch. 12): collect friction events → quality-gate
     (observed, reusable, overlap grep on both paths, form check) →
     verdicts → improvement spec in the project's project/findings/;
     steering text judged against creating-skills' writing-for-agents
     reference (v1.14); a lesson that would not bite another project
     takes the project path: fact or preference → memory or CLAUDE.md,
     mechanical mistake → a check and what runs it, missing guardrail,
     judgment mistake → a .claude/rules/ rule, tool economy,
     information access; only suggested, a picked fix is an Amendment
     or a task issue (v1.14)
   → implement in the chimera repo: each change pressure-tested
     against its own failure story before landing (Ch. 10)
   → context cost is a gate too: tests/check-skill-budgets.py
     enforces per-file, per-description and whole-bundle budgets;
     a skill that cannot fit argues about its ceiling, never
     about its triggers (v1.10)
   → compression is a measured loop, not a word limit: L = words a
     build task loads, weighted by how often each file loads; one cut
     per trial (move to a Load-when file, merge, delete a no-op,
     reword), guarded by blind-scored walks of the affected pressure
     scenarios; a kept cut ratchets its ceilings down; stop when a round
     gains under 2% of L (v1.14; docs/testing/compression-log.md)
   → text that must shrink, or a rule that keeps failing its
     scenarios → /optimize (v1.15): run file pre-registered and
     approved (objective, weights, margin, walks, stop rules, seed) →
     calibrate: validation walked 3 times and train once on the
     baseline; never-held items ruled by the partner; flaky items and
     the guard's simulated error rates recorded →
     per trial, sequential, one edit (move, merge, delete, reword;
     never the discipline stack): screen = 1 walk of each affected
     train scenario; guard = 3 walks of each affected validation
     scenario, blind-scored, rule a per item, rule b on the paired
     scenario difference against the margin → keep (ceiling ratchets)
     or revert, logged either way →
     stop: round gain under 2%, 3 reverts in a row, or budget →
     test once: every test scenario walked 3 times per arm; Δ, lower
     bound, validation-minus-test gap; "not confirmed" goes to the
     partner, never back into the loop → overlap check →
     finishing-a-branch (v1.15)
   → the scenario set is a dataset: front matter tags each scenario
     (surface, phase, failure form, mode, polarity, provenance,
     split), items are numbered, manifest.py check keeps it valid
     (v1.15)
   → this map updated in the same commit as any flow change (Ch. 13)
