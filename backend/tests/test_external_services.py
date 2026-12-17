"""Tests for Groq AI and Carbon Interface external service handling."""

from unittest.mock import patch, MagicMock
from app.services.carbon_interface_service import CarbonInterfaceService


def test_groq_graceful_when_unconfigured(client, auth_headers, monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "")
    resp = client.post("/api/recommendations/generate", headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()["data"]
    assert data["ai_connected"] is False
    assert data["status"] == "not_configured"


def test_carbon_interface_unconfigured(monkeypatch):
    monkeypatch.setenv("CARBON_INTERFACE_API_KEY", "")
    ci = CarbonInterfaceService()
    res = ci.estimate_emission("energy", "electricity", 100, "kwh", {"country": "us"})
    assert res["configured"] is False
    assert res["status"] == "not_configured"


def test_carbon_interface_unsupported_india_electricity(monkeypatch):
    monkeypatch.setenv("CARBON_INTERFACE_API_KEY", "dummy-key")
    ci = CarbonInterfaceService()
    res = ci.estimate_emission("energy", "electricity", 100, "kwh", {"country": "in"})
    assert res["configured"] is True
    assert res["supported"] is False
    assert res["status"] == "unsupported_region"


def test_carbon_interface_mocked_success(monkeypatch):
    monkeypatch.setenv("CARBON_INTERFACE_API_KEY", "dummy-key")
    ci = CarbonInterfaceService()
    mock_resp = MagicMock()
    mock_resp.status_code = 201
    mock_resp.json.return_value = {
        "data": {
            "id": "est-123",
            "attributes": {"carbon_kg": 42.5, "carbon_g": 42500, "estimated_at": "2026-12-04T00:00:00Z"},
        }
    }
    with patch("app.services.carbon_interface_service.requests.post", return_value=mock_resp):
        res = ci.estimate_emission("energy", "electricity", 100, "kwh", {"country": "us", "state": "ca"})
        assert res["status"] == "verified"
        assert res["carbon_kg"] == 42.5
