# Spec: load chimera in GitHub Copilot (VS Code and CLI)

> Build-mode task spec. Written 2026-09-19 from the approved plan. Evidence:
> `docs/research/2026-09-19-copilot-compatibility.md`. Register: plain
> technical English, one meaning per term.

## Problem

Chimera ships as a Claude Code plugin. GitHub Copilot in VS Code and
Copilot CLI both detect the Claude plugin layout, and skills, agents, the
SessionStart hook and the rules pack already match VS Code's conventions.
Three mechanisms do not port:

1. Slash commands in `commands/*.md`. Neither Copilot host loads them. Both
   surface skills in the `/` menu, and Claude Code's own docs call the
   commands directory the older format.
2. The branch-nudge hook. VS Code parses but ignores hook matchers, so the
   PreToolUse hook fires on every tool call. Tool input keys are camelCase
   there, and tool names differ from Claude's.
3. Copilot CLI reads a flat `additionalContext` key from a SessionStart
   hook. VS Code and Claude Code read the `hookSpecificOutput` envelope.

## Outcome

One repository, one layout. The same install works on Claude Code, VS Code
Copilot Chat and Copilot CLI with the same loop and the same entry points.

## Decisions

| Decision | Choice | Date, role |
|---|---|---|
| Packaging of the four commands | Convert to user-invocable skills with `disable-model-invocation: true`; delete `commands/` | 2026-09-19, maintainer |
| Skill names in prose | Keep `chimera:<name>` (correct on Claude Code and VS Code; the suffix resolves on the CLI) | 2026-09-19, maintainer |
| Hosts in scope | VS Code (tested live) and Copilot CLI (edits made; verification deferred until installed) | 2026-09-19, maintainer |
| Plugin layout | Keep the Claude layout; no `com.github.copilot/` namespace, no `.github/` copy | 2026-09-19, maintainer |

Each decision is task-local except the first, which changes a convention:
the entry points are skills from this release on. Artifacts holding the
old answer (README contents list, `creating-skills` format rules, the smoke
matrix grep list) move in the same commit.

## Interfaces

**Entry-point skill** (`skills/<name>/SKILL.md`, four of them):

```yaml
---
name: start-task
description: <unchanged>
argument-hint: "<unchanged>"
disable-model-invocation: true
---
```

Body unchanged except the input line, which reads
`**Input**: $ARGUMENTS — where the host does not substitute this token, the
input is the text typed after the command.` Claude Code substitutes; VS Code
appends the trailing text to the prompt. `start-task` additionally rewrites
its Phase 1 reference to `$ARGUMENTS` as "the input", for the same reason.

**Branch nudge** (`hooks/branch-nudge.py`), stdin JSON in, stdout JSON out:

- Path: first non-empty of `tool_input.file_path`, `notebook_path`,
  `filePath`, `path`, `files[0]`.
- Filter: when `tool_name` is present and not in the edit-tool allow-list,
  exit 0 silently. When absent, proceed. This is a heuristic: an edit tool
  whose runtime name is missing from the list produces no nudge on `main`.
  A silent miss costs less than a nudge on every read, and the smoke
  matrix records observed names against the list.
- Warn: stderr line (unchanged) plus stdout `{"systemMessage": "<line>"}`,
  exit 0. Never a permission decision.

**SessionStart** (`hooks/session-start`): one JSON object carrying both
`hookSpecificOutput.additionalContext` and top-level `additionalContext`
with identical content.

**Agents**: `include-custom-instructions: true` added to the three
frontmatter blocks. Tools and model lines unchanged.

**hooks.json**: top-level `"version": 1`; PreToolUse matcher
`Write|Edit|MultiEdit|NotebookEdit`.

## Acceptance

- `python3 tests/check-skill-budgets.py --enforce` passes with the four
  entry-point skills registered.
- `tests/test-session-start.sh` asserts both output keys.
- `tests/test-branch-nudge.sh` covers camelCase keys, a `files` array, a
  non-edit tool name, and the stdout JSON shape.
- Live in VS Code: plugin installs from source; `/chimera:start-task`
  appears in the `/` menu; the nudge shows on a `.py` edit on `main` and
  not on a read; the bootstrap is present in a fresh chat.
- Live on Copilot CLI when installed: skills, agents and hooks load.

## Non-goals

Agent Plugins 1.0 layout; `.github/` copies for the cloud coding agent;
renaming skill references; CLI live verification when the CLI is absent.
