"""Ports the use cases own: what they need from outside, in their own words."""

from typing import Protocol

from ..core.policy import Approval, Item


class ItemStore(Protocol):
    """Where items and their approvals are kept."""

    def load(self, item_id: int) -> Item | None:
        """Return the item, or None when no item has this id."""
        ...

    def save_approval(self, item: Item, approval: Approval) -> bool:
        """Write `item` and `approval` in one transaction.

        The write applies only while the stored version equals
        `approval.approved_version`. Returns False, and writes nothing,
        when it does not.
        """
        ...
