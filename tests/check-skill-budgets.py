#!/usr/bin/env python3
"""Measure and enforce Chimera skill context budgets."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

# Two tiers, set on different bases.
#
# ALWAYS-LOADED AND MAIN SKILLS: ceilings come from what a workflow bundle can
# afford, and they bind. `using-chimera` is the documented exception to the
# 150-word rule in creating-skills: the hook injects it verbatim every session,
# and it carries 13 routes plus their rationalizations. Its triggers are the
# keyword-matching surface - compressing "Bug, test failure, unexpected
# behavior" to "Bug" costs the synonyms that make the route fire. 150 words was
# never calibrated for a 12-skill routing table; 500 is, and the build bundle
# still lands under its own ceiling with the full table present.
#
# CONDITIONAL REFERENCES: these load only when their trigger fires, so they do
# not accumulate in the ordinary bundle. Their ceilings are round numbers with
# real headroom, NOT current size plus a margin - a ceiling 2% above today's
# word count freezes the file instead of constraining it, and passes forever
# without ever having said anything.
FILE_BUDGETS = {
    "skills/using-chimera/SKILL.md": 650,  # v1.14 rows 21, 24: survey, handoff, wait-what, wizard routes; v1.15: /optimize; v1.17: walkthroughs
    "skills/designing-tasks/SKILL.md": 1440,
    "skills/writing-plans/SKILL.md": 952,
    "skills/test-driven-development/SKILL.md": 1056,
    "skills/verifying-before-done/SKILL.md": 750,
    "skills/finishing-a-branch/SKILL.md": 1207,
    # debugging (v1.14 row 18): rewritten loop-first, six phases, redaction
    # and the findings-entry offer. Loads only when a bug is in front of it.
    "skills/debugging-systematically/SKILL.md": 1400,
    "skills/exploring-reproducibly/SKILL.md": 760,
    "skills/creating-skills/SKILL.md": 900,
    "skills/writing-in-ste/SKILL.md": 820,
    "skills/explaining-clearly/SKILL.md": 700,
    "skills/writing-comparative-reports/SKILL.md": 900,
    "skills/persistent-model-discovery/SKILL.md": 600,
    # walking-through-designs (v1.17): model-invoked, loads only when a design
    # has several parts, users or changing data; its siblings load on demand.
    "skills/walking-through-designs/SKILL.md": 1050,
    "skills/walking-through-designs/system-map.md": 850,
    "skills/walking-through-designs/mockups.md": 550,
    # wizard (v1.14 row 24): model-invoked, loads only when a step needs the
    # partner's hands; template.sh is a script, not context.
    "skills/wizard/SKILL.md": 750,
    "skills/test-driven-development/writing-good-tests.md": 1750,
    "skills/exploring-reproducibly/analysis-style.md": 800,
    "skills/exploring-reproducibly/playbook-generic.md": 800,
    "skills/exploring-reproducibly/playbook-stat-tests.md": 700,
    "skills/exploring-reproducibly/playbook-tabular.md": 1100,
    "skills/exploring-reproducibly/playbook-text.md": 1100,
    "skills/exploring-reproducibly/playbook-images.md": 1100,
    "skills/exploring-reproducibly/playbook-time-series.md": 1250,
    "skills/finishing-a-branch/post-loop-paths.md": 600,
    "skills/finishing-a-branch/pr-body.md": 700,
    "skills/designing-tasks/shaping-workflows.md": 900,
    "skills/designing-tasks/process-notebook.md": 900,
    "skills/designing-tasks/design-aids.md": 700,
    "skills/designing-tasks/features.md": 190,
    "skills/designing-tasks/exploration.md": 117,
    "skills/writing-plans/exploration.md": 88,
    "skills/finishing-a-branch/exploration.md": 181,
    "skills/test-driven-development/ml-and-promotion.md": 175,
    "skills/designing-tasks/breaking-down.md": 600,
    "skills/writing-plans/contract-changes.md": 400,
    "skills/creating-skills/writing-for-agents.md": 1500,
    # Entry points: user-invoked only (disable-model-invocation), so they load
    # on the /command and never sit in a bundle.
    "skills/design-project/SKILL.md": 2770,
    "skills/start-task/SKILL.md": 1100,  # v1.14 rows 24, 25: wizard offer, Session boundaries table
    # retrospect (v1.14 row 23): the project path table and overlap on both paths, ~410 words.
    "skills/retrospect/SKILL.md": 800,
    "skills/new-project/SKILL.md": 500,
    # trackers.md (v1.14 row 16): six wayfinding operations per tracker,
    # ~430 words; loads only when Phase 4b or a recipe-less /wayfinding
    # reads it.
    "skills/new-project/trackers.md": 1450,
    "skills/grilling/SKILL.md": 400,
    "skills/triage/SKILL.md": 700,
    "skills/questionnaire/SKILL.md": 600,
    # architecture-survey (v1.14 row 21): user-invoked; upstream
    # improve-codebase-architecture is ~900 plus a 920-word HTML guide.
    "skills/architecture-survey/SKILL.md": 1000,
    # handoff and wait-what (v1.14 row 24): user-invoked.
    "skills/handoff/SKILL.md": 550,
    "skills/wait-what/SKILL.md": 400,
    "skills/ask-chimera/SKILL.md": 450,
    "skills/start-task/subagent-execution.md": 1100,
    # run-feature (v1.14 row 15): the GREEN walk found 15 gaps in a 900-word
    # draft (worktree ownership, merge order, held rows, deadlock stop); the
    # fixes cost about 230 words. User-invoked, so it never sits in a bundle.
    "skills/run-feature/SKILL.md": 1250,
    # wayfinding (v1.14 row 16): user-invoked; upstream wayfinder is ~2050.
    "skills/wayfinding/SKILL.md": 1500,
    "skills/triage/triage-records.md": 600,
    # optimize (v1.15): user-invoked; seven steps plus the walk procedure.
    # run-file.md loads only at step 1.
    "skills/optimize/SKILL.md": 1300,
    "skills/optimize/run-file.md": 500,
}

# v1.12 raised four ceilings (build 5300 -> 5600, tabular-eda 7500 -> 7600,
# verifying-before-done 700 -> 750, finishing-a-branch 1150 -> 1200). The
# code-generation guidance moved its procedure into two conditional
# references (designing-tasks/shaping-workflows.md,
# writing-plans/contract-changes.md); about 300 words stay in the bundle
# because they must be present when they apply: the ask-before-adding gate,
# the contract and readability evidence rows, and the once-per-branch
# document walk at Step 0b. Field tests showed each missing without the
# edit (docs/specs/2026-10-30-code-generation-guidance.md, Validation).
#
# v1.13 raised two ceilings (build 5600 -> 5650, tabular-eda 7600 -> 7650).
# Change R puts about 45 words into designing-tasks (the HARD-GATE
# amendment, the step 1b pointer with its trigger, the Evidence slot) and
# 15 into test-driven-development (stage outputs as acceptance criteria);
# the procedure itself loads on demand from
# designing-tasks/process-notebook.md. The project owner ruled on
# 2026-12-13 that the approved outcome lands first and a compression pass
# follows (docs/specs/2026-12-13-process-notebook-and-app-shape.md).
#
# v1.14 raised three ceilings (build 5650 -> 5700, tabular-eda 7650 ->
# 7700, creating-skills 850 -> 900). The routing table gains the
# explaining-clearly row and a wider creating-skills row; creating-skills
# gains its pointer to writing-for-agents.md and the note that agent,
# CLAUDE.md and rules-pack edits skip the gate. The project owner ruled on
# 2026-12-17 that the mattpocock/skills integration captures the essence
# first and a compression pass closes the roadmap.
#
# v1.14 row 5 raised four more (build 5700 -> 5850, tabular-eda 7700 ->
# 7850, designing-tasks 1300 -> 1400, finishing-a-branch 1200 -> 1250):
# designing-tasks Step 3 now carries the grilling-round format that
# /design-project and /grilling point to, and Step 0b names when a
# decision becomes an ADR. Same ruling; the compression pass is last.
#
# v1.14 row 6 raised four more (build 5850 -> 5950, tabular-eda 7850 ->
# 7950, designing-tasks 1400 -> 1500, writing-plans 950 -> 1000): the
# Scope Check now writes a feature spec for work that spans several rows,
# the task spec gains a Seams element, and "spec" is qualified where
# feature spec and task spec both occur. Same ruling.
#
# v1.14 row 7 raised four more (build 5950 -> 6050, tabular-eda 7950 ->
# 8000, design-project 2500 -> 2600, writing-plans 1000 -> 1050): Phase 4
# replaces module-order rows with vertical slices and a walking skeleton,
# and writing-plans sizes a plan task as a green, committed resume
# checkpoint. Same ruling.
#
# v1.14 row 8 raised designing-tasks 1500 -> 1550 for the Step 4 pointer
# to the new design-aids.md sibling (design it twice, logic demo, show
# it, prototype branch). Same ruling.
#
# v1.14 row 9 raised new-project 400 -> 500 for Phase 4b, which writes
# project/issue-tracker.md; per-tracker recipes live in the new
# new-project/trackers.md sibling. Same ruling.
#
# v1.14 row 10 raised four more (build 6050 -> 6150, tabular-eda 8000 ->
# 8100, designing-tasks 1550 -> 1600, design-project 2600 -> 2650): both
# point to the new designing-tasks/breaking-down.md, which drafts rows,
# quizzes their size and edges, and publishes them to the tracker.
# Same ruling.
#
# v1.14 row 11 raised three more (designing-tasks 1600 -> 1650,
# test-driven-development 1050 -> 1100, start-task 800 -> 900):
# /start-task takes an issue #N and claims and closes it through the
# tracker recipe, a row under a feature spec gets delta design and a row
# note, and the test cadence (touched tests while working, the full suite
# once at verify) is written where execution reads it. Same ruling.
#
# v1.14 row 12 raised using-chimera 500 -> 550 (a /triage routing row)
# and new-project/trackers.md 800 -> 900 (triage recipes per tracker).
# The build bundle absorbs the routing row inside its 6150. Same ruling.
# Row 13 raised trackers.md 900 -> 1000 for the "Create an issue" recipe
# that /questionnaire uses.
#
# v1.14 row 14 raised build 6150 -> 6250 and tabular-eda 8100 -> 8200:
# /start-task and writing-plans offer subagent execution, whose
# procedure lives in the new start-task/subagent-execution.md sibling.
# Same ruling.
#
# v1.14 row 17 raised build 6250 -> 6350, test-driven-development
# 1100 -> 1200 (two named failures, horizontal slicing and the
# tautological test, each with its tell) and writing-good-tests
# 1500 -> 1750 (the dependency-category table, real-adapter tests, mock drift).
# Same ruling.
#
# v1.14 row 19 raised build 6350 -> 6400, tabular-eda 8200 -> 8250 and
# finishing-a-branch 1250 -> 1300: Step 0 routes the reviewer's
# "Cannot review" and re-dispatches after a spec BLOCK. Same ruling.
#
# v1.14 row 20 raised build 6400 -> 6450, tabular-eda 8250 -> 8300 and
# finishing-a-branch 1300 -> 1350: Step 1 puts size, unrequested
# changes and weakened checks to the partner before the menu; the PR
# body moves to pr-body.md (700). Same ruling.
#
# v1.14 rows 21-24 raised build 6450 -> 6500 and tabular-eda 8300 -> 8350:
# using-chimera routes /architecture-survey, the researcher agent,
# /handoff and /wait-what. Same ruling.
# v1.14 row 26 lowered ceilings by ratchet: each cut kept by the
# compression loop (docs/testing/compression-log.md) set its files and
# both workflows to their new size. tabular-eda now also counts the
# exploration siblings it loads; it rose 8,207 -> 8,318, under the
# pre-loop 8,350.
#
# v1.15 added 25 to each for the /optimize routing row.
#
# v1.17 raised four (build 5987 -> 6025, tabular-eda 8343 -> 8380,
# designing-tasks 1405 -> 1440, design-project 2650 -> 2770) for the
# pointers to walking-through-designs. The procedure loads only when a
# design has several parts, users or changing data.
WORKFLOW_BUDGETS = {
    "build": (
        6025,
        (
            "skills/using-chimera/SKILL.md",
            "skills/designing-tasks/SKILL.md",
            "skills/writing-plans/SKILL.md",
            "skills/test-driven-development/SKILL.md",
            "skills/verifying-before-done/SKILL.md",
            "skills/finishing-a-branch/SKILL.md",
        ),
    ),
    "tabular-eda": (
        8380,
        (
            "skills/using-chimera/SKILL.md",
            "skills/designing-tasks/SKILL.md",
            "skills/designing-tasks/exploration.md",
            "skills/writing-plans/SKILL.md",
            "skills/writing-plans/exploration.md",
            "skills/exploring-reproducibly/SKILL.md",
            "skills/exploring-reproducibly/analysis-style.md",
            "skills/exploring-reproducibly/playbook-generic.md",
            "skills/exploring-reproducibly/playbook-tabular.md",
            "skills/verifying-before-done/SKILL.md",
            "skills/finishing-a-branch/SKILL.md",
            "skills/finishing-a-branch/exploration.md",
        ),
    ),
}

DESCRIPTION_WORD_LIMIT = 30
DESCRIPTION_CHARACTER_LIMIT = 200


def count_words(text: str) -> int:
    """Count whitespace-delimited prompt words."""
    return len(re.findall(r"\S+", text))


def read_description(path: Path) -> str:
    """Read one single-line description from skill frontmatter."""
    lines = path.read_text().splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("missing frontmatter")

    try:
        end = lines.index("---", 1)
    except ValueError as error:
        raise ValueError("unclosed frontmatter") from error

    matches = [line for line in lines[1:end] if line.startswith("description:")]
    if len(matches) != 1:
        raise ValueError("description must be one frontmatter line")

    description = matches[0].partition(":")[2].strip().strip("\"'")
    if not description:
        raise ValueError("description is empty")
    return description


def relative_path(argument: str) -> str:
    """Normalize a user-supplied path relative to the repository root."""
    path = Path(argument).resolve()
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def measure_file(relative: str) -> int:
    """Return the word count for one repository file."""
    return count_words((ROOT / relative).read_text())


def check_file(relative: str) -> tuple[list[str], list[str]]:
    """Return report lines and failures for one registered file."""
    reports: list[str] = []
    failures: list[str] = []
    path = ROOT / relative
    if not path.is_file():
        return reports, [f"MISSING {relative}"]

    words = measure_file(relative)
    limit = FILE_BUDGETS[relative]
    reports.append(f"FILE {relative}: {words}/{limit} words")
    if words > limit:
        failures.append(f"OVER {relative}: {words}/{limit} words")

    if path.name == "SKILL.md":
        try:
            description = read_description(path)
        except ValueError as error:
            failures.append(f"FRONTMATTER {relative}: {error}")
        else:
            description_words = count_words(description)
            description_characters = len(description)
            reports.append(
                "DESCRIPTION "
                f"{relative}: {description_words}/{DESCRIPTION_WORD_LIMIT} words, "
                f"{description_characters}/{DESCRIPTION_CHARACTER_LIMIT} chars"
            )
            if description_words > DESCRIPTION_WORD_LIMIT:
                failures.append(
                    f"DESCRIPTION-WORDS {relative}: "
                    f"{description_words}/{DESCRIPTION_WORD_LIMIT}"
                )
            if description_characters > DESCRIPTION_CHARACTER_LIMIT:
                failures.append(
                    f"DESCRIPTION-CHARS {relative}: "
                    f"{description_characters}/{DESCRIPTION_CHARACTER_LIMIT}"
                )
    return reports, failures


def parse_args() -> argparse.Namespace:
    """Parse command-line options."""
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--report", action="store_true")
    mode.add_argument("--enforce", action="store_true")
    parser.add_argument("paths", nargs="*")
    return parser.parse_args()


def main() -> int:
    """Report registered budgets and fail when enforced limits are exceeded."""
    args = parse_args()
    selected = [relative_path(path) for path in args.paths]
    unknown = sorted(set(selected) - FILE_BUDGETS.keys())
    if unknown:
        for relative in unknown:
            print(f"UNREGISTERED {relative}")
        return 1

    files = selected or list(FILE_BUDGETS)
    reports: list[str] = []
    failures: list[str] = []
    for relative in files:
        file_reports, file_failures = check_file(relative)
        reports.extend(file_reports)
        failures.extend(file_failures)

    if not selected:
        for name, (limit, members) in WORKFLOW_BUDGETS.items():
            words = sum(measure_file(member) for member in members)
            reports.append(f"WORKFLOW {name}: {words}/{limit} words")
            if words > limit:
                failures.append(f"OVER-WORKFLOW {name}: {words}/{limit} words")

    for line in reports:
        print(line)
    if failures:
        for failure in failures:
            print(f"FAIL {failure}")
        return 1 if args.enforce else 0
    print("PASS skill context budgets")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())