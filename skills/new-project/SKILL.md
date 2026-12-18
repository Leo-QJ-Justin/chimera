---
name: new-project
description: Scaffold chimera project files - CLAUDE.md, AGENTS.md pointer, gitignore, records skeleton, issue tracker recipe - into the current directory
argument-hint: "[blank]"
disable-model-invocation: true
---

# /new-project

Thin scaffolding. Copies templates and initializes conventions — makes a
home for project docs without generating any.

## Phase 1 — PRECONDITIONS

- If `CLAUDE.md` or `AGENTS.md` already exists: show a diff of the
  proposed additions and **never overwrite without approval** —
  merge/append instead.
- If not a git repository: `git init -b main`.

## Phase 2 — GITIGNORE

Ensure `.gitignore` contains (append missing entries, preserve existing):

```
plans/
.worktrees/
```

plus stack defaults for the detected language (e.g. `__pycache__/`,
`.venv/`, `*.egg-info/` for Python; `node_modules/`, `dist/` for Node).

## Phase 3 — CLAUDE.md

Copy [CLAUDE.project.md](../../templates/CLAUDE.project.md) and fill:

- **Brief**: ask for one paragraph — or take it from `project/requirements.md` if
  present (arriving from /design-project).
- **Default mode**: ask — build | exploration.
- **Commands**: probe `package.json` scripts, `pyproject.toml`, `Makefile`,
  `justfile`. **Only verified commands — never invent.** Leave "n/a" for
  anything not detected.
- **Architecture**: link `project/requirements.md`, `project/design.md`,
  `project/roadmap.md`, `project/adr/` — only the ones that exist.

CLAUDE.md is the one home for instructions. Write `AGENTS.md` as a
pointer for hosts that prefer it (Codex, OpenCode):

```markdown
# Agent instructions

Read [CLAUDE.md](CLAUDE.md) and the rule files it imports before any work.
```

## Phase 3b — RULES

Copy the rules pack into the project — entire directories, never
flattened (`common/` and `python/` share filenames):

```bash
mkdir -p .claude/rules
cp -r "<skill-dir>/../../rules" .claude/rules/chimera
```

`<skill-dir>` is this skill's directory; the plugin root is two levels up.

If `.claude/rules/chimera/` already exists: show a diff of the differing
files and **never overwrite without approval**.

The filled CLAUDE.md imports what was copied. Keep the
`python/coding-style.md` import only for Python projects — the
`pyproject.toml` probe from Phase 3 decides; delete that line otherwise.

## Phase 4 — RECORDS SKELETON

```bash
mkdir -p project/specs project/findings project/adr
```

Add `notebooks/` when the project needs one: exploration, or a process
notebook (chimera:designing-tasks, step 1b).

## Phase 4b — ISSUE TRACKER

Write `project/issue-tracker.md` from
[issue-tracker.md](../../templates/issue-tracker.md). Load
[trackers.md](trackers.md) now: it picks the tracker from the git remote
and gives each operation's recipe. Your human partner confirms the pick.
Fill the Tracker section and the Operations table; keep Labels and
Mapping as written, except a described tool's field map.

Labels and milestones on a remote tracker are shared state: show the
list and create them only on your partner's yes. Milestones come from
`project/roadmap.md` phases; with no roadmap, create none yet. A local tracker gets
`project/issues/`.

If `project/issue-tracker.md` exists, show a diff and never overwrite
without approval.

## Phase 5 — COMMIT

```bash
git add -A && git commit -m "chore: scaffold chimera project files"
```

Report what was created and what was skipped (already existed).

## Non-Goals

This command does NOT: generate PRDs or design docs (that's
/design-project), pick architecture, install dependencies, create
application code, or publish roadmap rows as issues (that is
`designing-tasks/breaking-down.md`).
