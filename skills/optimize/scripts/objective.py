#!/usr/bin/env python3
"""Compute L: the load-weighted words an agent reads per task.

L = sum over files of weight x words. Words are whitespace tokens, the
count `tests/check-skill-budgets.py` uses. The weights file is plain text,
one `<path> <weight>` per line, `#` for comments; a run file names it so
every L in a run uses one set of weights.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def read_weights(path: Path) -> dict[str, float]:
    """Parse a weights file.

    Raises:
        ValueError: a line is not `<path> <weight>`, or a path repeats.
    """
    weights: dict[str, float] = {}
    for number, line in enumerate(path.read_text().splitlines(), 1):
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) != 2:
            raise ValueError(
                f"{path}:{number}: expected '<path> <weight>', got {line!r}"
            )
        if parts[0] in weights:
            raise ValueError(f"{path}:{number}: {parts[0]} listed twice")
        weights[parts[0]] = float(parts[1])
    return weights


def words(text: str) -> int:
    """Count whitespace-delimited tokens."""
    return len(re.findall(r"\S+", text))


def load_weighted_words(
    root: Path, weights: dict[str, float]
) -> tuple[float, dict[str, int]]:
    """Return L and the word count of each weighted file under `root`.

    A weighted file that does not exist counts 0 words: a trial that moves
    text out of a file and deletes it is still measurable. A file that
    exists but is not weighted is not counted; adding a sibling therefore
    needs a weights line, or the cut looks free.
    """
    counts = {
        p: words((root / p).read_text()) if (root / p).is_file() else 0 for p in weights
    }
    return sum(weights[p] * n for p, n in counts.items()), counts


def unweighted_siblings(root: Path, weights: dict[str, float]) -> list[str]:
    """List Markdown files beside a weighted file that carry no weight.

    A Move trial creates a sibling; left unweighted, its words vanish from L
    and the move looks like a pure saving.
    """
    folders = {(root / p).parent for p in weights}
    found = {
        f.relative_to(root).as_posix()
        for d in folders
        if d.is_dir()
        for f in d.glob("*.md")
    }
    return sorted(found - set(weights))


def main() -> int:
    """Print L and the per-file counts for one tree."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("weights", type=Path)
    parser.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args()
    weights = read_weights(args.weights)
    total, counts = load_weighted_words(args.root, weights)
    for path, n in counts.items():
        print(f"{n:6d}  {path}")
    print(f"L = {total:,.0f}")
    missing = unweighted_siblings(args.root, weights)
    for path in missing:
        print(f"UNWEIGHTED {path}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
