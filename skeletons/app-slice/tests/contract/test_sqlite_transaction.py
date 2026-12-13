"""SQLite only: the item update and the approval insert commit together."""

import sqlite3
from contextlib import closing
from dataclasses import replace

import pytest

from app.core.policy import Approval, ItemStatus


def test_failed_approval_insert_rolls_back_the_item_update(
    sqlite_store, sqlite_seed, sqlite_approvals, db_path
):
    item = sqlite_seed("submitter")
    with closing(sqlite3.connect(db_path)) as conn:
        conn.execute(
            "CREATE TRIGGER refuse_approval BEFORE INSERT ON approvals "
            "BEGIN SELECT RAISE(ABORT, 'refused'); END"
        )
    approved = replace(item, status=ItemStatus.APPROVED, version=2)

    with pytest.raises(sqlite3.IntegrityError):
        sqlite_store.save_approval(approved, Approval(item.id, "approver", 1))

    assert sqlite_store.load(item.id) == item
    assert sqlite_approvals(item.id) == []
