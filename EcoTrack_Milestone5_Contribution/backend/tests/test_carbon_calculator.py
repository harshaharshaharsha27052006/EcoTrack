"""Unit tests for the deterministic Carbon Calculation Engine."""

import pytest
from app.services.carbon_calculator import CalculationError, calculate_emissions


def test_transportation_petrol_car_km():
    res = calculate_emissions("transportation", "car_petrol", 10, "km")
    assert res["co2e_kg"] == 1.71
    assert res["base_unit"] == "km"
    assert res["is_approximate"] is False


def test_transportation_unit_conversion_miles_to_km():
    res = calculate_emissions("transportation", "car_petrol", 10, "miles")
    # 10 miles = 16.0934 km * 0.171 = 2.7519714 -> 2.752
    assert res["base_quantity"] == 16.0934
    assert res["co2e_kg"] == 2.752


def test_zero_emission_walking_and_cycling():
    walk = calculate_emissions("transportation", "walking", 5, "km")
    bike = calculate_emissions("transportation", "bicycle", 12, "km")
    assert walk["co2e_kg"] == 0.0
    assert bike["co2e_kg"] == 0.0


def test_food_vegetarian_and_kg_conversion():
    res_serving = calculate_emissions("food", "vegetarian_meal", 2, "serving")
    assert res_serving["co2e_kg"] == 1.7
    res_kg = calculate_emissions("food", "vegetarian_meal", 1, "kg")
    # 1 kg = 2.5 servings * 0.85 = 2.125
    assert res_kg["co2e_kg"] == 2.125


def test_energy_india_electricity_and_lpg_cylinder():
    elec = calculate_emissions("energy", "electricity", 100, "kwh")
    assert elec["co2e_kg"] == 71.6
    assert "CEA" in elec["factor_source"]

    lpg = calculate_emissions("energy", "lpg", 1, "cylinder")
    # 1 cylinder = 14.2 kg * 2.983 = 42.3586
    assert lpg["co2e_kg"] == 42.3586


def test_zero_quantity_allowed_in_calculator():
    res = calculate_emissions("energy", "electricity", 0, "kwh")
    assert res["co2e_kg"] == 0.0


def test_negative_quantity_raises():
    with pytest.raises(CalculationError):
        calculate_emissions("energy", "electricity", -5, "kwh")


def test_unsupported_unit_raises():
    with pytest.raises(CalculationError):
        calculate_emissions("energy", "electricity", 10, "liters")


def test_unknown_activity_uses_documented_approximate_default():
    res = calculate_emissions("transportation", "hovercraft_custom", 10, "km")
    assert res["is_approximate"] is True
    assert res["calculation_source"] == "local_approximate_default"
    assert res["co2e_kg"] == 1.2
