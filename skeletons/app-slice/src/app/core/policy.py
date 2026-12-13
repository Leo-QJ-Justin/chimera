"""Business rules for approving a held item.

Pure: imports no framework, driver or model SDK. Use cases call
`can_approve`; adapters store `Item` and `Approval` values.
"""

from dataclasses import dataclass
from enum import StrEnum


class ItemStatus(StrEnum):
    """Review state of one item; one value per item at a time."""

    HELD = "held"
    APPROVED = "approved"


@dataclass(frozen=True)
class Item:
    """One submitted item. `version` starts at 1 and rises by 1 on each change."""

    id: int
    status: ItemStatus
    version: int
    submitted_by: str


@dataclass(frozen=True)
class User:
    """The person who asks for an action."""

    name: str
    is_approver: bool


@dataclass(frozen=True)
class Approval:
    """One approval: who approved which version of which item.

    Kept beside the status change for history, because the item row alone
    does not say who approved it.
    """

    item_id: int
    approved_by: str
    approved_version: int


class Decision(StrEnum):
    """Outcome of the approval rule for one item and one user."""

    ALLOWED = "allowed"
    NOT_HELD = "not_held"
    NOT_APPROVER = "not_approver"
    OWN_ITEM = "own_item"


def can_approve(item: Item, user: User) -> Decision:
    """Decide whether `user` may approve `item`.

    Rules run in a fixed order and the first that fails is returned, so a
    caller gets one reason.
    """
    if item.status is not ItemStatus.HELD:
        return Decision.NOT_HELD
    if not user.is_approver:
        return Decision.NOT_APPROVER
    if user.name == item.submitted_by:
        return Decision.OWN_ITEM
    return Decision.ALLOWED
