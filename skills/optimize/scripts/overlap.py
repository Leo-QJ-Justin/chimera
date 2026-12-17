#!/usr/bin/env python3
"""Flag text a run added that copies a scenario's setup.

An optimizer that sees scenarios can teach to them: a skill gains a
sentence about the exact case a scenario stages. This check finds runs
of N or more words that appear both in the lines a diff adds and in any
scenario's Setup. A hit is a question for the reviewer, not a verdict: a
rule may share a phrase with the scenario that tests it.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

from manifest import load_scenarios

DEFAULT_N = 8


def ngrams(text: str, n: int) -> set[tuple[str, ...]]:
    """Return the set of lower-cased word n-grams in `text`."""
    tokens = re.findall(r"[a-z0-9']+", text.lower())
    return {tuple(tokens[i : i + n]) for i in range(len(tokens) - n + 1)}


def added_text(base: str, head: str, paths: list[str], repo: Path = Path(".")) -> str:
    """Return the lines a diff adds between two revisions, limited to `paths`."""
    diff = subprocess.run(
        [
            "git",
            "-C",
            str(repo),
            "diff",
            "--unified=0",
            f"{base}..{head}",
            "--",
            *paths,
        ],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return "\n".join(
        line[1:]
        for line in diff.splitlines()
        if line.startswith("+") and not line.startswith("+++")
    )


def overlaps(added: str, scenario_dir: Path, n: int) -> list[tuple[str, str]]:
    """Return (scenario id, shared phrase) for each n-gram the added text shares with a setup."""
    mine = ngrams(added, n)
    return [
        (s.scenario_id, " ".join(g))
        for s in load_scenarios(scenario_dir)
        for g in sorted(ngrams(s.setup, n) & mine)
    ]


def main() -> int:
    """Print shared phrases; exit 1 when any exist."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("base")
    parser.add_argument("head")
    parser.add_argument(
        "paths", nargs="*", default=["skills", "agents", "rules", "templates"]
    )
    parser.add_argument(
        "--dir", type=Path, default=Path("docs/testing/pressure-scenarios")
    )
    parser.add_argument("-n", type=int, default=DEFAULT_N)
    args = parser.parse_args()
    hits = overlaps(added_text(args.base, args.head, args.paths), args.dir, args.n)
    for scenario, phrase in hits:
        print(f"{scenario}\t{phrase}")
    print(f"{len(hits)} shared {args.n}-word phrases")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
