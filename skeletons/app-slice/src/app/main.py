"""Composition root: the one place that selects and wires the adapters.

Run: uv run --with uvicorn uvicorn --factory app.main:build_app
"""

import os
from pathlib import Path

from fastapi import FastAPI

from .adapters.api.routes import build_router
from .adapters.database.sqlite_store import SqliteItemStore
from .use_cases.approve_held_item import ApproveHeldItem
from .use_cases.ports import ItemStore

DEFAULT_DB_PATH = "app.db"


def create_app(store: ItemStore) -> FastAPI:
    """Wire the use case to `store` and return the HTTP application."""
    app = FastAPI()
    app.include_router(build_router(ApproveHeldItem(store)))
    return app


def build_app() -> FastAPI:
    """Select the SQLite store at `APP_DB_PATH` and build the application."""
    store = SqliteItemStore(Path(os.environ.get("APP_DB_PATH", DEFAULT_DB_PATH)))
    store.create_schema()
    return create_app(store)
