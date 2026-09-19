# GitHub Copilot compatibility study

> Research artifact for chimera. Written 2026-09-19. Sources: a
> mechanism inventory of this repo at v1.10.0, GitHub's Copilot CLI
> documentation (plugin reference, hooks reference, skills, custom
> agents, custom instructions, marketplace), the `github/copilot-cli`
> changelog through 1.0.86 (2026-09-17), and three third-party
> portability write-ups. Every claim carries one of three labels:
> **documented** (GitHub docs or changelog), **reported** (a third
> party says it works; not verified here), **untested** (nobody has
> said either way). Copilot CLI is not installed on this machine, so
> nothing below was executed.

## 1. Which Copilot

"GitHub Copilot" is four surfaces with different customization models:

| Surface | Loads plugins | Accepts the Claude plugin layout | Reads skills from | Hooks from | Agents from |
|---|---|---|---|---|---|
| VS Code (Copilot Chat, agent mode) | yes: marketplace setting, Git URL, or auto-discovered from the CLI | **documented**, `.claude-plugin/plugin.json` is a detected format | `.github/skills`, `.claude/skills`, `.agents/skills`, `~/.claude/skills`, plugin `skills/` | `.github/hooks/*.json`, `.claude/settings.json`, plugin `hooks/hooks.json` | `.github/agents/`, `.claude/agents/`, `~/.claude/agents/`, plugin agents |
| Copilot CLI | yes (`copilot plugin install`) | **documented** (legacy manifest path) | same project dirs, plugin `skills/` | `.github/hooks/*.json`, `~/.copilot/hooks/`, plugin `hooks.json` | `.github/agents/`, `~/.copilot/agents/`, plugin agents |
| GitHub Copilot app | yes (Customize > Plugins) | untested | plugin `skills/` | plugin hooks | plugin agents |
| Cloud coding agent | listed as a plugin consumer in GitHub's concept page | untested | `.github/skills` on default branch | `.github/hooks/` on default branch | `.github/agents/` |
| Code review | no | n/a | `.github/skills` | no | no |

Agent Plugins 1.0 went generally available on 2026-08-12 "in VS Code,
Copilot CLI, the GitHub Copilot SDK, and the GitHub Copilot app"
(**documented**, GitHub changelog). An earlier draft of this note said
VS Code could not install plugins; that was wrong, and came from a
third-party post that predates the VS Code release. VS Code is the
surface this study now centers on, with the CLI as the second target
because the two share the plugin store at `~/.copilot/installed-plugins/`.

## 2. Mechanism inventory: what chimera depends on today

| # | Mechanism | Where | Claude-specific detail |
|---|---|---|---|
| M1 | Plugin manifest | `.claude-plugin/plugin.json`, `marketplace.json` | Claude schema; no `skills`/`hooks` path fields |
| M2 | 12 skills | `skills/*/SKILL.md` + supporting `.md` files | Invoked by name through the Skill tool; namespaced `chimera:<name>` |
| M3 | 4 commands | `commands/*.md` | `$ARGUMENTS`, `argument-hint` frontmatter, invoked as `/start-task` etc. |
| M4 | 3 agents | `agents/*.md` | `tools: Read, Grep, Glob, Bash`, `model: inherit`; dispatched as subagents from skills |
| M5 | SessionStart hook | `hooks/hooks.json`, `hooks/session-start` | `matcher: startup\|clear\|compact`; output wrapped in `hookSpecificOutput`; `${CLAUDE_PLUGIN_ROOT}` |
| M6 | PreToolUse hook | `hooks/branch-nudge.py` | `matcher: Write\|Edit\|NotebookEdit`; reads `tool_input.file_path` / `notebook_path`; warns on stderr, exit 0 |
| M7 | Project template | `templates/CLAUDE.project.md` | `@.claude/rules/chimera/...` imports |
| M8 | Rules pack | `rules/common`, `rules/python` | `paths:` frontmatter on the Python file; copied to `.claude/rules/chimera/` |
| M9 | Prose references | every skill and command | "use the Skill tool", "dispatch `code-reviewer`", `chimera:<skill>` names, `/start-task` |
| M10 | Tests | `tests/` | `check-skill-budgets.py`; shell tests feed Claude-shaped hook payloads |

## 3a. VS Code surface, mechanism by mechanism

Everything here is **documented** in `microsoft/vscode-docs`
(`docs/agent-customization/{agent-plugins,hooks,custom-agents,
agent-skills,custom-instructions}.md` and
`docs/agents/reference/hooks-reference.md`, approved 2026-09-16) unless
labelled otherwise.

### M1 Manifest — compatible as is

- Format detection: root `plugin.json` with `$schema` is Agent Plugins
  1.0; bare `plugin.json` is Copilot format; `.claude-plugin/plugin.json`
  is Claude format; `.plugin/plugin.json` is legacy. "Plugins that don't
  declare the Agent Plugins schema continue to use their existing
  format-specific discovery rules."
- Install: add `Leo-QJ-Justin/chimera` to the `chat.plugins.marketplaces`
  setting, or run "Chat: Install Plugin From Source" with the Git URL,
  or install with the CLI and let VS Code pick it up from
  `~/.copilot/installed-plugins/`.
- `${CLAUDE_PLUGIN_ROOT}` is expanded in hook commands and MCP fields
  for Claude-format plugins, and exported as an environment variable to
  the hook process.

### M2 Skills — compatible as is; plugin skills are namespaced

- Skills from a plugin get the plugin name as a prefix automatically:
  `/chimera:designing-tasks`. That is the same spelling Claude Code
  uses, so the `chimera:` names in chimera's prose are correct on VS
  Code and only wrong on the CLI, where skill names are bare.
- `name` must match the directory, be plain kebab-case, and stay under
  64 characters; `description` under 1024. Chimera's skills comply.
- `argument-hint`, `user-invocable` and `disable-model-invocation` are
  supported. Trailing text after `/skill-name` is appended to the
  prompt; there is no `$ARGUMENTS` substitution.
- Supporting files load on demand "only when it references them", by
  Markdown link or `#file:` syntax. Chimera's playbooks and
  `writing-good-tests.md` are referenced by relative path in prose;
  whether a bare path without a Markdown link triggers the load is
  **untested**. Wrapping each reference in a link is cheap insurance.

### M3 Commands — same gap, same answer

- Plugin slash commands in the 1.0 format come from the
  `com.github.copilot` namespace only. For a Claude-format plugin the
  doc defers to "format-specific discovery rules" and does not say
  whether `commands/*.md` is one of them. **Untested**, and the
  command-to-skill move in section 3b makes the question moot: a skill
  with `disable-model-invocation: true` appears in the `/` menu and
  nowhere else, which is exactly what a command is.

### M4 Agents — compatible as is, best of the three surfaces

- "Agent files in the `.claude/agents` folder use plain `.md` files"
  with `name`, `description`, `tools` as a comma-separated string
  (the doc's own example is `"Read, Grep, Glob, Bash"`) and
  `disallowedTools`. "VS Code maps Claude-specific tool names to the
  corresponding VS Code tools." Chimera's three agent files need no
  edit for VS Code.
- Whether a Claude-format *plugin* exposes its `agents/` directory the
  same way as a workspace `.claude/agents` folder is **untested**; the
  doc's "format-specific discovery rules" implies yes.
- Subagent dispatch is by prompt: "Run the code-reviewer agent as a
  subagent ..."; names are case-sensitive. Chimera's finishing-a-branch
  already words the dispatch that way.
- `model: inherit` is **untested**; an unknown model string is likely
  ignored in favor of the picker, which is the intended behavior anyway.

### M5 SessionStart hook — compatible as is

- Claude-format plugin hooks are read from `hooks/hooks.json`. Events
  are PascalCase. SessionStart output is
  `{"hookSpecificOutput": {"hookEventName": "SessionStart",
  "additionalContext": ...}}`, byte for byte the shape
  `hooks/session-start` emits today.
- `source` is "currently always `new`". The `startup|clear|compact`
  matcher is "parsed but not applied", so the bootstrap injects once per
  session and never on compaction, which VS Code exposes as its own
  `PreCompact` event instead.

### M6 PreToolUse hook — fires on every tool; script must self-filter

- "Currently, VS Code ignores matcher values, so hooks run on all tool
  invocations regardless of the matcher." `branch-nudge.py` therefore
  runs before every Read, search and terminal call, not only edits.
  Today it exits silently when no path is found, so the cost is one
  Python start per tool call, not wrong output.
- Tool names differ and the doc is not self-consistent: the reference
  shows `editFiles` with `tool_input.files[]`, the FAQ names
  `create_file` and `replace_string_in_file`, and the examples use
  `createFile` and `tool_input.path`. Property names are camelCase
  (`filePath`). The script needs to read `filePath`, `path` and
  `files[]` as well as `file_path`, and the real names need one look at
  the agent debug log. **Untested** until then.
- Output beats stderr here: `{"systemMessage": "..."}` on exit 0 is
  "a warning message displayed to the user", and a non-zero, non-2 exit
  shows the stderr as a non-blocking warning. Either gives the nudge a
  documented display path that Claude Code's stderr-on-exit-0 does not
  guarantee on this host.

### M7, M8 Template and rules — compatible, and `paths:` is honored

- `CLAUDE.md` at the workspace root is applied as always-on
  instructions (`chat.useClaudeMdFile`). Whether VS Code expands `@`
  imports inside it is **not documented**; the instructions doc only
  mentions Markdown links and `#file:`.
- It does not matter: `.claude/rules` is a listed instructions folder,
  "searched recursively", and "for `.claude/rules` instructions files,
  VS Code uses a `paths` property instead of `applyTo`". So
  `.claude/rules/chimera/python/coding-style.md` loads on its own and
  scopes to `**/*.py` as written. VS Code honors the rules pack more
  faithfully than the CLI does.

### M9, M10 — as in section 3b, with one difference

The `chimera:` prefix is right for VS Code and Claude Code and wrong
only for the CLI. Prose that says "the designing-tasks skill" reads
correctly on all three.

## 3b. Copilot CLI surface, mechanism by mechanism

### M1 Manifest — compatible as is

- **Documented.** Legacy manifests are read from `.plugin/plugin.json`,
  `plugin.json`, `.github/plugin/plugin.json`, or
  `.claude-plugin/plugin.json`, in that order. A manifest without the
  Agent Plugins 1.0 `$schema` "uses the legacy format and loads as
  before". `marketplace.json` is read from `.github/plugin/` or
  `.claude-plugin/`. Install is
  `copilot plugin marketplace add Leo-QJ-Justin/chimera` then
  `copilot plugin install`.
- **Documented.** `${CLAUDE_PLUGIN_ROOT}` is accepted as an alias of
  `${PLUGIN_ROOT}` in hook and MCP commands.
- **Reported.** "Copilot CLI reads `.claude-plugin/plugin.json` natively.
  Most Claude Code plugins work with zero changes."
- Do not adopt the Agent Plugins 1.0 schema: it moves hooks, agents and
  commands under `com.github.copilot/`, which Claude Code does not read.
  That would be a second layout for one job.

### M2 Skills — compatible as is, one wording change

- **Documented.** Same `SKILL.md` format, same `name` + `description`
  frontmatter, supporting files "automatically discovered". Explicit
  invocation is `/skill-name`, optionally with trailing text.
  `argument-hint` on skills shipped in 1.0.64. `allowed-tools` and
  `license` are accepted.
- **Documented.** Skills are "deduplicated by their `name` field", so
  bare names must be unique across installed plugins. Chimera's names are
  distinctive enough.
- Gap: Copilot has no "Skill tool". Prose that says "use the Skill tool"
  or writes `chimera:designing-tasks` names a Claude mechanism. The
  neutral form, "invoke the designing-tasks skill", works on both.
  In Copilot the skill is `/designing-tasks`; in Claude Code it is
  `/chimera:designing-tasks`.

### M3 Commands — the one hard gap

- **Documented.** Copilot CLI has no markdown slash-command loader.
  Issues #618 and #1113 on `github/copilot-cli` ask for one; #1113 is
  closed as a duplicate of #618, which remains open. The only "custom
  slash command" mechanism is the SDK `slashCommands` hook in an
  extension (`.github/extensions/*.mjs`), which is code, not markdown.
- **Reported.** The community answer is to migrate commands into
  user-invocable skills: a skill with `user-invocable: true` and
  `argument-hint` "fires as `/SKILL-NAME` natively in both Claude Code
  and Copilot CLI". Claude Code supports `user-invocable`,
  `disable-model-invocation`, `argument-hint` and `$ARGUMENTS` on skills.
- **Untested.** Whether Copilot substitutes `$ARGUMENTS` inside a skill
  body, or only appends the trailing text to the prompt. The four
  chimera commands use `$ARGUMENTS` in two places each at most, so a
  body that says "the text after the command is the input" works either
  way.
- Consequence: the four commands become four skills
  (`skills/start-task/SKILL.md` and siblings) with
  `disable-model-invocation: true` so the model never auto-loads a
  20-line command as if it were guidance. `commands/` is deleted, not
  mirrored. Two homes for one command would violate the one-mechanism
  rule this repo ships.

### M4 Agents — compatible with three frontmatter adjustments

- **Documented.** Agents are `.agent.md` in `.github/agents/`,
  `~/.copilot/agents/`, or a plugin's agents directory. Tools aliases:
  `read`, `edit`, `search` (grep and glob), `execute` (also `shell`,
  `Bash`), `agent`. `model` accepts a list tried in order (1.0.83).
  Relative links resolve from the agent file (1.0.73). Custom agents run
  "using a subagent". Since 1.0.86 an agent gets `CLAUDE.md` and
  repository instructions only with `include-custom-instructions: true`.
- **Reported.** Plain `.md` agent files in the Claude plugin layout
  install "without issues"; unknown frontmatter such as `model`, `color`,
  `permissionMode` is "silently ignored".
- **Untested.** Capitalized `Read, Grep, Glob` in `tools`. Only `Bash`
  is a documented alias. `model: inherit`.
- Consequence: `code-reviewer` needs `include-custom-instructions: true`
  because its rubric reads the project `CLAUDE.md` and `.claude/rules/`.
  All three agents may need the alias forms of their tools, which is one
  frontmatter line each. Whether Claude Code accepts lowercase aliases
  is the mirror-image untested item; a live test on both sides decides
  which spelling wins, or whether the file lists both.

### M5 SessionStart hook — same event, two output shapes

- **Documented.** `hooks.json` needs `"version": 1`. Events accept
  camelCase (`sessionStart`) or PascalCase (`SessionStart`, "as used in
  Claude Code plugins", with snake_case payload fields). Output for
  sessionStart is flat `{ "additionalContext": "..." }`. The
  `hookSpecificOutput` envelope is not mentioned anywhere in the
  reference. `sessionStart` has no `matcher`; its `source` is
  `startup | resume | new`, so there is no `clear` or `compact` event.
- Consequence: the script emits one JSON object carrying both shapes,
  `hookSpecificOutput.additionalContext` for Claude and top-level
  `additionalContext` for Copilot. Both readers ignore keys they do not
  know. **Untested** on both sides. The `matcher` line is either ignored
  by Copilot or breaks loading; the live test decides whether it stays.
- The bootstrap text itself changes only where it says "use the Skill
  tool" (M2).

### M6 PreToolUse hook — same event, payload check needed

- **Documented.** Claude-format `preToolUse` hooks "fire correctly" with
  Claude matchers such as `Bash`, `Read`, `*` (1.0.76), and the payload
  carries the Claude tool name in `tool_name`. Mapping: `create` → Write,
  `edit` / `str_replace_editor` / `apply_patch` → Edit, `view` → Read,
  `bash` / `powershell` → Bash. `NotebookEdit` has no mapping. Output for
  a decision is `{ "permissionDecision": "allow|deny|ask" }`; for exit
  code 2 "stderr is surfaced to the user but the run continues".
- **Untested.** The key names inside `tool_input` for the edit tools.
  `branch-nudge.py` reads `file_path` or `notebook_path`; Copilot's
  `create` and `edit` may name the path differently. Also untested:
  whether stderr on exit 0 reaches the user at all. If not, the nudge
  is silent on Copilot, which is a degradation, not a break.

### M7, M8 Template and rules — compatible, one no-op

- **Documented.** Copilot CLI reads `CLAUDE.md` and `.claude/CLAUDE.md`
  and expands `@relative/path` imports in `CLAUDE.md` and `AGENTS.md`.
  So `/new-project`'s copied rules load in Copilot through the same
  imports. `.instructions.md` files are the Copilot analogue of
  path-scoped rules, keyed by `applyTo:`; `@` imports are not expanded
  inside them.
- Consequence: the `paths:` frontmatter on `rules/python/coding-style.md`
  is inert in Copilot; the Python rules load for every project that
  imports them. That is the same behavior Claude Code has today when a
  rules file is reached by `@` import rather than by `.claude/rules/`
  auto-discovery, so nothing changes. No second copy under
  `.github/instructions/` is warranted.

### M9 Prose — a grep-and-rewrite pass

Occurrences to neutralize, from the scan:

| Phrase | Count | Replacement |
|---|---|---|
| `chimera:<skill>` | ~30 across skills, commands, agents | bare skill name in prose; the routing table lists the bare name |
| "Skill tool" | 1 (bootstrap in `hooks/session-start`) | "load the skill by name" |
| `${CLAUDE_PLUGIN_ROOT}` in copy instructions | `rules/README.md`, `README.md`, `commands/new-project.md` | keep; Copilot aliases it |
| `/start-task`, `/design-project`, `/new-project`, `/retrospect` | many | unchanged once the commands are skills |

"Dispatch `code-reviewer`" needs no change: both tools run a named
custom agent as a subagent.

### M10 Tests

- `check-skill-budgets.py` gains four skills. Their ceilings are set
  from the existing command word counts; `design-project` is the largest
  file in the repo at 15 KB and stays a conditional load.
- `test-session-start.sh` asserts on both output shapes.
- `test-branch-nudge.sh` gains a Copilot-shaped payload once the live
  test records one.

## 4. Options

**A. One repo, one layout, three hosts (recommended).** Keep the Claude
plugin layout because VS Code and the CLI both detect it. Make five
edits: commands to user-invocable skills with
`disable-model-invocation: true`; `include-custom-instructions: true`
and, if the live test demands it, alias tool names on the agents;
SessionStart output carrying both the envelope and the flat key;
`branch-nudge.py` reading camelCase path keys and returning
`systemMessage`; tool-neutral prose. VS Code needs the fewest of these
(the hook envelope, agent tools and rules pack already match); the CLI
needs all of them. Cost: one build-mode task; the command-to-skill move
touches the process map (every `/command` keeps its name, so the map's
text is unchanged, but the mechanism note changes).

**B. Generated Copilot layout.** A build step that writes
`com.github.copilot/` or `.github/` mirrors. Rejected: a second home for
every artifact, and the rules pack already shows that copies drift.

**C. Copilot-only fork.** Rejected for the same reason at larger scale.

## 5. What the live test must answer

The items below are the only unknowns that change the design. This
session runs inside VS Code, so the VS Code items need only Copilot
Chat enabled there; the CLI needs `npm install -g @github/copilot`. A local
install is "Chat: Install Plugin From Source" with `file:///` pointing
at this repo, or a `file:///` marketplace entry.

VS Code:
1. Does a Claude-format plugin expose `agents/*.md` and does
   `/chimera:start-task foo` appear in the `/` menu from a plugin skill
   with `disable-model-invocation: true`?
2. Which `tool_name` and `tool_input` keys arrive at PreToolUse for a
   file create and a file edit? One look at the agent debug log.
3. Does `CLAUDE.md` `@` import expansion happen? Only matters for
   projects that keep rules outside `.claude/rules`.

Copilot CLI:
4. Does `/start-task foo` see `foo` as `$ARGUMENTS`, or as trailing
   prompt text?
5. Which `tools` spelling does the CLI accept on the agent files: the
   Claude names, the aliases, or both listed?
6. Does the dual-shape SessionStart JSON inject the bootstrap, and does
   the `matcher` line survive the loader?
7. What does the CLI put under `tool_input` for `create` and `edit`,
   and is exit-0 stderr shown?

Each answer is one line in a Preconditions section of the plan for the
build task. Nothing else in this study is blocked on them.

## 6. Sources

VS Code (source files in `microsoft/vscode-docs`, `main`, approved
2026-09-16):
- https://code.visualstudio.com/docs/agent-customization/agent-plugins
- https://code.visualstudio.com/docs/agent-customization/hooks
- https://code.visualstudio.com/docs/agents/reference/hooks-reference
- https://code.visualstudio.com/docs/agent-customization/custom-agents
- https://code.visualstudio.com/docs/agent-customization/agent-skills
- https://code.visualstudio.com/docs/agent-customization/custom-instructions
- https://code.visualstudio.com/docs/agents/run/subagents
- https://github.blog/changelog/2026-08-12-agent-plugins-1-0-in-vs-code-copilot-cli-and-the-copilot-app/

Copilot CLI and GitHub-wide:
- https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference
- https://docs.github.com/en/copilot/reference/hooks-reference
- https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills
- https://docs.github.com/en/copilot/concepts/agents/about-agent-skills
- https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-custom-agents-for-cli
- https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-custom-agents
- https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions
- https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-marketplace
- https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference
- https://github.com/github/copilot-cli/blob/main/changelog.md
- https://github.com/github/copilot-cli/issues/618 and /issues/1113
- https://github.com/github/copilot-cli-for-beginners/blob/main/04-agents-custom-instructions/README.md
- Reported: https://cora7.com/blog/copilot-cli-plugin-portability/ ,
  https://www.allaboutken.com/posts/20260408-mini-guide-claude-copilot-skills/ ,
  https://github.com/rjmurillo/ai-agents/issues/2139
