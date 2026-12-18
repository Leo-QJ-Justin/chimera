---
name: architecture-survey
description: Survey a codebase's hot spots or a named area against the coding rules, report refactor candidates, and turn the picked ones into roadmap rows
argument-hint: "[area, module or pain point | blank for git hot spots]"
disable-model-invocation: true
---

# /architecture-survey

**Input**: $ARGUMENTS — where the host does not substitute this token, the
input is the text typed after the command.

A refactor pays off by making the next change easier, so the survey looks
where changes keep landing. It finds candidates, scores each against the
project's coding rules, and records your human partner's verdict on each.
It proposes no interfaces: a picked candidate is designed later, in
`/start-task` on its row.

## 1. Scope

- An area named in the input: find its files by directory and name
  (`git ls-files | grep -i <area>`) and skip the hot-spot search.
- Blank: list the files the last 200 commits touched most:

  ```bash
  git log -n 200 --name-only --format= | grep -v '^$' | sort | uniq -c | sort -rn | head -20
  ```

  The top files and their directories are the scope. Where no file
  stands out, widen to 500 commits and say so in the report.

Then read, for the scope: the system design's Concepts table and the
PRD's Terms, the ADRs in `project/adr/`, and `project/out-of-scope/`.
A candidate that a rejection record already covers is not raised again
unless the friction it records has grown; then say what grew.

The scope's slug is the directory its files share, in kebab case
(`src/refunds/` gives `src-refunds`), or the named area.
Create the branch `survey/<slug>` from the default branch; everything
the survey writes is committed there.

**Done when** the scope names its files and the reason they were chosen.

## 2. Walk

Dispatch one fresh subagent with no prior context. Give it the scope, the
`rules/common/coding-style.md` and language rule files, and the
documents read in step 1, never your own suspicions. It reads the code,
follows a rule or mechanism out of the scope to find its second copy,
and returns candidates. Each candidate:

- names the files, and each checklist item it fails, with a `file:line`
  quoted as evidence;
- applies the deletion test to every layer it calls forwarding: deleted,
  does the complexity vanish or reappear in each caller;
- counts the hops a reader makes to answer "what does this code do",
  now and after the change.

The checklist items it scores against: hop budget; one home per
meaning; no second mechanism for one job; orchestrators without domain
branches; a port with one adapter (a hypothetical seam); code not
testable at its seams (it constructs its dependencies or mutates its
inputs); a name that claims more or less than its value. A port with
one adapter is kept when a test, a roadmap row, a spec or an ADR names
its second adapter; the candidate cites it. Otherwise the card asks
your partner whether a second adapter is likely (another backend, a
test fake); the recommendation is removal unless they name one.

Check each returned candidate against its quoted line before it goes in
the report. A candidate whose evidence does not hold is dropped.

**Done when** each candidate's evidence is checked.

## 3. Report

Write `project/findings/YYYY-MM-DD-architecture-survey-<slug>.md`. Use
the Concepts and Terms names for the domain (without them, the names the
code uses) and the coding rules' names for structure (seam, adapter,
hop budget, deletion test), never "service", "boundary" or "deep
module".

```markdown
# Architecture survey: <scope>

Scope: <files and why: hot spots over N commits, or the named area>

## 1. <candidate, named for the concept it concerns>
- **Files:** <paths>
- **Fails:** <each checklist item>, `path:line` <quoted evidence>
- **Problem:** <the friction a reader or a change meets today>
- **Proposal:** <what would change, in plain words; no interface>
- **Benefit:** <hops now → after; tests it makes possible or keeps>
- **Before / after:** <two call trees, or one Mermaid diagram each>
- **Strength:** Strong | Worth exploring | Speculative
- **ADR:** <none, or the ADR it contradicts and why reopen it>

## Top recommendation
<which candidate first, and why>

## Verdicts
| # | Candidate | Verdict | Where it went |
```

Raise a candidate that contradicts an ADR only when the friction is
worth reopening the ADR, and say so on the card. The Verdicts table
stays empty until step 4.

**Done when** the report names a top recommendation.

## 4. Verdicts

Present the candidates as one numbered list, each with a recommended
verdict, in grilling format: "yes" accepts every recommendation. A
verdict is one of:

| Verdict | Goes to |
|---|---|
| Pick | a row in `project/roadmap.md` per `designing-tasks/breaking-down.md`: an outcome title ("refund rules readable in one file"), mode `task`, Realizes "none (refactor)" |
| Reject, with a lasting reason a later survey needs | a rejection record in `project/out-of-scope/<concept>.md`, in the format of `triage/triage-records.md`; its Requests line links this report; an existing record for the same concept gets the line added |
| Not now, or a reason that holds only for now | the Verdicts table only |

Picked rows go through breaking-down's quiz (§2). Fill the Verdicts
table and commit the report, the rows and any records:
`docs(survey): architecture survey of <slug>`. The change is records
only, so no review or suite runs. Offer your partner: merge to the
default branch, open a PR, or keep the branch. Once the rows reach the
default branch, and with `project/issue-tracker.md`, publish them per
breaking-down §3, which settles labels, assignees and back-links.

**Done when** every candidate has a verdict and a home, and the branch
is merged, in a PR or kept, per your partner's choice.
