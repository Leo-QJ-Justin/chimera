"""HTTP delivery edge: parse the request, call one use case, map the result."""

from typing import Annotated

from fastapi import APIRouter, Depends, Header, HTTPException
from pydantic import BaseModel

from ...core.policy import Decision, User
from ...use_cases.approve_held_item import (
    ApprovalRefusedError,
    ApproveHeldItem,
    ItemNotFoundError,
    VersionConflictError,
)

# 409 when the item's state is the reason, 403 when the user is.
REFUSAL_STATUS = {
    Decision.NOT_HELD: 409,
    Decision.NOT_APPROVER: 403,
    Decision.OWN_ITEM: 403,
}


class ApproveRequest(BaseModel):
    """Body of an approve request: the item version the approver saw."""

    version: int


class ItemResponse(BaseModel):
    """The item as saved."""

    id: int
    status: str
    version: int


def user_from_headers(
    x_user: Annotated[str, Header()],
    x_approver: Annotated[bool, Header()] = False,
) -> User:
    """Build the user from request headers.

    The headers are trusted only because the slice has no identity
    provider. A project replaces this with its authentication adapter.
    """
    return User(name=x_user, is_approver=x_approver)


def build_router(approve: ApproveHeldItem) -> APIRouter:
    """Return the routes for the approve-held-item use case."""
    router = APIRouter()

    @router.post("/items/{item_id}/approve", response_model=ItemResponse)
    def approve_item(
        item_id: int,
        body: ApproveRequest,
        user: Annotated[User, Depends(user_from_headers)],
    ) -> ItemResponse:
        try:
            item = approve.run(item_id, body.version, user)
        except ItemNotFoundError:
            raise HTTPException(404, detail="not_found") from None
        except VersionConflictError:
            raise HTTPException(409, detail="version_conflict") from None
        except ApprovalRefusedError as refused:
            status = REFUSAL_STATUS[refused.decision]
            raise HTTPException(status, detail=refused.decision.value) from None
        return ItemResponse(id=item.id, status=item.status.value, version=item.version)

    return router
