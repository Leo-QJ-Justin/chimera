"""The approval rule, as worked cases: one row per rule, plus rule order."""

from dataclasses import replace

import pytest

from app.core.policy import Decision, Item, ItemStatus, User, can_approve

HELD = Item(id=1, status=ItemStatus.HELD, version=1, submitted_by="submitter")
APPROVED = replace(HELD, status=ItemStatus.APPROVED, version=2)
APPROVER = User(name="approver", is_approver=True)
VIEWER = User(name="viewer", is_approver=False)
SUBMITTER_APPROVER = User(name="submitter", is_approver=True)
SUBMITTER_VIEWER = User(name="submitter", is_approver=False)


@pytest.mark.parametrize(
    ("item", "user", "expected"),
    [
        (HELD, APPROVER, Decision.ALLOWED),
        (APPROVED, APPROVER, Decision.NOT_HELD),
        (HELD, VIEWER, Decision.NOT_APPROVER),
        (HELD, SUBMITTER_APPROVER, Decision.OWN_ITEM),
        # Several rules fail: the first in order is the one reported.
        (APPROVED, SUBMITTER_VIEWER, Decision.NOT_HELD),
        (HELD, SUBMITTER_VIEWER, Decision.NOT_APPROVER),
    ],
)
def test_can_approve(item, user, expected):
    assert can_approve(item, user) is expected
