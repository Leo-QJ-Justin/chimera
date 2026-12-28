#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml"]
# ///
"""Checks for skeletons/design-walkthrough.

The shipped example must build and be current, and each check in build.py
must still refuse the one flaw it exists for. Every case copies the
example, plants one flaw and reads the message.

Run: uv run tests/test-design-walkthrough.py
"""

import importlib.util
import pathlib
import shutil
import sys
import tempfile

SKELETON = pathlib.Path(__file__).resolve().parent.parent / "skeletons" / "design-walkthrough"
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("walkthrough_build", SKELETON / "build.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)
failures = []

# name, file, text to replace, replacement, words the message must contain
FLAWS = [
    ("misspelled key", "system-map.yaml", "carries: decision,", "carry: decision,", "unknown key 'carry'"),
    ("value cut by a comment", "system-map.yaml", "text: Maya accepts.", "text: Maya #1 accepts.", "cuts the value short"),
    ("value that YAML turns into true", "system-map.yaml", "answer: \"Yes\"", "answer: Yes", "becomes true or false"),
    ("connection to a missing part", "system-map.yaml", "{id: c-reply, from: borrower", "{id: c-reply, from: nobody", "'nobody' is not a part"),
    ("two parts in one cell", "system-map.yaml", "cell: [2, 0]", "cell: [1, 0]", "is taken by reader"),
    ("code file that moved", "system-map.yaml", "    starts: every morning at 08:00", "    starts: every morning\n    code: [src/gone.py]", "'src/gone.py' does not exist"),
    ("value used before it is set", "system-map.yaml", "        sets: {item: projector, from: 2026-11-05, to: 2026-11-06}\n", "", "reads 'item' before any step sets it"),
    ("part acts before it is reached", "system-map.yaml", "      - at: c-checked\n        text: The request reaches the desk inbox.\n", "", "inbox acts before any step reaches it"),
    ("action that leads nowhere", "system-map.yaml", "can: [Lend, Offer other dates, Decline]", "can: [Lend, Offer other dates, Decline, Ask a colleague]", "no walkthrough shows what happens next"),
    ("person without a user entry", "system-map.yaml", "      - at: c-tell\n        text: The offer goes to the notice sender.\n", "      - at: c-tell\n        text: The offer goes to the notice sender.\n      - at: c-email\n        text: Maya gets it.\n", "a person, so it needs `user`"),
    ("branch from a missing step", "system-map.yaml", "from: W3#offer", "from: W3#gone", "names a step id that W3 does not have"),
    ("walkthrough without an ending", "system-map.yaml", "    end: Closed, nothing lent\n", "", "exactly one of `end` and `rejoin`"),
    ("fix without its basis", "system-map.yaml", '    basis: "Agreed requirement: the borrower is told every outcome."\n', "", "needs 'basis'"),
    ("open decision that waits on nobody", "system-map.yaml", '    waits_on: "IT: can the system read the office calendar?"\n', "", "needs `waits_on`"),
    ("state that is not in the list", "system-map.yaml", "sets: {state: Lent}", "sets: {state: Gone}", "which is not in states"),
    ("mockup without the button", "mockup.html", 'data-action="Decline"', 'data-old="Decline"', "the mockup screen offers"),
    ("mockup without the screen", "mockup.html", 'data-screen="offer"', 'data-screen="other"', "is not in mockup.html"),
]


def check(ok: bool, message: str) -> None:
    print(("PASS " if ok else "FAIL ") + message)
    if not ok:
        failures.append(message)


def outcome(changes: list[tuple[str, str, str]]) -> tuple[str, list[str]]:
    """Build a changed copy of the example.

    Returns:
        The error text, empty when it built, and what the build says is left.
    """
    with tempfile.TemporaryDirectory() as folder:
        copy = pathlib.Path(folder) / "walkthroughs"
        shutil.copytree(SKELETON, copy)
        for name, old, new in changes:
            text = (copy / name).read_text(encoding="utf-8")
            if old not in text:
                raise ValueError(f"the example no longer contains {old!r}")
            (copy / name).write_text(text.replace(old, new, 1), encoding="utf-8")
        try:
            return "", builder.build(copy)[1]
        except ValueError as error:
            return str(error), []


page, left, _ = builder.build(SKELETON)
check(page == (SKELETON / "system-map.html").read_text(encoding="utf-8"), "the shipped page matches its sources")
check(left == ["finding G6 waits for an answer", "the partner has not walked it"], f"the example shows an open loop {left}")
check("http://" not in page and "https://" not in page, "the page loads nothing from outside")

for name, file, old, new, expected in FLAWS:
    message, _ = outcome([(file, old, new)])
    check(expected in message, f"refuses: {name}" + ("" if expected in message else f"; got {message!r}"))

answered = ("system-map.yaml", "    status: asked\n    recommend: Close the request after three days, free the days and tell her.",
            "    status: answered\n    answer: Agreed\n    change: W3 closes after three days.")
ALL = "walked: [W1, W2, W3, W4, W5, W6, W7]"
LAST = "  - {n: 8, by: agent, over: actors, " + ALL + ', note: "Read every row again. Closed now has a reason for both people."}\n'


def with_rounds(extra: str) -> tuple[str, str, str]:
    return ("system-map.yaml", LAST, LAST + extra)


message, left = outcome([answered, with_rounds("  - {n: 9, by: partner, over: mockup, " + ALL + ", note: Used it as staff.}\n")])
check(not message and not left, f"an answered, partner-walked design has nothing left {message or left or ''}")

message, left = outcome([("system-map.yaml", "  - id: G7\n    round: 4", "  - id: G7\n    round: 7"),
                         ("system-map.yaml", "    status: for-users", "    status: reworked\n    change: One list per person.")])
check(any("look over the mockup again" in item for item in left), "a flaw the mockup showed asks for the mockup again")
check(any("look over the map again" in item for item in left), "a flaw the mockup showed asks for the map again")
check(not any("actor table again" in item for item in left), "a view looked over after that flaw still counts")

message, left = outcome([("system-map.yaml", LAST, "")])
check(any("look over the actor table again" in item for item in left), "the actor table must be looked over after the last change")

message, left = outcome([("system-map.yaml", '  - {state: Offered, who: staff, note: "See it in the list. Nothing to do: the borrower acts next."}\n', "")])
check(any("what staff can do while a case is Offered" in item for item in left), "a person without an answer for a state is reported")

message, left = outcome([("mockup.html", "<div id=\"then\"", '<section data-screen="extra" data-role="Borrower"></section>\n  <div id="then"')])
check(any("'extra' is on no walkthrough" in item for item in left), "a screen the map does not know is reported")

if failures:
    sys.exit(f"{len(failures)} failed")
print("all passed")
