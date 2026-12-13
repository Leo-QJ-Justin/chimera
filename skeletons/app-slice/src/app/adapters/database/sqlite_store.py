"""SQLite implementation of the ItemStore port, on the standard-library sqlite3.

Tables: `items`, one row per item; `approvals`, one row per successful
approval.
"""

import sqlite3
from contextlib import closing
from pathlib import Path

from ...core.policy import Approval, Item, ItemStatus

SCHEMA = """
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY,
    status TEXT NOT NULL,
    version INTEGER NOT NULL,
    submitted_by TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS approvals (
    item_id INTEGER NOT NULL REFERENCES items(id),
    approved_by TEXT NOT NULL,
    approved_version INTEGER NOT NULL,
    approved_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""


class SqliteItemStore:
    """Items and approvals in one SQLite file.

    Opens a connection per call: sqlite3 refuses a connection used from a
    second thread, and FastAPI runs sync routes on worker threads.
    """

    def __init__(self, path: Path) -> None:
        self._path = path

    def create_schema(self) -> None:
        """Create the tables when they do not exist."""
        with closing(sqlite3.connect(self._path)) as conn:
            conn.executescript(SCHEMA)

    def load(self, item_id: int) -> Item | None:
        """Return the item, or None when no item has this id."""
        with closing(sqlite3.connect(self._path)) as conn:
            row = conn.execute(
                "SELECT id, status, version, submitted_by FROM items WHERE id = ?",
                (item_id,),
            ).fetchone()
        if row is None:
            return None
        return Item(
            id=row[0], status=ItemStatus(row[1]), version=row[2], submitted_by=row[3]
        )

    def save_approval(self, item: Item, approval: Approval) -> bool:
        """Write the item's new status and version and the approval together.

        The UPDATE matches only the version the approver saw, so when two
        approvers act on one item at once, the second writes nothing and
        gets False. This relies on one SQLite file, where writers
        serialize.
        """
        with closing(sqlite3.connect(self._path)) as conn, conn:
            updated = conn.execute(
                "UPDATE items SET status = ?, version = ? WHERE id = ? AND version = ?",
                (item.status.value, item.version, item.id, approval.approved_version),
            ).rowcount
            if updated == 0:
                return False
            conn.execute(
                "INSERT INTO approvals (item_id, approved_by, approved_version) "
                "VALUES (?, ?, ?)",
                (approval.item_id, approval.approved_by, approval.approved_version),
            )
        return True
