"""The HTTP edge on a temporary SQLite file: one success, each error mapping."""

import pytest
from fastapi.testclient import TestClient

from app.main import build_app, create_app

APPROVER = {"X-User": "approver", "X-Approver": "true"}
VIEWER = {"X-User": "viewer"}
SUBMITTER = {"X-User": "submitter", "X-Approver": "true"}


@pytest.fixture
def client(sqlite_store):
    return TestClient(create_app(sqlite_store))


def test_approve_returns_the_saved_item(client, sqlite_seed):
    item = sqlite_seed("submitter")

    response = client.post(
        f"/items/{item.id}/approve", json={"version": 1}, headers=APPROVER
    )

    assert response.status_code == 200
    assert response.json() == {"id": item.id, "status": "approved", "version": 2}


@pytest.mark.parametrize(
    ("headers", "version", "status", "detail"),
    [
        (APPROVER, 7, 409, "version_conflict"),
        (VIEWER, 1, 403, "not_approver"),
        (SUBMITTER, 1, 403, "own_item"),
    ],
)
def test_errors_map_to_status_and_code(
    client, sqlite_seed, headers, version, status, detail
):
    item = sqlite_seed("submitter")

    response = client.post(
        f"/items/{item.id}/approve", json={"version": version}, headers=headers
    )

    assert response.status_code == status
    assert response.json() == {"detail": detail}


def test_unknown_item_is_404(client):
    response = client.post("/items/999/approve", json={"version": 1}, headers=APPROVER)

    assert response.status_code == 404
    assert response.json() == {"detail": "not_found"}


def test_second_approval_is_409_not_held(client, sqlite_seed):
    item = sqlite_seed("submitter")
    client.post(f"/items/{item.id}/approve", json={"version": 1}, headers=APPROVER)

    response = client.post(
        f"/items/{item.id}/approve", json={"version": 2}, headers=APPROVER
    )

    assert response.status_code == 409
    assert response.json() == {"detail": "not_held"}


def test_missing_body_is_422(client, sqlite_seed):
    item = sqlite_seed("submitter")

    response = client.post(f"/items/{item.id}/approve", headers=APPROVER)

    assert response.status_code == 422


def test_build_app_wires_sqlite_at_the_configured_path(tmp_path, monkeypatch):
    monkeypatch.setenv("APP_DB_PATH", str(tmp_path / "configured.db"))

    response = TestClient(build_app()).post(
        "/items/1/approve", json={"version": 1}, headers=APPROVER
    )

    assert (tmp_path / "configured.db").exists()
    assert response.status_code == 404
