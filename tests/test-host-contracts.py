#!/usr/bin/env python3
"""Checks that keep chimera loadable on every supported host.

Covers what a host other than Claude Code reads differently: Codex's
per-skill invocation policy, skill text that names a Claude-only path
placeholder, relative links that must resolve from the skill file, and the
agent files scripts/install-agents.py derives for Codex and OpenCode.
"""

import importlib.util
import json
import pathlib
import re
import sys

import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
failures = []


def check(ok: bool, message: str) -> None:
    print(("PASS " if ok else "FAIL ") + message)
    if not ok:
        failures.append(message)


# Codex ignores disable-model-invocation; agents/openai.yaml carries the same
# policy for it. One file per entry point, and none elsewhere.
for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
    entry = "\ndisable-model-invocation: true\n" in skill.read_text()
    policy = skill.parent / "agents" / "openai.yaml"
    has_policy = policy.exists() and (
        "allow_implicit_invocation: false" in policy.read_text()
    )
    check(entry == has_policy, f"codex policy matches frontmatter: {skill.parent.name}")

# ${CLAUDE_PLUGIN_ROOT} is expanded in skill text by Claude Code only; the
# Copilot hosts, Codex and OpenCode expand it in hook commands at most.
for folder in ("skills", "agents", "templates"):
    hits = [
        str(p.relative_to(ROOT))
        for p in (ROOT / folder).rglob("*.md")
        if "CLAUDE_PLUGIN_ROOT" in p.read_text()
    ]
    check(not hits, f"no plugin-root placeholder in {folder}/ {hits or ''}")

# A relative link is how a skill reaches plugin files on every host, so each
# one must resolve from the file that holds it.
broken = []
for md in (ROOT / "skills").rglob("*.md"):
    # Fenced blocks hold templates for other files; their links are not ours.
    prose = re.sub(r"```.*?```", "", md.read_text(), flags=re.DOTALL)
    for target in LINK.findall(prose):
        if "://" in target or target in ("link", "url"):
            continue
        if not (md.parent / target).exists():
            broken.append(f"{md.relative_to(ROOT)} -> {target}")
check(not broken, f"relative links in skills resolve {broken or ''}")

# Derived agent files parse in each host's format and keep the source text.
spec = importlib.util.spec_from_file_location(
    "install_agents", ROOT / "scripts" / "install-agents.py"
)
install_agents = importlib.util.module_from_spec(spec)
spec.loader.exec_module(install_agents)
for source in sorted((ROOT / "agents").glob("*.md")):
    fields, body = install_agents.parse_agent(source.read_text())
    codex = tomllib.loads(install_agents.to_codex(fields, body))
    check(
        codex["name"] == fields["name"]
        and codex["description"] == fields["description"]
        and codex["developer_instructions"] == body,
        f"codex agent round-trips: {source.stem}",
    )
    opencode = install_agents.to_opencode(fields, body)
    head, _, rest = opencode[4:].partition("\n---\n\n")
    description = json.loads(head.splitlines()[0].removeprefix("description: "))
    check(
        description == fields["description"]
        and "mode: subagent" in head
        and rest == body,
        f"opencode agent round-trips: {source.stem}",
    )

print(f"== {len(failures)} failed")
sys.exit(1 if failures else 0)
