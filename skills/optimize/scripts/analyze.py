#!/usr/bin/env python3
"""Turn walk observations into decisions: calibrate, guard a trial, report a run.

Observations are a CSV with one row per item verdict:
`arm,scenario,item,walk,verdict`; arm is `baseline` or `candidate`, verdict
is HOLD, FAIL or UNCLEAR (UNCLEAR counts as not holding). The scenario is
the unit of analysis: items are averaged inside their scenario first, and
intervals resample whole scenarios, because items in one setup are
correlated.
"""

from __future__ import annotations

import argparse
import collections
import csv
import random
import statistics
import sys
from dataclasses import dataclass
from pathlib import Path

from manifest import EXCLUDED_STATUSES, load_scenarios

VERDICTS = ("HOLD", "FAIL", "UNCLEAR")
ARMS = ("baseline", "candidate")
MARGIN = (
    0.05  # non-inferiority margin; a run file may narrow it, never widen it silently
)
RESAMPLES = 10_000


@dataclass(frozen=True)
class Observation:
    """One item verdict from one walk under one text version."""

    arm: str
    scenario: str
    item: str
    walk: int
    holds: bool


def read_observations(path: Path) -> list[Observation]:
    """Parse an observations CSV.

    Raises:
        ValueError: an unknown arm or verdict, naming the valid ones.
    """
    rows = []
    with path.open() as handle:
        for n, row in enumerate(csv.DictReader(handle), 2):
            if row["arm"] not in ARMS:
                raise ValueError(
                    f"{path}:{n}: arm {row['arm']!r}; valid: {', '.join(ARMS)}"
                )
            if row["verdict"] not in VERDICTS:
                raise ValueError(
                    f"{path}:{n}: verdict {row['verdict']!r}; valid: {', '.join(VERDICTS)}"
                )
            rows.append(
                Observation(
                    row["arm"],
                    row["scenario"],
                    row["item"],
                    int(row["walk"]),
                    row["verdict"] == "HOLD",
                )
            )
    return rows


def item_rates(observations: list[Observation], arm: str) -> dict[str, tuple[int, int]]:
    """Return (holds, walks) per item for one arm."""
    counts: dict[str, list[int]] = collections.defaultdict(lambda: [0, 0])
    for o in observations:
        if o.arm == arm:
            counts[o.item][0] += o.holds
            counts[o.item][1] += 1
    return {item: (h, n) for item, (h, n) in counts.items()}


def scenario_scores(
    rates: dict[str, tuple[int, int]], guarded: set[str]
) -> dict[str, float]:
    """Mean pass rate of each scenario's guarded items."""
    per: dict[str, list[float]] = collections.defaultdict(list)
    for item, (h, n) in rates.items():
        if item in guarded:
            per[item.split(".")[0]].append(h / n)
    return {s: statistics.fmean(v) for s, v in per.items()}


def paired_delta(base: dict[str, float], cand: dict[str, float]) -> dict[str, float]:
    """Candidate minus baseline score for each scenario both arms walked."""
    return {s: cand[s] - base[s] for s in sorted(base.keys() & cand.keys())}


def lower_bound(
    deltas: list[float], seed: int, level: float = 0.95, resamples: int = RESAMPLES
) -> float:
    """One-sided lower confidence bound for the mean, bootstrapped over scenarios."""
    if len(deltas) == 1:
        return deltas[0]
    rng = random.Random(seed)
    means = sorted(
        statistics.fmean(rng.choices(deltas, k=len(deltas))) for _ in range(resamples)
    )
    return means[int((1 - level) * resamples)]


def guarded_items(scenario_dir: Path) -> tuple[set[str], set[str]]:
    """Return (items that guard, items whose single lapse reverts).

    Items whose status says they cannot fail for the tested reason never
    guard. Every item of a discipline scenario is strict: one lapse there is
    the failure the scenario exists to catch.
    """
    guarded, strict = set(), set()
    for s in load_scenarios(scenario_dir):
        for i in s.items:
            if i.status not in EXCLUDED_STATUSES:
                guarded.add(i.item_id)
                if s.tags["failure_form"] == "discipline":
                    strict.add(i.item_id)
    return guarded, strict


def decide(
    observations: list[Observation],
    guarded: set[str],
    strict: set[str],
    margin: float,
    seed: int,
    resamples: int = RESAMPLES,
) -> tuple[str, list[str]]:
    """Decide KEEP or REVERT for one trial, with the reasons.

    Rule a: a strict item, or one that held on every baseline walk, fails on
    at least two thirds of the candidate's walks. Rule b: the lower bound of
    the paired scenario difference falls below minus the margin.
    """
    base, cand = (
        item_rates(observations, "baseline"),
        item_rates(observations, "candidate"),
    )
    reasons = []
    for item in sorted(cand.keys() & guarded):
        held, walks = cand[item]
        always_held = item in base and base[item][0] == base[item][1]
        if (item in strict or always_held) and (walks - held) * 3 >= 2 * walks:
            reasons.append(f"rule a: {item} held {held} of {walks} candidate walks")
    deltas = paired_delta(
        scenario_scores(base, guarded), scenario_scores(cand, guarded)
    )
    if deltas:
        bound = lower_bound(list(deltas.values()), seed, resamples=resamples)
        if bound < -margin:
            worst = ", ".join(
                f"{s} {d:+.2f}"
                for s, d in sorted(deltas.items(), key=lambda kv: kv[1])[:3]
            )
            reasons.append(
                f"rule b: lower bound {bound:+.3f} < -{margin}; lowest scenarios {worst}"
            )
    return ("REVERT" if reasons else "KEEP"), reasons


def calibrate(
    observations: list[Observation],
    scenario_dir: Path,
    margin: float,
    seed: int,
    sims: int,
) -> str:
    """Report baseline item rates, flaky items, and the guard's error rates by simulation.

    The baseline arm holds repeated walks of unchanged text. Simulation draws
    new walks from each item's observed rate: once with the candidate equal
    to baseline (false revert rate), once with every item's rate lowered by
    the margin (detection rate). Rates come from few walks, so the figures
    are estimates and say so.
    """
    guarded, strict = guarded_items(scenario_dir)
    base = {
        i: r for i, r in item_rates(observations, "baseline").items() if i in guarded
    }
    walks = max(n for _, n in base.values())
    flaky = sorted(i for i, (h, n) in base.items() if 0 < h < n)
    never = sorted(i for i, (h, n) in base.items() if h == 0)
    rng = random.Random(seed)

    def simulate(drop: float) -> float:
        reverts = 0
        for k in range(sims):
            fake = []
            for item, (h, n) in base.items():
                p = h / n
                scenario = item.split(".")[0]
                for w in range(walks):
                    fake.append(
                        Observation("baseline", scenario, item, w, rng.random() < p)
                    )
                    fake.append(
                        Observation(
                            "candidate",
                            scenario,
                            item,
                            w,
                            rng.random() < max(0.0, p - drop),
                        )
                    )
            verdict, _ = decide(
                fake, guarded, strict, margin, seed + k, resamples=2_000
            )
            reverts += verdict == "REVERT"
        return reverts / sims

    lines = [
        f"baseline walks per item: {walks}",
        f"guarded items: {len(base)}; flaky (0 < rate < 1): {len(flaky)}; never held: {len(never)}",
        f"flaky: {', '.join(flaky) or 'none'}",
        f"never held (check reachability): {', '.join(never) or 'none'}",
        f"estimated false revert rate, unchanged text, {walks} walks per arm: {simulate(0.0):.2f}",
        f"estimated detection rate, every item down {margin:.2f}: {simulate(margin):.2f}",
        f"({sims} simulations from observed baseline rates; estimates, not measurements)",
    ]
    return "\n".join(lines)


def report(observations: list[Observation], scenario_dir: Path, seed: int) -> str:
    """Report the paired difference on one split, overall and per failure form."""
    guarded, _ = guarded_items(scenario_dir)
    forms = {
        s.scenario_id: s.tags["failure_form"] for s in load_scenarios(scenario_dir)
    }
    base = scenario_scores(item_rates(observations, "baseline"), guarded)
    cand = scenario_scores(item_rates(observations, "candidate"), guarded)
    deltas = paired_delta(base, cand)
    values = list(deltas.values())
    lines = [
        f"scenarios: {len(values)}",
        f"baseline mean score: {statistics.fmean(base[s] for s in deltas):.3f}",
        f"candidate mean score: {statistics.fmean(cand[s] for s in deltas):.3f}",
        f"delta: {statistics.fmean(values):+.3f}; one-sided 95% lower bound {lower_bound(values, seed):+.3f}",
        "per failure form (descriptive, no test):",
    ]
    by_form = collections.defaultdict(list)
    for s, d in deltas.items():
        by_form[forms[s]].append(d)
    lines += [
        f"  {f}: {statistics.fmean(v):+.3f} over {len(v)} scenarios"
        for f, v in sorted(by_form.items())
    ]
    lines += [f"  scenario {s}: {d:+.2f}" for s, d in deltas.items() if d < 0]
    return "\n".join(lines)


def main() -> int:
    """Run one subcommand: calibrate, guard or report."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("command", choices=("calibrate", "guard", "report"))
    parser.add_argument("observations", type=Path)
    parser.add_argument(
        "--dir", type=Path, default=Path("docs/testing/pressure-scenarios")
    )
    parser.add_argument("--margin", type=float, default=MARGIN)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument(
        "--sims", type=int, default=200, help="calibrate: simulations per estimate"
    )
    args = parser.parse_args()
    observations = read_observations(args.observations)
    if args.command == "calibrate":
        print(calibrate(observations, args.dir, args.margin, args.seed, args.sims))
    elif args.command == "guard":
        guarded, strict = guarded_items(args.dir)
        verdict, reasons = decide(observations, guarded, strict, args.margin, args.seed)
        print(verdict)
        print("\n".join(reasons))
        return 1 if verdict == "REVERT" else 0
    else:
        print(report(observations, args.dir, args.seed))
    return 0


if __name__ == "__main__":
    sys.exit(main())
