"""One set of cases, run against the fake and the SQLite store.

A case that passes on one store and fails on the other means the fake no
longer stands in for the real store.
"""

from collections.abc import Callable
from dataclasses import dataclass, replace

import pytest

from app.core.policy import Approval, Item, ItemStatus
from app.use_cases.ports import ItemStore


@dataclass(frozen=True)
class StoreUnderTest:
    """A store plus the test-side helpers that seed it and read it back."""

    store: ItemStore
    add_held_item: Callable[[str], Item]
    approvals: Callable[[int], list[Approval]]


@pytest.fixture(params=["fake", "sqlite"])
def under_test(request) -> StoreUnderTest:
    if request.param == "fake":
        fake = request.getfixturevalue("fake_store")
        return StoreUnderTest(fake, fake.add_held_item, fake.approvals)
    return StoreUnderTest(
        request.getfixturevalue("sqlite_store"),
        request.getfixturevalue("sqlite_seed"),
        request.getfixturevalue("sqlite_approvals"),
    )


def test_unknown_id_loads_as_none(under_test):
    assert under_test.store.load(999) is None


def test_added_item_loads_held_at_version_1(under_test):
    item = under_test.add_held_item("submitter")

    assert under_test.store.load(item.id) == item
    assert item.status is ItemStatus.HELD
    assert item.version == 1


def test_save_at_stored_version_writes_item_and_approval(under_test):
    item = under_test.add_held_item("submitter")
    approved = replace(item, status=ItemStatus.APPROVED, version=2)
    approval = Approval(item.id, "approver", 1)

    assert under_test.store.save_approval(approved, approval) is True
    assert under_test.store.load(item.id) == approved
    assert under_test.approvals(item.id) == [approval]


def test_save_at_other_version_writes_nothing(under_test):
    item = under_test.add_held_item("submitter")
    approved = replace(item, status=ItemStatus.APPROVED, version=8)

    stale = Approval(item.id, "approver", 7)
    assert under_test.store.save_approval(approved, stale) is False
    assert under_test.store.load(item.id) == item
    assert under_test.approvals(item.id) == []


def test_second_save_at_same_version_writes_nothing(under_test):
    item = under_test.add_held_item("submitter")
    approved = replace(item, status=ItemStatus.APPROVED, version=2)
    under_test.store.save_approval(approved, Approval(item.id, "first", 1))

    second = Approval(item.id, "second", 1)
    assert under_test.store.save_approval(approved, second) is False
    assert under_test.approvals(item.id) == [Approval(item.id, "first", 1)]
