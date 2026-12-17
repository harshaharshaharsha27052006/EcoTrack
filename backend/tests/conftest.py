"""Pytest fixtures for EcoTrack backend tests."""

import os
import pytest
from app import create_app


@pytest.fixture()
def app(tmp_path):
    store_file = os.path.join(str(tmp_path), "test_store.json")
    flask_app = create_app(local_store_path=store_file)
    flask_app.config["TESTING"] = True
    return flask_app


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def auth_headers(client):
    resp = client.post(
        "/api/auth/register",
        json={
            "name": "Test User",
            "email": "testuser@ecotrack.dev",
            "password": "securepassword123",
            "location": "India",
        },
    )
    assert resp.status_code == 201
    token = resp.get_json()["data"]["token"]
    return {"Authorization": f"Bearer {token}"}
