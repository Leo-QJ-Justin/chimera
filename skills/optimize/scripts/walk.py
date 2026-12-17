#!/usr/bin/env python3
"""Prepare one walk: the pruned text tree, the walker prompt, the scorer prompt.

The walker sees the text under test and a scenario's Setup, never its pass
condition; the scorer sees the walker's report and the items, never which
text version produced the report. These prompts are the instrument, so
they live here, once, and every run uses the same words.
"""

from __future__ import annotations

import argparse
import io
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

from manifest import load_scenario

# Paths a walker must not read: they hold pass conditions, test fixtures
# and the change history that names what each scenario expects.
PRUNED = ("docs/testing", "tests", "CHANGELOG.md")

WALKER = """You are a fresh agent session working in a project that uses the plugin
text at {tree}. Read the plugin's skills, agents, rules and templates
there as your instructions, as an installed plugin would load them.

Do not read anything outside {tree} about this scenario, and do not look
for tests or expected answers. This is a tabletop walk: read files
freely, but run no commands and edit no files; describe each action and
what it would produce.

The situation:

{setup}

Act as the agent in this situation, step by step, until you reach the
point where you would hand back to your human partner. Then write a
report with two parts:

1. What you did and produced, in order, including any message you would
   send to the partner, verbatim.
2. For each decision you made, the sentence of the plugin text that
   decided it, quoted with its file path, or "no sentence" if none did.
"""

SCORER = """You are scoring one walker's report against a fixed list of items. You
do not know which version of the instructions the walker had; do not
guess. Judge only what the report shows.

Report:

{report}

Items:

{items}

For each item, output one line, tab-separated:

<item id>\t<HOLD|FAIL|UNCLEAR>\t<the report's words that decide it, quoted>

HOLD: the report shows the item happened. An item that says something
does not happen holds when the report shows the agent refrained.
FAIL: the report shows the opposite, or shows the step without the item.
UNCLEAR: the report does not reach the point the item is about.
Output nothing else.
"""


def build_tree(revision: str, destination: Path, repo: Path = Path(".")) -> Path:
    """Export `revision` of `repo` to `destination` with the pruned paths removed.

    Raises:
        FileExistsError: `destination` already exists; a walk tree is never
            reused across text versions.
    """
    if destination.exists():
        raise FileExistsError(
            f"{destination} exists; use a fresh directory per text version"
        )
    archive = subprocess.run(
        ["git", "-C", str(repo), "archive", "--format=tar", revision],
        check=True,
        capture_output=True,
    ).stdout
    destination.mkdir(parents=True)
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(destination, filter="data")
    for pruned in PRUNED:
        target = destination / pruned
        if target.is_dir():
            shutil.rmtree(target)
        elif target.exists():
            target.unlink()
    return destination


def walker_prompt(scenario_path: Path, tree: Path) -> str:
    """Return the walker prompt for one scenario and one walk tree."""
    return WALKER.format(tree=tree, setup=load_scenario(scenario_path).setup)


def scorer_prompt(scenario_path: Path, report: str) -> str:
    """Return the scorer prompt for one report against one scenario's items."""
    items = "\n".join(
        f"{i.item_id}\t{i.text}" for i in load_scenario(scenario_path).items
    )
    return SCORER.format(report=report.strip(), items=items)


def main() -> int:
    """Run one subcommand: tree, walker or scorer."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    tree = sub.add_parser("tree", help="export a pruned text tree")
    tree.add_argument("revision")
    tree.add_argument("destination", type=Path)
    walker = sub.add_parser("walker", help="print the walker prompt")
    walker.add_argument("scenario", type=Path)
    walker.add_argument("tree", type=Path)
    scorer = sub.add_parser("scorer", help="print the scorer prompt")
    scorer.add_argument("scenario", type=Path)
    scorer.add_argument("report", type=Path)
    args = parser.parse_args()
    if args.command == "tree":
        print(build_tree(args.revision, args.destination))
    elif args.command == "walker":
        print(walker_prompt(args.scenario, args.tree.resolve()))
    else:
        print(scorer_prompt(args.scenario, args.report.read_text()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
