"""ApproveHeldItem against the fake store: success, and each named error."""

import pytest

from app.core.policy import Approval, Decision, ItemStatus, User
from app.use_cases.approve_held_item import (
    ApprovalRefusedError,
    ApproveHeldItem,
    ItemNotFoundError,
    VersionConflictError,
)

APPROVER = User(name="approver", is_approver=True)


def test_approves_held_item_and_records_the_approval(fake_store):
    item = fake_store.add_held_item("submitter")

    saved = ApproveHeldItem(fake_store).run(item.id, 1, APPROVER)

    assert saved.status is ItemStatus.APPROVED
    assert saved.version == 2
    assert fake_store.load(item.id) == saved
    assert fake_store.approvals(item.id) == [Approval(item.id, "approver", 1)]


def test_unknown_item_raises_not_found(fake_store):
    with pytest.raises(ItemNotFoundError):
        ApproveHeldItem(fake_store).run(999, 1, APPROVER)


def test_refusal_names_the_decision_and_writes_nothing(fake_store):
    item = fake_store.add_held_item("approver")

    with pytest.raises(ApprovalRefusedError) as refused:
        ApproveHeldItem(fake_store).run(item.id, 1, APPROVER)

    assert refused.value.decision is Decision.OWN_ITEM
    assert fake_store.load(item.id) == item
    assert fake_store.approvals(item.id) == []


def test_stale_version_raises_conflict_and_writes_nothing(fake_store):
    item = fake_store.add_held_item("submitter")

    with pytest.raises(VersionConflictError):
        ApproveHeldItem(fake_store).run(item.id, 7, APPROVER)

    assert fake_store.load(item.id) == item
    assert fake_store.approvals(item.id) == []
