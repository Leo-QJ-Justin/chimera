---
name: retrospect
description: Retrospective on field use - friction that would bite other projects becomes a chimera improvement spec; the rest becomes suggested fixes to this project
argument-hint: "[project phase or scope to retrospect | blank]"
disable-model-invocation: true
---

# /retrospect

**Input**: $ARGUMENTS — where the host does not substitute this token, the
input is the text typed after the command.

Turn field experience into improvements. Invoke after significant field
use of chimera (a project phase completed, a run of tasks through the
loop), or when your human partner asks for a retrospective. Each lesson
takes one of two paths: a chimera improvement spec, when it would bite a
different project; otherwise a suggested fix to this project. The spec
format: per change — target file, the edit, a self-contained rationale
citing the observed event inline.

1. **Collect candidates.** Walk the project's history for friction
   events: post-merge corrections, improvised ceremony, decisions
   relitigated after implementation, interrupts where the human forced
   a step chimera did not prescribe, skills that were wrong or silent
   when needed, mistakes a check or the reviewer could have caught,
   expensive or repeated tool calls, information the agent lacked.
2. **Quality-gate each candidate** — actually read the files:
   - Observed, not invented: the rationale must cite a real event or a
     preference your partner stated. A hypothetical failure is not a
     candidate.
   - Reusable, not one-off: would this bite a different project? Yes:
     the chimera path, below. No: the project path (step 5). A lesson
     may take both: a chimera change, plus a local fix until it lands.
   - Overlap check, on both paths: grep the chimera skills, the rules
     pack and the project's own rules for existing coverage; prefer
     amending over adding. Coverage that existed but did not fire (a
     shipped rule the reviewer missed, a cadence the agent ignored) is
     the finding: why it did not load or bind. A shipped rule or skill
     that did not fire takes the chimera path.
   - Form check: match the edit's form to the failure type
     (prohibition + rationalization row / required template slot /
     positive recipe / routing row), and judge the steering text the
     friction touched against the writing-for-agents reference in
     chimera:creating-skills.
3. **Verdict per candidate:** Adopt / Improve then adopt / Absorb into
   an existing change / Drop. Dropped candidates are listed with one
   line of reasoning — a dropped lesson re-surfaces otherwise.
4. **Write the spec** to
   `project/findings/YYYY-MM-DD-chimera-improvements.md` in the
   consuming project, in STE register (chimera:writing-in-ste),
   self-contained for an agent with no project context. Present it
   together with the project fixes (step 5); the plugin edit itself is a separate,
   approved task in the chimera repository.

5. **Project path.** Sort each project lesson by type. Before proposing
   a check, read the repo's own check commands (pre-commit config, CI
   workflow, `scripts/check_layout.py`, the lint and test commands): an
   existing check left unwired or broken is the finding, not a new one,
   and a new check includes whatever runs it.

   | Lesson | Suggested fix |
   |---|---|
   | A fact or preference | a memory entry, or a pointer in the project CLAUDE.md (kept short: it loads in every session) |
   | A repeatable mechanical mistake (a file in the wrong place, a banned call, an import shape) | a check: a lint rule, a `check_layout.py` rule, a pre-commit hook or a CI job, whichever the repo already runs |
   | A missing guardrail: lint, types or tests that no pre-commit hook or CI job runs | that gap itself, as one finding |
   | A repeatable judgment mistake the reviewer missed | a rule in the project's `.claude/rules/`, which the code-reviewer reads |
   | Tool economy: an expensive or repeated tool call | a script or a cheaper command, with a pointer where the agent will look |
   | Information access: a fact the agent could not reach | a pointer to it, a log written to a readable file, or read-only access (a grant only your partner makes) |

   Present the project fixes with the chimera verdicts, most severe
   first (a wrong result that shipped, then lost time, then friction),
   each citing its event. Retrospection only suggests: each fix
   your partner picks becomes ordinary work, by the Amendment path when
   it is one small commit, otherwise a `task` issue per the tracker
   recipe (or a roadmap row) with its own branch and PR. Record the
   picked and dropped fixes, one line each, in a `## Project fixes`
   section of the spec file; with no chimera changes, the file holds
   only that section.

The command never edits the plugin directly, and never runs
automatically — retrospection is invoked, not hooked. Each adopted
change's observed-event rationale becomes its pressure scenario when
the plugin edit lands (`docs/testing/pressure-scenarios/`).
