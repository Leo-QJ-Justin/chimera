# Notice

Chimera is MIT-licensed. It adapts MIT-licensed material from four
upstream projects. The per-skill attribution blockquotes were removed in
v1.10.0's context-budget pass — they cost context on every session load for
information the running agent never uses. This file is their one home
instead; nothing is unattributed.

## Upstreams

| Project | Author | License | What chimera adapts |
|---|---|---|---|
| [Superpowers](https://github.com/obra/superpowers) | Jesse Vincent | MIT | the majority of the skill set — see per-skill table below |
| [Everything Claude Code](https://github.com/affaan-m/everything-claude-code) | affaan-m | MIT | the review agent, Pattern Grounding, the learn-eval quality gate |
| [`danyuchn/asd-ste100-skill`](https://github.com/danyuchn/asd-ste100-skill) | danyuchn | MIT | `writing-in-ste`, ported whole |
| [mattpocock/skills](https://github.com/mattpocock/skills) | Matt Pocock | MIT | writing-for-agents theory; the wait-what re-pitch behind `explaining-clearly`; the triage state machine, brief and out-of-scope records; the questionnaire; the feature run; wayfinding; the named TDD failures, dependency categories, deletion test and seam rules; the loop-first debugging phases; the reviewer's spec axis and fail-fast check; the PR shape; the architecture survey; the researcher agent; the retrospect project-path categories; the handoff and wait-what commands; the wizard skill and its template; the ask-chimera command and the phase-boundary order |

## Per-file provenance

| chimera file | Upstream | Adaptation |
|---|---|---|
| `skills/designing-tasks` | Superpowers `brainstorming` | slimmed to task altitude, made mode-aware; project-level design moved to `/design-project` |
| `skills/writing-plans` | Superpowers `writing-plans` | plus ECC's Pattern Grounding and chimera's experiment-plan variant |
| `skills/test-driven-development` | Superpowers `test-driven-development`; mattpocock/skills `tdd` and `codebase-design` (DEEPENING.md) | plus chimera's deterministic boundary and promotion rule; named failures (horizontal slicing, tautological test), the dependency-category table and mock drift adapted from mattpocock |
| `skills/verifying-before-done` | Superpowers `verification-before-completion` | — |
| `skills/debugging-systematically` | Superpowers `systematic-debugging`; mattpocock/skills `diagnosing-bugs` | rewritten around mattpocock's loop-first phases (loop exit criterion, minimise, ranked falsifiable hypotheses, tagged probes, correct seam, cleanup, redaction); Superpowers' three-failed-fixes stop and partner signals kept; Chimera's stage comparison, correctness-path ask and findings entry |
| `skills/finishing-a-branch` | Superpowers `finishing-a-development-branch`; mattpocock/skills `pr` | chimera's review gate folded in as Step 0; `pr-body.md` adapts mattpocock's PR sections, with size limits from Google eng-practices and the SmartBear/Cisco review study, and CI-first review from GitHub Docs and AQ's agent-PR guide |
| `skills/architecture-survey` | mattpocock/skills `improve-codebase-architecture` | adapted: scored against Chimera's coding-rules checklist with quoted evidence; a committed Markdown report replaces the HTML one; verdicts become roadmap rows or rejection records instead of a grilling loop |
| `agents/researcher.md` | mattpocock/skills `research` | adapted: a decision the answer feeds, a stop rule, a label per claim, version pinning from the lockfile, injected-text handling and a fixed output form added |
| `skills/retrospect` (project path) | mattpocock/skills `retro` | adapted: its categories (unwired check, no guardrail, mechanical vs judgment rules, tool economy, information access) sorted under Chimera's reusable-or-project gate; fixes suggested, then routed as ordinary work |
| `skills/handoff` | mattpocock/skills `handoff` | adapted: Chimera's records and ledgers, an Open section from the conversation, saved to the work's issue or git-ignored `plans/` instead of the OS temp directory |
| `skills/wait-what` | mattpocock/skills `wait-what` | widened: diagnosis by explaining-clearly's causes before the re-pitch; Terms and Concepts tables instead of GLOSSARY.md; a `simpler` mode |
| `skills/wizard` | mattpocock/skills `wizard` (SKILL.md and `template.sh`) | `template.sh` copied unchanged (MIT, Copyright (c) 2026 Matt Pocock); SKILL.md adapted: `plans/` vs `scripts/` placement, the Phase 4 precondition offer, `.gitignore` and shared-secret guards |
| `skills/ask-chimera` | mattpocock/skills `ask-matt` | adapted: answered from Chimera's shipped process map and the project's state; the phase-boundary order (continue, /clear, handoff, subagent, /compact) feeds the start-task Session boundaries table |
| `skills/creating-skills` | Anthropic skill-creator guidance; Superpowers `writing-skills`; ECC learn-eval quality gate | synthesized |
| `skills/writing-in-ste` | `danyuchn/asd-ste100-skill` | ported |
| `skills/creating-skills/writing-for-agents.md` | mattpocock/skills `writing-for-agents` (SKILL.md and SKILL-MECHANICS.md, commit `0cf239c`) | adapted: Chimera vocabulary, positive targets paired with Chimera's discipline guardrails, pruning tied to Step 4 |
| `skills/explaining-clearly` | mattpocock/skills `wait-what` | the re-pitch idea widened into a check run before sending; the eight causes are Chimera's |
| `skills/triage` | mattpocock/skills `triage` (SKILL.md, AGENT-BRIEF.md, OUT-OF-SCOPE.md) | adapted: routes into Chimera's loop (new row, Amendment path, debugging, wontfix); records at `project/out-of-scope/`; labels from the tracker recipe |
| `skills/questionnaire` | mattpocock/skills `to-questionnaire` | adapted: Chimera register; sent as a tracker issue or a `plans/` draft; answers filed in `project/research/` |
| `skills/wayfinding` | mattpocock/skills `wayfinder` | adapted: destination always a Chimera document; answers written into one draft, not held on tickets; `task` type renamed `legwork` (`task` is the build-row label; `chore` is a commit type); no execution on the map; facts another person holds go through `/questionnaire` |
| `skills/run-feature` | mattpocock/skills `implement-spec` | adapted: Chimera delta design for every row before dispatch, per-row review with mutation proof before merge, a capped frontier that serialises rows sharing a module, a shared context file against name drift, one feature-level check |
| `skills/start-task/subagent-execution.md` | Superpowers `subagent-driven-development` (obra/superpowers @522986d); mattpocock/skills `implement-spec` | adapted: brief and report files, per-task spec and quality review, capped fix loop, ledger and rulings from Superpowers; Chimera's TDD evidence, Deviations and must-ask list; Step 0 as the one final review |
| `agents/code-reviewer.md` | ECC code-reviewer; Superpowers reviewer template | attribution retained in-file |

## ASD-STE100

`skills/writing-in-ste` applies the principle of ASD-STE100 Issue 9
(January 2025), maintained by the Simplified Technical English Maintenance
Group. The standard's approved-word dictionary is **not** reproduced in
this repository; the principle behind it is applied instead. For
word-by-word compliance use the free official download at
<https://www.asd-ste100.org/>.
