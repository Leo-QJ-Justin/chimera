"""Approve a held item: load it, apply the approval rule, save the approval."""

from dataclasses import dataclass, replace

from ..core.policy import Approval, Decision, Item, ItemStatus, User, can_approve
from .ports import ItemStore


class ItemNotFoundError(Exception):
    """No item has the requested id."""


class ApprovalRefusedError(Exception):
    """The approval rule refused the action; `decision` names the reason."""

    def __init__(self, decision: Decision) -> None:
        super().__init__(decision.value)
        self.decision = decision


class VersionConflictError(Exception):
    """The stored item is not at the version the caller saw."""


@dataclass(frozen=True)
class ApproveHeldItem:
    """One user approves one held item at the version they saw."""

    store: ItemStore

    def run(self, item_id: int, version: int, user: User) -> Item:
        """Approve the item and return it as saved.

        Raises:
            ItemNotFoundError: no item has `item_id`.
            ApprovalRefusedError: the rule refused the approval.
            VersionConflictError: the stored version is not `version`.
        """
        item = self.store.load(item_id)
        if item is None:
            raise ItemNotFoundError(item_id)
        decision = can_approve(item, user)
        if decision is not Decision.ALLOWED:
            raise ApprovalRefusedError(decision)
        approved = replace(item, status=ItemStatus.APPROVED, version=version + 1)
        approval = Approval(
            item_id=item.id, approved_by=user.name, approved_version=version
        )
        if not self.store.save_approval(approved, approval):
            raise VersionConflictError(item_id)
        return approved
