"""Shared fixtures: an in-memory fake store and a SQLite store.

The contract tests hold the fake to the same cases as the SQLite store, so
unit tests that use it test against real store behaviour. Seeding items and
reading approvals back are test-side helpers: the port has no such methods,
and production code never calls them.
"""

import sqlite3
from collections.abc import Callable
from contextlib import closing
from pathlib import Path

import pytest

from app.adapters.database.sqlite_store import SqliteItemStore
from app.core.policy import Approval, Item, ItemStatus


class InMemoryItemStore:
    """Fake ItemStore, plus the seed and approvals helpers the tests need."""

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


@pytest.fixture
def db_path(tmp_path) -> Path:
    return tmp_path / "app.db"


@pytest.fixture
def sqlite_store(db_path) -> SqliteItemStore:
    store = SqliteItemStore(db_path)
    store.create_schema()
    return store


@pytest.fixture
def sqlite_seed(sqlite_store, db_path) -> Callable[[str], Item]:
    """Insert a held item at version 1, as another use case would."""

    def add_held_item(submitted_by: str) -> Item:
        with closing(sqlite3.connect(db_path)) as conn, conn:
            cursor = conn.execute(
                "INSERT INTO items (status, version, submitted_by) VALUES (?, 1, ?)",
                (ItemStatus.HELD.value, submitted_by),
            )
        assert cursor.lastrowid is not None
        return Item(
            id=cursor.lastrowid,
            status=ItemStatus.HELD,
            version=1,
            submitted_by=submitted_by,
        )

    return add_held_item


@pytest.fixture
def sqlite_approvals(sqlite_store, db_path) -> Callable[[int], list[Approval]]:
    """Read an item's approval rows back, oldest first."""

    def approvals(item_id: int) -> list[Approval]:
        with closing(sqlite3.connect(db_path)) as conn:
            rows = conn.execute(
                "SELECT item_id, approved_by, approved_version FROM approvals "
                "WHERE item_id = ? ORDER BY rowid",
                (item_id,),
            ).fetchall()
        return [Approval(*row) for row in rows]

    return approvals
