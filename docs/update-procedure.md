# Updating an installed chimera

Plugin updates pass through three layers that do NOT sync automatically —
skipping a step can leave a stale version serving for weeks. Run all
steps, in order.

## The three layers

```
GitHub repo  →  marketplace mirror  →  install cache  →  live session
   (push)        (marketplace update)   (plugin update)    (restart)
```

## Procedure

1. **Push** the new version to GitHub (`main` branch), with
   `.claude-plugin/plugin.json` version bumped.
2. **Refresh the marketplace mirror:**
   ```
   /plugin marketplace update chimera
   ```
3. **Update the installed plugin** (rebuilds the install cache):
   ```
   /plugin update chimera@chimera
   ```
   If that fails or seems stale: `/plugin uninstall chimera@chimera` then
   `/plugin install chimera@chimera`.
4. **Restart the session.** Hooks and the injected bootstrap load at
   SessionStart only — a live session keeps running the old version.
5. **Verify:** the version shown by `/plugin` for chimera matches
   `plugin.json`, and a fresh session's context contains the
   `CHIMERA_BOOTSTRAP` block (visible via the SessionStart hook output).

Copied rules do not follow the plugin: after an update, re-copy or diff
each project's `.claude/rules/chimera/` against `<plugin>/rules/`.

## Local development installs

For testing unreleased changes, add the local repo as a marketplace:
`/plugin marketplace add ~/dev/chimera` — then install from it. Remember
the same cache/restart rules apply.

## GitHub Copilot hosts

Both read the same repository and the same version fields.

- **VS Code Copilot Chat.** Bump `version` in both manifests before
  pushing, then run "Extensions: Check for Extension Updates" from the
  Command Palette. Plugins installed from a local `file:///` source
  re-read the directory on reload. Hooks load per session, so start a
  new chat after updating.
- **Copilot CLI.** `copilot plugin update chimera`, then a new session.
  VS Code discovers CLI-installed plugins from
  `~/.copilot/installed-plugins/` without a second install.

## Codex

`codex plugin marketplace upgrade chimera`, update the plugin from
`/plugins`, then a new session. Rerun
`scripts/install-agents.py codex` from the new version's directory: the
agents in `~/.codex/agents/` are derived copies and do not update with
the plugin. Changed hooks need trusting again in `/hooks`.

## OpenCode

`git -C ~/.local/share/chimera pull` (or wherever the clone lives), rerun
`scripts/install-agents.py opencode`, then a new session. Skills and the
bootstrap are read from the clone, so they need no other step.
