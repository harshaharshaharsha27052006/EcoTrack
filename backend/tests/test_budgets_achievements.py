"""Tests for Carbon Budgets and Achievement Evaluation."""

from datetime import date, timedelta


def test_carbon_budget_states(client, auth_headers):
    today = date.today().isoformat()

    # Set daily budget = 10 kg
    b_resp = client.post(
        "/api/budgets",
        headers=auth_headers,
        json={"period": "daily", "amount_kg": 10.0},
    )
    assert b_resp.status_code == 200
    daily = b_resp.get_json()["data"]["budgets"]["daily"]
    assert daily["status"] == "Within Budget"
    assert daily["remaining_budget_kg"] == 10.0

    # Log 50 km petrol car = 8.55 kg -> 85.5% -> Approaching Budget Limit
    client.post(
        "/api/activities",
        headers=auth_headers,
        json={
            "category": "transportation",
            "activity_type": "car_petrol",
            "quantity": 50,
            "unit": "km",
            "activity_date": today,
        },
    )
    daily = client.get("/api/budgets/daily", headers=auth_headers).get_json()["data"]["budget"]
    assert daily["usage_percentage"] == 85.5
    assert daily["status"] == "Approaching Budget Limit"

    # Log another 20 km petrol car = +3.42 kg -> 11.97 kg -> Budget Exceeded
    client.post(
        "/api/activities",
        headers=auth_headers,
        json={
            "category": "transportation",
            "activity_type": "car_petrol",
            "quantity": 20,
            "unit": "km",
            "activity_date": today,
        },
    )
    daily = client.get("/api/budgets/daily", headers=auth_headers).get_json()["data"]["budget"]
    assert daily["status"] == "Budget Exceeded"
    assert daily["remaining_budget_kg"] == -1.97


def test_achievements_unlock_only_on_real_conditions(client, auth_headers):
    # Initially 0 unlocked
    ach0 = client.get("/api/achievements", headers=auth_headers).get_json()["data"]
    assert ach0["unlocked_count"] == 0

    # Log 3 consecutive days of green commute (metro)
    today = date.today()
    for offset in (0, 1, 2):
        d = (today - timedelta(days=offset)).isoformat()
        client.post(
            "/api/activities",
            headers=auth_headers,
            json={
                "category": "transportation",
                "activity_type": "metro",
                "quantity": 10,
                "unit": "km",
                "activity_date": d,
            },
        )

    ach = client.get("/api/achievements", headers=auth_headers).get_json()["data"]
    unlocked_ids = {b["id"] for b in ach["unlocked_badges"]}
    assert "first_step" in unlocked_ids
    assert "consistent_tracker" in unlocked_ids
    assert "green_commuter" in unlocked_ids
    assert "eco_foodie" not in unlocked_ids
