# Research: Chimera on Codex and OpenCode, and Copilot gaps since v1.13

> Evidence for the v1.16 host-portability change. Read 2026-12-18 from
> each host's own documentation. "Documented" means the host's docs say
> it; "untested" means no live run yet (smoke section 7).
> Baseline for Copilot: `2026-09-19-copilot-compatibility.md`.

## Question

Which Chimera surfaces load on Codex and OpenCode as shipped, and which
v1.14–v1.15 additions assume Claude Code?

## Findings by surface

| Surface | Claude Code | Copilot (VS Code, CLI) | Codex | OpenCode |
|---|---|---|---|---|
| Plugin install | Claude marketplace | reads Claude layout | accepts Claude-compatible manifest and `.claude-plugin/marketplace.json` (documented) | no Claude plugin loader; JS plugins only |
| Skills | `skills/` | `skills/` | plugin `skills/` (documented) | `skills` paths in `opencode.jsonc`, or `.claude/skills` (documented) |
| `disable-model-invocation` | honored | honored | ignored; `agents/openai.yaml` `policy.allow_implicit_invocation: false` | honored (documented) |
| Agents | plugin `agents/*.md` | plugin `agents/*.md` | TOML in `~/.codex/agents/`; plugins do not ship agents | Markdown with `mode: subagent` in `.opencode/agents/` |
| Hooks | `hooks/hooks.json` | same file | plugin `hooks/hooks.json`, trusted in `/hooks`; sets `CLAUDE_PLUGIN_ROOT` | none (JS plugins) |
| SessionStart output | `hookSpecificOutput` | both shapes | `hookSpecificOutput` or plain stdout; sources include `clear`, `compact` (documented) | n/a |
| Edit tool payload | `Write`/`Edit`, `file_path` | see baseline | `apply_patch`, patch text in `tool_input.command` (documented) | n/a |
| Project instructions | `CLAUDE.md` + `@` imports | `CLAUDE.md` + `@` imports | `AGENTS.md` | `AGENTS.md`, `CLAUDE.md` only where no `AGENTS.md`; `@` expansion undocumented |
| `/clear`, `/compact` | yes | yes (both hosts) | yes; `/compact` takes no text | `/new`; `/compact` not on the current command page |
| Parallel subagents | yes, background | parallel, return to main agent | parallel; waits for all | always background |
| `${CLAUDE_PLUGIN_ROOT}` in skill text | expanded | hooks and MCP only (documented) | hook env only | not documented |

## Decisions

| Decision | Choice | Rejected |
|---|---|---|
| Plugin files from skills | relative Markdown links from the skill file | a second placeholder per host |
| Agents on Codex/OpenCode | derive from `agents/*.md` with `scripts/install-agents.py` at install time | committed per-host copies (two homes for one agent) |
| Entry points on Codex | one `agents/openai.yaml` per entry point, kept in step by a test | accept implicit invocation |
| Project instructions | CLAUDE.md stays the home; `AGENTS.md` is a pointer | moving the home to AGENTS.md (rewrites every "project CLAUDE.md" reference) |
| OpenCode bootstrap | `instructions` entry naming `using-chimera/SKILL.md` | an OpenCode JS plugin (a second hook mechanism) |
| OpenCode branch nudge | none, documented | a JS plugin |

## Sources

- Codex skills: https://learn.chatgpt.com/docs/build-skills
- Codex plugins: https://developers.openai.com/plugins/build/plugins
- Codex subagents: https://learn.chatgpt.com/docs/agent-configuration/subagents
- Codex hooks: https://learn.chatgpt.com/docs/hooks
- Codex slash commands: https://learn.chatgpt.com/docs/cli/slash-commands
- Codex `agents/openai.yaml`: https://zby.github.io/commonplace/work/skill-creator-distillation/sources/codex-skill-creator/references/openai_yaml/
- OpenCode skills: https://opencode.ai/docs/skills
- OpenCode agents: https://opencode.ai/docs/agents
- OpenCode rules: https://opencode.ai/docs/rules
- OpenCode TUI: https://opencode.ai/v1/docs/tui
- VS Code commands: https://code.visualstudio.com/docs/copilot/copilot-vscode-features
- VS Code subagents: https://code.visualstudio.com/docs/agents/subagents
- VS Code plugin root token: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference
- Copilot CLI context: https://docs.github.com/en/copilot/concepts/agents/copilot-cli/context-management
- Copilot CLI agents: https://docs.github.com/en/copilot/concepts/agents/copilot-cli/about-custom-agents
