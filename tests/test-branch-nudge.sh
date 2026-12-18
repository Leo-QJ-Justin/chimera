#!/usr/bin/env bash
# tests/test-branch-nudge.sh — behavior matrix for the warn-only branch nudge.
# Payloads cover four hosts: Claude Code (snake_case keys, matcher-filtered),
# VS Code Copilot (camelCase keys, no matcher, so tool_name must filter),
# Copilot CLI (Claude tool names in tool_name), and Codex (apply_patch, the
# patch text in tool_input.command, paths relative to cwd).
set -u
HOOK="$(cd "$(dirname "$0")/.." && pwd)/hooks/branch-nudge.py"
PASS=0; FAIL=0
run() { # name, want_warn(0|1), payload, extra_env
  local name="$1" want_warn="$2" payload="$3" env_extra="${4:-}"
  local out rc
  out=$(echo "$payload" | env $env_extra python3 "$HOOK" 2>&1); rc=$?
  if [ $rc -ne 0 ]; then echo "FAIL $name (exit $rc)"; FAIL=$((FAIL+1)); return; fi
  if [ "$want_warn" = 1 ] && ! echo "$out" | grep -q "start-task"; then
    echo "FAIL $name (no warning)"; FAIL=$((FAIL+1)); return; fi
  if [ "$want_warn" = 0 ] && [ -n "$out" ]; then
    echo "FAIL $name (unexpected output: $out)"; FAIL=$((FAIL+1)); return; fi
  echo "PASS $name"; PASS=$((PASS+1))
}
t() { # name, want_warn, file, extra_env — Claude Code shape, no tool_name
  run "$1" "$2" "{\"tool_input\":{\"file_path\":\"$3\"}}" "${4:-}"
}
# fixture repos
T=$(mktemp -d); git -C "$T" init -qb main; touch "$T/app.py" "$T/notes.md"
mkdir -p "$T/docs"; touch "$T/docs/x.rst"
B=$(mktemp -d); git -C "$B" init -qb main; git -C "$B" checkout -qb feat/x; touch "$B/app.py"
N=$(mktemp -d); touch "$N/app.py"
t "source-on-main-warns"      1 "$T/app.py"
t "md-on-main-silent"         0 "$T/notes.md"
t "docs-dir-on-main-silent"   0 "$T/docs/x.rst"
t "feature-branch-silent"     0 "$B/app.py"
t "non-git-silent"            0 "$N/app.py"
t "env-silences"              0 "$T/app.py" "CHIMERA_SILENCE_NUDGE=1"
run "notebook-on-main-warns"  1 "{\"tool_input\":{\"notebook_path\":\"$T/eda.ipynb\"}}"
# Claude / Copilot CLI: Claude tool names in tool_name
run "claude-write-warns"      1 "{\"tool_name\":\"Write\",\"tool_input\":{\"file_path\":\"$T/app.py\"}}"
run "claude-read-silent"      0 "{\"tool_name\":\"Read\",\"tool_input\":{\"file_path\":\"$T/app.py\"}}"
# VS Code: camelCase keys, a files array, and non-edit tools that carry paths
run "vscode-filepath-warns"   1 "{\"tool_name\":\"createFile\",\"tool_input\":{\"filePath\":\"$T/app.py\"}}"
run "vscode-files-array-warns" 1 "{\"tool_name\":\"editFiles\",\"tool_input\":{\"files\":[\"$T/notes.md\",\"$T/app.py\"]}}"
run "vscode-read-silent"      0 "{\"tool_name\":\"readFile\",\"tool_input\":{\"filePath\":\"$T/app.py\"}}"
run "vscode-terminal-silent"  0 "{\"tool_name\":\"runInTerminal\",\"tool_input\":{\"command\":\"ls\"}}"
# Codex: apply_patch with file headers; relative paths resolve against cwd
P='*** Begin Patch\n*** Update File: app.py\n@@\n-a\n+b\n*** End Patch'
run "codex-patch-warns"       1 "{\"tool_name\":\"apply_patch\",\"cwd\":\"$T\",\"tool_input\":{\"command\":\"$P\"}}"
P='*** Begin Patch\n*** Add File: notes.md\n+x\n*** End Patch'
run "codex-patch-md-silent"   0 "{\"tool_name\":\"apply_patch\",\"cwd\":\"$T\",\"tool_input\":{\"command\":\"$P\"}}"
P='*** Begin Patch\n*** Update File: app.py\n*** End Patch'
run "codex-patch-branch-silent" 0 "{\"tool_name\":\"apply_patch\",\"cwd\":\"$B\",\"tool_input\":{\"command\":\"$P\"}}"
# stdout carries a systemMessage JSON when warning, nothing when silent
out=$(echo "{\"tool_input\":{\"file_path\":\"$T/app.py\"}}" | python3 "$HOOK" 2>/dev/null)
if echo "$out" | python3 -c 'import json,sys; j=json.load(sys.stdin); assert "start-task" in j["systemMessage"]' 2>/dev/null; then
  echo "PASS systemmessage-json"; PASS=$((PASS+1))
else
  echo "FAIL systemmessage-json (stdout: $out)"; FAIL=$((FAIL+1)); fi
rm -rf "$T" "$B" "$N"
echo "== $PASS passed, $FAIL failed"; [ $FAIL -eq 0 ]
