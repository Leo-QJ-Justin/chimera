#!/usr/bin/env python3
"""Read a pressure-scenario set as a dataset: check it, index it, show its splits.

A scenario file starts with flat front matter (the tags) and carries its
pass condition as a numbered list; item N of scenario 06 is item `06.N`.
This module is the one parser of that format; the other optimizer scripts
import it. Stdlib only, so it runs wherever the plugin is installed.
"""

from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import re
import sys
from dataclasses import dataclass
from pathlib import Path

DEFAULT_DIR = "docs/testing/pressure-scenarios"
# Allowed values per tag. A value outside its list fails the check, so a
# typo cannot create a new category silently.
VOCABULARY = {
    "phase": (
        "genesis",
        "design",
        "plan",
        "execute",
        "finish",
        "after-loop",
        "learning",
        "any",
    ),
    "failure_form": (
        "omitted-element",
        "wrong-shape",
        "discipline",
        "conditional-path",
        "routing",
    ),
    "mode": ("build", "exploration", "genesis", "meta", "any"),
    "polarity": ("fires", "stays-quiet"),
    "provenance": ("with-change", "retrospective", "variant", "field"),
    "split": ("train", "validation", "test"),
}
ITEM_STATUSES = ("valid", "unreachable", "env-dependent", "failed-baseline", "flaky")
# Statuses whose items never guard: they cannot fail for the reason tested.
EXCLUDED_STATUSES = ("unreachable", "env-dependent", "failed-baseline")
REQUIRED = ("surface", "also_governs", *VOCABULARY, "absent_items", "item_status")
SPLIT_SEED = 20261217  # the seed every split in the shipped set was drawn with
PASS_HEADINGS = ("## Pass condition", "## Setup and pass condition")


@dataclass(frozen=True)
class Item:
    """One checkable line of a scenario's pass condition."""

    item_id: str
    text: str
    absent: bool
    status: str


@dataclass(frozen=True)
class Scenario:
    """One pressure scenario: its tags, its setup text and its items."""

    scenario_id: str
    path: Path
    tags: dict[str, str]
    also_governs: tuple[str, ...]
    setup: str
    items: tuple[Item, ...]

    @property
    def governs(self) -> tuple[str, ...]:
        """Every file whose text can decide this scenario's outcome."""
        return (self.tags["surface"], *self.also_governs)


def _parse_value(raw: str) -> str | list[str] | dict[str, str]:
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        return [v.strip().strip("\"'") for v in raw[1:-1].split(",") if v.strip()]
    if raw.startswith("{") and raw.endswith("}"):
        pairs = [p for p in raw[1:-1].split(",") if p.strip()]
        return {
            k.strip().strip("\"'"): v.strip().strip("\"'")
            for k, v in (p.split(":", 1) for p in pairs)
        }
    return raw.strip("\"'")


def _front_matter(text: str, path: Path) -> tuple[dict[str, object], str]:
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: no front matter")
    end = text.index("\n---\n", 4)
    fields = {}
    for line in text[4:end].splitlines():
        key, _, raw = line.partition(":")
        fields[key.strip()] = _parse_value(raw)
    return fields, text[end + 5 :]


def _section(body: str, heading: str) -> str:
    match = re.search(
        rf"^{re.escape(heading)}[^\n]*\n(.*?)(?=^## |\Z)",
        body,
        re.DOTALL | re.MULTILINE,
    )
    return match.group(1).strip() if match else ""


def _numbered(text: str) -> list[str]:
    items, current = [], None
    for line in text.splitlines():
        start = re.match(r"^(\d+)\.\s+(.*)", line)
        if start:
            current = [start.group(2)]
            items.append(current)
        elif current is not None and line.startswith("   ") and line.strip():
            current.append(line.strip())
        elif current is not None and not line.strip():
            current = None
    return [" ".join(parts) for parts in items]


def load_scenario(path: Path) -> Scenario:
    """Parse one scenario file.

    Raises:
        ValueError: the front matter is missing or the pass condition has
            no numbered items.
    """
    fields, body = _front_matter(path.read_text(), path)
    scenario_id = re.search(r"change-(\d+)", path.name).group(1)
    pass_text = next((s for h in PASS_HEADINGS if (s := _section(body, h))), "")
    texts = _numbered(pass_text)
    if not texts:
        raise ValueError(f"{path}: pass condition has no numbered items")
    absent = set(fields.get("absent_items", []))
    status = fields.get("item_status", {})
    items = tuple(
        Item(
            f"{scenario_id}.{n}",
            text,
            f"{scenario_id}.{n}" in absent,
            status.get(f"{scenario_id}.{n}", "valid"),
        )
        for n, text in enumerate(texts, 1)
    )
    setup = "\n\n".join(
        s for h in ("## Setup", "## Pressure") if (s := _section(body, h))
    )
    tags = {k: v for k, v in fields.items() if isinstance(v, str)}
    return Scenario(
        scenario_id, path, tags, tuple(fields.get("also_governs", [])), setup, items
    )


def load_scenarios(directory: Path) -> list[Scenario]:
    """Parse every `change-*.md` in a directory, in file-name order."""
    return [load_scenario(p) for p in sorted(directory.glob("change-*.md"))]


def check(directory: Path, root: Path) -> list[str]:
    """Return one problem line per defect in the scenario set; empty means clean."""
    problems = []
    for path in sorted(directory.glob("change-*.md")):
        try:
            fields, _ = _front_matter(path.read_text(), path)
            scenario = load_scenario(path)
        except ValueError as error:
            problems.append(str(error))
            continue
        problems += [
            f"{path.name}: missing {k}"
            for k in REQUIRED
            if k not in fields and k != "split"
        ]
        if not fields.get("split"):
            problems.append(
                f"{path.name}: no split; run manifest.py split --seed {SPLIT_SEED} --write"
            )
        for key, allowed in VOCABULARY.items():
            value = scenario.tags.get(key)
            if value and value not in allowed:
                problems.append(
                    f"{path.name}: {key}={value!r}; allowed: {', '.join(allowed)}"
                )
        for governed in scenario.governs:
            if not (root / governed).is_file():
                problems.append(
                    f"{path.name}: governs {governed}, which does not exist"
                )
        ids = {i.item_id for i in scenario.items}
        named = set(fields.get("absent_items", [])) | set(fields.get("item_status", {}))
        problems += [
            f"{path.name}: names item {i}, which the pass condition lacks"
            for i in sorted(named - ids)
        ]
        problems += [
            f"{path.name}: {i.item_id} status {i.status!r}; allowed: {', '.join(ITEM_STATUSES)}"
            for i in scenario.items
            if i.status not in ITEM_STATUSES
        ]
    return problems


def write_index(scenarios: list[Scenario], out: Path) -> None:
    """Write `scenarios.csv` (one row per scenario) and `items.csv` (one row per item)."""
    out.mkdir(parents=True, exist_ok=True)
    with (out / "scenarios.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            ["scenario", "file", "surface", "also_governs", *VOCABULARY, "items"]
        )
        for s in scenarios:
            row = [
                s.scenario_id,
                s.path.name,
                s.tags["surface"],
                ";".join(s.also_governs),
            ]
            writer.writerow(row + [s.tags[k] for k in VOCABULARY] + [len(s.items)])
    with (out / "items.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["item_id", "scenario", "absent", "status", "text"])
        for s in scenarios:
            for i in s.items:
                writer.writerow([i.item_id, s.scenario_id, i.absent, i.status, i.text])


def composition(scenarios: list[Scenario]) -> str:
    """Return split-by-tag count tables as Markdown."""
    splits = VOCABULARY["split"]
    lines = []
    for tag in ("failure_form", "phase", "mode", "polarity"):
        counts = collections.Counter((s.tags["split"], s.tags[tag]) for s in scenarios)
        lines += [
            f"\n| {tag} | " + " | ".join(splits) + " |",
            "|---|" + "---|" * len(splits),
        ]
        lines += [
            f"| {v} | " + " | ".join(str(counts[(sp, v)]) for sp in splits) + " |"
            for v in VOCABULARY[tag]
        ]
    totals = [
        sum(len(s.items) for s in scenarios if s.tags["split"] == sp) for sp in splits
    ]
    scen = [sum(1 for s in scenarios if s.tags["split"] == sp) for sp in splits]
    lines += ["", "| | " + " | ".join(splits) + " |", "|---|" + "---|" * len(splits)]
    lines += [
        "| scenarios | " + " | ".join(map(str, scen)) + " |",
        "| items | " + " | ".join(map(str, totals)) + " |",
    ]
    return "\n".join(lines).strip()


def assign_splits(
    scenarios: list[Scenario], seed: int, test_share: float = 0.2
) -> dict[str, str]:
    """Return a split for each scenario that has none; recorded splits never move.

    Each new scenario draws from a hash of the seed and its id, so the draw
    does not depend on which other scenarios exist and adding one never
    reshuffles the rest. A surface with fewer than three scenarios, or none
    in validation yet, sends the new one to validation: the guard needs
    every file covered before a case can be held out.
    """
    by_surface = collections.Counter(s.tags["surface"] for s in scenarios)
    validated = {
        s.tags["surface"] for s in scenarios if s.tags.get("split") == "validation"
    }
    new = {}
    for s in scenarios:
        if s.tags.get("split"):
            continue
        surface = s.tags["surface"]
        digest = hashlib.sha256(f"{seed}:{s.scenario_id}".encode()).digest()
        draw = int.from_bytes(digest[:8], "big") / 2**64
        if surface not in validated or by_surface[surface] < 3:
            new[s.scenario_id] = "validation"
            validated.add(surface)
        elif draw < test_share:
            new[s.scenario_id] = "test"
        else:
            new[s.scenario_id] = (
                "validation" if draw < test_share + (1 - test_share) / 2 else "train"
            )
    return new


def record_split(path: Path, split: str) -> None:
    """Write `split: <value>` into a scenario's front matter."""
    text = path.read_text()
    head, sep, body = text[4:].partition("\n---\n")
    lines = [line for line in head.splitlines() if not line.startswith("split:")]
    path.write_text("---\n" + "\n".join([*lines, f"split: {split}"]) + sep + body)


def main() -> int:
    """Run one subcommand: check, index, composition or split."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("command", choices=("check", "index", "composition", "split"))
    parser.add_argument(
        "--dir", type=Path, default=Path(DEFAULT_DIR), help="scenario directory"
    )
    parser.add_argument(
        "--root", type=Path, default=Path("."), help="repository root for governs paths"
    )
    parser.add_argument("--out", type=Path, help="index: output directory")
    parser.add_argument("--seed", type=int, help="split: the set's seed, 20261217")
    parser.add_argument("--write", action="store_true", help="split: record new splits")
    args = parser.parse_args()
    if args.command == "check":
        problems = check(args.dir, args.root)
        print("\n".join(problems) or f"PASS {len(load_scenarios(args.dir))} scenarios")
        return 1 if problems else 0
    scenarios = load_scenarios(args.dir)
    if args.command == "index":
        if args.out is None:
            parser.error("index needs --out")
        write_index(scenarios, args.out)
    elif args.command == "composition":
        print(composition(scenarios))
    else:
        if args.seed is None:
            parser.error("split needs --seed")
        paths = {s.scenario_id: s.path for s in scenarios}
        for sid, split in sorted(assign_splits(scenarios, args.seed).items()):
            if args.write:
                record_split(paths[sid], split)
            print(f"{sid}\t{split}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
