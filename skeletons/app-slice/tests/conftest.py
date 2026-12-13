"""Shared fixtures: an in-memory fake store.

The contract tests hold the fake to the same cases as the SQLite store, so
unit tests that use it test against real store behaviour.
"""

import pytest

from app.core.policy import Approval, Item, ItemStatus


class InMemoryItemStore:
    """Fake ItemStore, plus the two test-support methods the SQLite store has."""

    def __init__(self) -> None:
        self._items: dict[int, Item] = {}
        self._approvals: list[Approval] = []

    def add_held_item(self, submitted_by: str) -> Item:
        item = Item(
            id=len(self._items) + 1,
            status=ItemStatus.HELD,
            version=1,
            submitted_by=submitted_by,
        )
        self._items[item.id] = item
        return item

    def load(self, item_id: int) -> Item | None:
        return self._items.get(item_id)

    def save_approval(self, item: Item, approval: Approval) -> bool:
        stored = self._items.get(item.id)
        if stored is None or stored.version != approval.approved_version:
            return False
        self._items[item.id] = item
        self._approvals.append(approval)
        return True

    def approvals(self, item_id: int) -> list[Approval]:
        return [a for a in self._approvals if a.item_id == item_id]


@pytest.fixture
def fake_store() -> InMemoryItemStore:
    return InMemoryItemStore()
