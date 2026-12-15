"""Deterministic Carbon Footprint Calculation Engine.

Formula:
    CO2e (kg) = Converted Activity Quantity (in base unit) * Emission Factor (kg CO2e / base unit)
"""

from datetime import datetime, timezone
from typing import Dict, Any
from app.config.emission_factors import (
    EMISSION_FACTORS,
    UNIT_CONVERSIONS,
    get_emission_factor,
)


class CalculationError(ValueError):
    """Raised when calculation inputs or unit conversions are invalid."""


def convert_to_base_unit(quantity: float, unit: str, unit_group: str) -> float:
    """Convert an input quantity from `unit` into the factor's base unit."""
    if quantity < 0:
        raise CalculationError("Activity quantity cannot be negative.")
    normalized_unit = unit.strip().lower()
    group_map = UNIT_CONVERSIONS.get(unit_group, {})
    if normalized_unit not in group_map:
        supported = ", ".join(group_map.keys())
        raise CalculationError(
            f"Unsupported unit '{unit}' for unit group '{unit_group}'. Supported units: {supported}"
        )
    return quantity * group_map[normalized_unit]


def calculate_emissions(
    category: str,
    activity_type: str,
    quantity: float,
    unit: str,
) -> Dict[str, Any]:
    """Calculate deterministic CO2e emissions in kg using documented factors.

    Returns a dictionary containing full audit trail:
    - activity_type, category, input_quantity, input_unit
    - base_quantity, base_unit
    - emission_factor, factor_source, geography, is_approximate
    - co2e_kg, calculation_source, calculated_at
    """
    if quantity < 0:
        raise CalculationError("Quantity must be zero or positive.")

    factor_info = get_emission_factor(activity_type)
    is_fallback_default = False

    if factor_info is None:
        # Use category default approximate factor if specific activity_type is unknown
        fallback_map = {
            "transportation": "other_transport",
            "food": "other_food",
            "energy": "other_energy",
        }
        fallback_key = fallback_map.get(category)
        if not fallback_key:
            raise CalculationError(f"Unknown category '{category}'.")
        factor_info = EMISSION_FACTORS[fallback_key]
        is_fallback_default = True
    elif factor_info["category"] != category:
        raise CalculationError(
            f"Activity type '{activity_type}' belongs to '{factor_info['category']}', not '{category}'."
        )

    base_quantity = convert_to_base_unit(
        quantity=quantity,
        unit=unit,
        unit_group=factor_info["unit_group"],
    )

    co2e_kg = round(base_quantity * factor_info["factor"], 4)

    return {
        "category": category,
        "activity_type": activity_type,
        "label": factor_info["label"],
        "input_quantity": float(quantity),
        "input_unit": unit.strip().lower(),
        "base_quantity": round(base_quantity, 4),
        "base_unit": factor_info["unit"],
        "emission_factor": factor_info["factor"],
        "factor_unit": f"kg CO2e / {factor_info['unit']}",
        "factor_source": factor_info["source"],
        "geography": factor_info["geography"],
        "is_approximate": bool(factor_info["is_approximate"] or is_fallback_default),
        "co2e_kg": co2e_kg,
        "calculation_source": "local_approximate_default"
        if is_fallback_default
        else "local_documented_factor",
        "calculated_at": datetime.now(timezone.utc).isoformat(),
    }
