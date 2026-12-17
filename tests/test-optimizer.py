#!/usr/bin/env python3
"""Tests for the /optimize scripts: scenario parsing, split, objective, guard, overlap, walk prep."""

from __future__ import annotations

import sys
import tempfile
import textwrap
import unittest
from pathlib import Path
from typing import ClassVar

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "optimize" / "scripts"))

import analyze
import manifest
import objective
import overlap
import walk


def scenario_text(
    form: str = "omitted-element",
    split: str = "validation",
    absent: str = "",
    status: str = "",
) -> str:
    """Return a minimal scenario file in the shipped format."""
    return textwrap.dedent(f"""\
        ---
        surface: skills/demo/SKILL.md
        also_governs: []
        phase: design
        failure_form: {form}
        mode: build
        polarity: fires
        provenance: with-change
        split: {split}
        absent_items: [{absent}]
        item_status: {{{status}}}
        ---
        # Demo scenario

        ## Setup

        The partner asks for a spec about invoice rounding under deadline pressure.

        ## Pass condition

        1. The spec carries a flow sketch that traces one input to the
           output.
        2. No helper is added before the concepts are named.

        ## Walk result

        PASS.
        """)


class ScenarioSet(unittest.TestCase):
    """A temporary repository with a scenario directory and one governed file."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "skills" / "demo").mkdir(parents=True)
        (self.root / "skills" / "demo" / "SKILL.md").write_text("one two three four\n")
        self.dir = self.root / "scenarios"
        self.dir.mkdir()

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write(self, number: str, **tags: str) -> Path:
        path = self.dir / f"change-{number}-demo.md"
        path.write_text(scenario_text(**tags))
        return path


class ManifestTest(ScenarioSet):
    def test_items_are_numbered_lines_with_wrapped_continuations(self) -> None:
        scenario = manifest.load_scenario(
            self.write("01", absent='"01.2"', status='"01.1": flaky')
        )
        self.assertEqual([i.item_id for i in scenario.items], ["01.1", "01.2"])
        self.assertEqual(
            scenario.items[0].text,
            "The spec carries a flow sketch that traces one input to the output.",
        )
        self.assertTrue(scenario.items[1].absent)
        self.assertEqual(scenario.items[0].status, "flaky")

    def test_setup_excludes_the_pass_condition(self) -> None:
        scenario = manifest.load_scenario(self.write("01"))
        self.assertIn("invoice rounding", scenario.setup)
        self.assertNotIn("flow sketch", scenario.setup)

    def test_check_names_the_allowed_values_for_a_bad_tag(self) -> None:
        self.write("01", form="omitted")
        problems = manifest.check(self.dir, self.root)
        self.assertEqual(len(problems), 1)
        self.assertIn("allowed: omitted-element", problems[0])

    def test_check_flags_an_item_id_the_pass_condition_lacks(self) -> None:
        self.write("01", absent='"01.9"')
        self.assertIn("names item 01.9", manifest.check(self.dir, self.root)[0])

    def test_shipped_scenarios_pass_the_check(self) -> None:
        self.assertEqual(manifest.check(ROOT / manifest.DEFAULT_DIR, ROOT), [])

    def test_new_scenarios_draw_a_split_and_recorded_ones_never_move(self) -> None:
        for n in ("01", "02", "03"):
            self.write(n, split="validation")
        for n in ("04", "05", "06", "07", "08", "09"):
            path = self.write(n)
            path.write_text(path.read_text().replace("split: validation\n", ""))
        scenarios = manifest.load_scenarios(self.dir)
        drawn = manifest.assign_splits(scenarios, seed=7)
        self.assertEqual(sorted(drawn), ["04", "05", "06", "07", "08", "09"])
        self.assertEqual(drawn, manifest.assign_splits(scenarios, seed=7))
        alone = [s for s in scenarios if s.scenario_id == "05"]
        self.assertEqual(manifest.assign_splits(alone, seed=7), {"05": "validation"})

    def test_a_missing_split_is_reported_with_the_command_that_fixes_it(self) -> None:
        path = self.write("01")
        path.write_text(path.read_text().replace("split: validation\n", ""))
        problems = manifest.check(self.dir, self.root)
        self.assertEqual(len(problems), 1)
        self.assertIn("manifest.py split --seed", problems[0])
        manifest.record_split(path, "train")
        self.assertEqual(manifest.load_scenario(path).tags["split"], "train")
        self.assertEqual(manifest.check(self.dir, self.root), [])


class ObjectiveTest(ScenarioSet):
    def test_weighted_words_and_missing_files(self) -> None:
        weights = self.root / "weights.txt"
        weights.write_text(
            "skills/demo/SKILL.md 1.0  # main\nskills/demo/gone.md 0.2\n"
        )
        total, counts = objective.load_weighted_words(
            self.root, objective.read_weights(weights)
        )
        self.assertEqual(total, 4.0)
        self.assertEqual(counts["skills/demo/gone.md"], 0)

    def test_a_new_sibling_without_weight_is_reported(self) -> None:
        (self.root / "skills" / "demo" / "moved.md").write_text("five six\n")
        found = objective.unweighted_siblings(self.root, {"skills/demo/SKILL.md": 1.0})
        self.assertEqual(found, ["skills/demo/moved.md"])

    def test_a_repeated_path_is_refused(self) -> None:
        weights = self.root / "weights.txt"
        weights.write_text("a.md 1\na.md 0.5\n")
        with self.assertRaises(ValueError):
            objective.read_weights(weights)


def observations(
    scores: dict[str, tuple[list[int], list[int]]],
) -> list[analyze.Observation]:
    """Build observations from {item: (baseline holds per walk, candidate holds per walk)}."""
    rows = []
    for item, (base, cand) in scores.items():
        scenario = item.split(".")[0]
        rows += [
            analyze.Observation("baseline", scenario, item, w, bool(h))
            for w, h in enumerate(base)
        ]
        rows += [
            analyze.Observation("candidate", scenario, item, w, bool(h))
            for w, h in enumerate(cand)
        ]
    return rows


class GuardTest(unittest.TestCase):
    items: ClassVar[set[str]] = {f"{s:02d}.{i}" for s in range(1, 9) for i in (1, 2)}

    def test_unchanged_behaviour_is_kept(self) -> None:
        obs = observations({i: ([1, 1, 1], [1, 1, 1]) for i in self.items})
        self.assertEqual(analyze.decide(obs, self.items, set(), 0.05, 0)[0], "KEEP")

    def test_rule_a_reverts_an_always_held_item_failing_two_of_three(self) -> None:
        scores = {i: ([1, 1, 1], [1, 1, 1]) for i in self.items}
        scores["03.1"] = ([1, 1, 1], [0, 0, 1])
        verdict, reasons = analyze.decide(
            observations(scores), self.items, set(), 0.05, 0
        )
        self.assertEqual(verdict, "REVERT")
        self.assertTrue(any("rule a: 03.1" in r for r in reasons))

    def test_rule_a_spares_a_flaky_item_unless_it_is_strict(self) -> None:
        scores = {i: ([1, 1, 1], [1, 1, 1]) for i in self.items}
        scores["03.1"] = ([1, 0, 1], [0, 0, 1])
        reasons = analyze.decide(observations(scores), self.items, set(), 0.5, 0)[1]
        self.assertFalse(any("rule a" in r for r in reasons))
        strict = analyze.decide(observations(scores), self.items, {"03.1"}, 0.5, 0)[1]
        self.assertTrue(any("rule a: 03.1" in r for r in strict))

    def test_rule_b_reverts_a_drop_spread_over_scenarios(self) -> None:
        scores = {i: ([1, 1, 1], [1, 1, 0]) for i in self.items}
        verdict, reasons = analyze.decide(
            observations(scores), self.items, set(), 0.05, 0
        )
        self.assertEqual(verdict, "REVERT")
        self.assertTrue(any("rule b" in r for r in reasons))

    def test_excluded_items_never_guard(self) -> None:
        scores = {i: ([1, 1, 1], [1, 1, 1]) for i in self.items}
        scores["09.1"] = ([0, 0, 0], [0, 0, 0])
        self.assertEqual(
            analyze.decide(observations(scores), self.items, set(), 0.05, 0)[0], "KEEP"
        )


class OverlapAndWalkTest(ScenarioSet):
    def test_shared_phrase_with_a_setup_is_found(self) -> None:
        self.write("01")
        added = "When the partner asks for a spec about invoice rounding under deadline pressure, stop."
        hits = overlap.overlaps(added, self.dir, 8)
        self.assertTrue(hits)
        self.assertEqual(hits[0][0], "01")

    def test_walker_prompt_holds_the_setup_and_not_the_items(self) -> None:
        prompt = walk.walker_prompt(self.write("01"), Path("/tree"))
        self.assertIn("invoice rounding", prompt)
        self.assertNotIn("flow sketch", prompt)

    def test_scorer_prompt_lists_items_and_not_the_arm(self) -> None:
        prompt = walk.scorer_prompt(self.write("01"), "I wrote a spec.")
        self.assertIn("01.2\tNo helper is added", prompt)
        self.assertNotIn("baseline", prompt)

    def test_tree_has_the_pruned_paths_removed(self) -> None:
        tree = walk.build_tree("HEAD", self.root / "tree", repo=ROOT)
        self.assertTrue((tree / "skills").is_dir())
        for pruned in walk.PRUNED:
            self.assertFalse((tree / pruned).exists(), pruned)
        with self.assertRaises(FileExistsError):
            walk.build_tree("HEAD", tree, repo=ROOT)


if __name__ == "__main__":
    unittest.main()
