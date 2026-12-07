"""Carbon calculation & emission factor reference routes."""

from flask import Blueprint, current_app, g, request
from pydantic import ValidationError

from app.config.emission_factors import list_emission_factors
from app.models.schemas import CalculationPreviewRequest
from app.services.analytics_service import compute_analytics_summary
from app.services.carbon_calculator import CalculationError, calculate_emissions
from app.services.carbon_interface_service import CarbonInterfaceService
from app.utils.auth_middleware import require_auth
from app.utils.responses import error_response, success_response

calc_bp = Blueprint("calculations", __name__, url_prefix="/api/calculations")


@calc_bp.get("/factors")
def get_factors():
    category = request.args.get("category")
    factors = list_emission_factors(category=category or None)
    return success_response(data={"factors": factors, "count": len(factors)})


def _handle_calculation(forced_category: str | None = None):
    body = request.get_json(silent=True) or {}
    if forced_category:
        body["category"] = forced_category
    try:
        payload = CalculationPreviewRequest.model_validate(body)
    except ValidationError as exc:
        return error_response("Validation failed.", status=400, details=exc.errors())

    try:
        result = calculate_emissions(
            category=payload.category,
            activity_type=payload.activity_type,
            quantity=payload.quantity,
            unit=payload.unit,
        )
    except CalculationError as exc:
        return error_response(str(exc), status=400)

    external = None
    if payload.verify_external:
        ci = CarbonInterfaceService()
        external = ci.estimate_emission(
            category=payload.category,
            activity_type=payload.activity_type,
            quantity=payload.quantity,
            unit=payload.unit,
            metadata=payload.metadata,
        )

    return success_response(data={"calculation": result, "external_estimate": external})


@calc_bp.post("/preview")
@require_auth
def preview_calculation():
    return _handle_calculation()


@calc_bp.post("/transportation")
@require_auth
def calc_transportation():
    return _handle_calculation("transportation")


@calc_bp.post("/food")
@require_auth
def calc_food():
    return _handle_calculation("food")


@calc_bp.post("/energy")
@require_auth
def calc_energy():
    return _handle_calculation("energy")


@calc_bp.get("/summary")
@require_auth
def emission_summary():
    store = current_app.extensions["data_store"]
    summary = compute_analytics_summary(store, g.user_id, days=30)
    return success_response(data=summary)
