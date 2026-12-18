#!/usr/bin/env python3
"""Warn-only nudge: editing source files on main/master suggests /start-task.

Never blocks (always exit 0). Git context is resolved from the edited file's
directory, not the CWD. Four hosts send PreToolUse payloads: Claude Code and
Copilot CLI use snake_case keys and Claude tool names, and their matcher
already limits the hook to edit tools; VS Code uses camelCase keys, its own
tool names, and ignores matchers, so this script filters on tool_name itself;
Codex sends apply_patch with the patch text in tool_input.command, so the
paths come from its file headers.
"""
import json
import os
import subprocess
import sys

DOC_BASENAMES = ("CHANGELOG", "README", "LICENSE")
DOC_EXACT = (".gitignore", ".gitattributes", ".editorconfig")

# Claude names first (Claude Code; Copilot CLI maps its tools to these), then
# the VS Code names as documented, then Copilot CLI runtime names. An unknown
# tool_name is treated as a non-edit: a silent nudge costs less than one that
# fires on every read.
EDIT_TOOLS = frozenset({
    "Write", "Edit", "MultiEdit", "NotebookEdit",
    "editFiles", "createFile", "create_file", "replace_string_in_file",
    "insert_edit_into_file", "multi_replace_string_in_file", "apply_patch",
    "create", "edit", "str_replace_editor",
})
PATH_KEYS = ("file_path", "notebook_path", "filePath", "path")
PATCH_HEADERS = ("*** Add File: ", "*** Update File: ", "*** Move to: ")


def is_doc(path: str) -> bool:
    base = os.path.basename(path)
    return (
        path.endswith(".md")
        or "/docs/" in path.replace(os.sep, "/")
        or base in DOC_EXACT
        or any(base.startswith(p) for p in DOC_BASENAMES)
    )


def edited_paths(payload: dict) -> list:
    """Return the candidate paths from a payload, in any host's key shape."""
    ti = payload.get("tool_input") or {}
    paths = [ti.get(k) for k in PATH_KEYS if ti.get(k)]
    files = ti.get("files")
    if isinstance(files, list):
        paths.extend(f for f in files if isinstance(f, str))
    patch = ti.get("command")
    if isinstance(patch, str) and "*** Begin Patch" in patch:
        for line in patch.splitlines():
            for header in PATCH_HEADERS:
                if line.startswith(header):
                    paths.append(line[len(header):].strip())
    cwd = payload.get("cwd")
    if isinstance(cwd, str) and cwd:
        paths = [p if os.path.isabs(p) else os.path.join(cwd, p) for p in paths]
    return paths


def current_branch(workdir: str) -> str:
    """Return the branch name, or an empty string outside a git repo."""
    for cmd in (["rev-parse", "--abbrev-ref", "HEAD"],
                ["symbolic-ref", "--short", "HEAD"]):  # fallback: unborn branch (fresh repo)
        try:
            r = subprocess.run(
                ["git", "-C", workdir] + cmd,
                capture_output=True, text=True, timeout=5,
            )
        except Exception:
            return ""
        if r.returncode == 0:
            return r.stdout.strip()
    return ""


def main() -> int:
    if os.environ.get("CHIMERA_SILENCE_NUDGE") == "1":
        return 0
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0
    tool = payload.get("tool_name")
    if tool and tool not in EDIT_TOOLS:
        return 0
    paths = [p for p in edited_paths(payload) if not is_doc(p)]
    if not paths:
        return 0
    workdir = os.path.dirname(os.path.abspath(paths[0])) or "."
    if not os.path.isdir(workdir):
        workdir = os.getcwd()
    branch = current_branch(workdir)
    if branch in ("main", "master"):
        message = (
            "chimera: editing source on {} - for task work, /start-task will "
            "branch first. (CHIMERA_SILENCE_NUDGE=1 to mute)".format(branch)
        )
        # stderr for Claude Code's transcript; systemMessage is the documented
        # user-visible channel on VS Code and is also honored by Claude Code.
        print(message, file=sys.stderr)
        print(json.dumps({"systemMessage": message}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
