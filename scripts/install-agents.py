#!/usr/bin/env python3
"""Install chimera's agents on a host that does not load a plugin's agents/.

Claude Code and GitHub Copilot read ``agents/*.md`` from the installed plugin.
Codex reads TOML agents from ``.codex/agents/`` and OpenCode reads Markdown
agents with ``mode: subagent`` from ``.opencode/agents/``; neither loads them
from a plugin. ``agents/*.md`` stays the one source: this script derives each
host's file from it, so rerun it after updating chimera.

The ``tools`` and ``model`` lines are not carried over. Codex sets tool access
by sandbox policy and OpenCode by permission rules, so a read-only agent such
as code-reviewer relies on its instructions there, not on a tool list.
"""

import argparse
import json
import pathlib
import sys

AGENTS_DIR = pathlib.Path(__file__).resolve().parent.parent / "agents"
TARGETS = {
    "codex": (pathlib.Path("~/.codex/agents"), pathlib.Path(".codex/agents")),
    "opencode": (
        pathlib.Path("~/.config/opencode/agents"),
        pathlib.Path(".opencode/agents"),
    ),
}


def parse_agent(text: str) -> tuple[dict, str]:
    """Split an agent file into its frontmatter fields and its body.

    Raises:
        ValueError: The file has no frontmatter, or no name or description.
    """
    if not text.startswith("---\n"):
        raise ValueError("agent file has no frontmatter")
    head, _, body = text[4:].partition("\n---\n")
    fields = {}
    for line in head.splitlines():
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip()
    for required in ("name", "description"):
        if not fields.get(required):
            raise ValueError(f"agent file has no {required}")
    return fields, body.lstrip("\n")


def to_codex(fields: dict, body: str) -> str:
    """Render a Codex agent TOML file.

    JSON string escapes are valid TOML basic-string escapes, so json.dumps
    gives a correct TOML string for any body.
    """
    return (
        f"name = {json.dumps(fields['name'])}\n"
        f"description = {json.dumps(fields['description'])}\n"
        f"developer_instructions = {json.dumps(body, ensure_ascii=False)}\n"
    )


def to_opencode(fields: dict, body: str) -> str:
    """Render an OpenCode subagent Markdown file (JSON strings are valid YAML)."""
    return (
        "---\n"
        f"description: {json.dumps(fields['description'])}\n"
        "mode: subagent\n"
        "---\n\n"
        f"{body}"
    )


RENDERERS = {"codex": (to_codex, ".toml"), "opencode": (to_opencode, ".md")}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("host", choices=sorted(RENDERERS))
    parser.add_argument(
        "--project",
        action="store_true",
        help="write into the current project instead of the user directory",
    )
    args = parser.parse_args()
    user_dir, project_dir = TARGETS[args.host]
    target = (project_dir if args.project else user_dir).expanduser()
    target.mkdir(parents=True, exist_ok=True)
    render, suffix = RENDERERS[args.host]
    for source in sorted(AGENTS_DIR.glob("*.md")):
        fields, body = parse_agent(source.read_text())
        out = target / f"{fields['name']}{suffix}"
        out.write_text(render(fields, body))
        print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
