"""Integration tests for Auth, Activities CRUD, Analytics, and User Isolation."""

from datetime import date


def test_health_endpoint(client):
    resp = client.get("/api/health")
    assert resp.status_code == 200
    body = resp.get_json()
    assert body["success"] is True
    assert body["data"]["status"] == "healthy"


def test_unauthorized_access_blocked(client):
    resp = client.get("/api/activities")
    assert resp.status_code == 401


def test_activity_crud_and_analytics_consistency(client, auth_headers):
    today = date.today().isoformat()

    # Create 3 activities across categories
    r1 = client.post(
        "/api/activities",
        headers=auth_headers,
        json={
            "category": "transportation",
            "activity_type": "car_petrol",
            "quantity": 10,
            "unit": "km",
            "activity_date": today,
            "notes": "Morning commute",
        },
    )
    assert r1.status_code == 201
    act1_id = r1.get_json()["data"]["activity"]["id"]
    assert r1.get_json()["data"]["activity"]["co2e_kg"] == 1.71

    r2 = client.post(
        "/api/activities",
        headers=auth_headers,
        json={
            "category": "food",
            "activity_type": "vegetarian_meal",
            "quantity": 2,
            "unit": "serving",
            "activity_date": today,
        },
    )
    assert r2.status_code == 201
    assert r2.get_json()["data"]["activity"]["co2e_kg"] == 1.7

    r3 = client.post(
        "/api/activities",
        headers=auth_headers,
        json={
            "category": "energy",
            "activity_type": "electricity",
            "quantity": 5,
            "unit": "kwh",
            "activity_date": today,
        },
    )
    assert r3.status_code == 201
    assert r3.get_json()["data"]["activity"]["co2e_kg"] == 3.58

    # Verify analytics totals match sum(1.71 + 1.70 + 3.58) = 6.99
    analytics = client.get("/api/analytics/summary?days=14", headers=auth_headers).get_json()["data"]
    assert analytics["activity_count"] == 3
    assert analytics["total_emissions_kg"] == 6.99
    assert analytics["today_emissions_kg"] == 6.99

    # Update first activity to 20 km -> 3.42 kg
    upd = client.put(
        f"/api/activities/{act1_id}",
        headers=auth_headers,
        json={"quantity": 20},
    )
    assert upd.status_code == 200
    assert upd.get_json()["data"]["activity"]["co2e_kg"] == 3.42

    # Filter by category
    food_list = client.get("/api/activities?category=food", headers=auth_headers).get_json()["data"]
    assert food_list["count"] == 1

    # Delete first activity
    dele = client.delete(f"/api/activities/{act1_id}", headers=auth_headers)
    assert dele.status_code == 200

    # Verify remaining total = 1.70 + 3.58 = 5.28
    analytics_after = client.get("/api/analytics/summary", headers=auth_headers).get_json()["data"]
    assert analytics_after["activity_count"] == 2
    assert analytics_after["total_emissions_kg"] == 5.28


def test_invalid_activity_rejected(client, auth_headers):
    resp = client.post(
        "/api/activities",
        headers=auth_headers,
        json={
            "category": "transportation",
            "activity_type": "car_petrol",
            "quantity": -10,
            "unit": "km",
            "activity_date": "2026-12-04",
        },
    )
    assert resp.status_code == 400


def test_user_data_isolation(client, auth_headers):
    today = date.today().isoformat()
    created = client.post(
        "/api/activities",
        headers=auth_headers,
        json={
            "category": "food",
            "activity_type": "vegan_meal",
            "quantity": 1,
            "unit": "serving",
            "activity_date": today,
        },
    ).get_json()["data"]["activity"]

    # Register second user
    r2 = client.post(
        "/api/auth/register",
        json={
            "name": "Second User",
            "email": "second@ecotrack.dev",
            "password": "password123",
        },
    )
    user2_headers = {"Authorization": f"Bearer {r2.get_json()['data']['token']}"}

    # User 2 must see 0 activities and 404 on user 1's activity ID
    assert client.get("/api/activities", headers=user2_headers).get_json()["data"]["count"] == 0
    assert client.get(f"/api/activities/{created['id']}", headers=user2_headers).status_code == 404
