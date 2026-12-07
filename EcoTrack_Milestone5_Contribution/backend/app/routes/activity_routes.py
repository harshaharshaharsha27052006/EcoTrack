"""Daily habit & activity logging CRUD routes."""

from flask import Blueprint, current_app, g, request
from pydantic import ValidationError

from app.models.schemas import ActivityCreateRequest, ActivityUpdateRequest
from app.services.achievement_service import evaluate_achievements
from app.services.carbon_calculator import CalculationError, calculate_emissions
from app.services.carbon_interface_service import CarbonInterfaceService
from app.utils.auth_middleware import require_auth
from app.utils.responses import error_response, success_response

activity_bp = Blueprint("activities", __name__, url_prefix="/api/activities")


@activity_bp.post("")
@require_auth
def create_activity():
    try:
        payload = ActivityCreateRequest.model_validate(request.get_json(silent=True) or {})
    except ValidationError as exc:
        return error_response("Invalid activity input.", status=400, details=exc.errors())

    try:
        calc = calculate_emissions(
            category=payload.category,
            activity_type=payload.activity_type,
            quantity=payload.quantity,
            unit=payload.unit,
        )
    except CalculationError as exc:
        return error_response(str(exc), status=400)

    external_estimate = None
    if payload.verify_external:
        ci_service = CarbonInterfaceService()
        external_estimate = ci_service.estimate_emission(
            category=payload.category,
            activity_type=payload.activity_type,
            quantity=payload.quantity,
            unit=payload.unit,
            metadata=payload.metadata,
        )

    store = current_app.extensions["data_store"]
    record = store.create_activity(
        user_id=g.user_id,
        activity_data={
            **calc,
            "activity_date": payload.activity_date,
            "notes": payload.notes or "",
            "metadata": payload.metadata or {},
            "external_estimate": external_estimate,
        },
    )

    achievements_summary = evaluate_achievements(store, g.user_id)
    return success_response(
        data={
            "activity": record,
            "unlocked_badges_count": achievements_summary["unlocked_count"],
        },
        message="Activity logged and emissions calculated.",
        status=201,
    )


@activity_bp.get("")
@require_auth
def list_activities():
    category = request.args.get("category")
    start_date = request.args.get("start_date")
    end_date = request.args.get("end_date")

    store = current_app.extensions["data_store"]
    activities = store.list_activities(
        user_id=g.user_id,
        category=category or None,
        start_date=start_date or None,
        end_date=end_date or None,
    )
    total_co2e = round(sum(float(a.get("co2e_kg", 0.0)) for a in activities), 4)
    return success_response(
        data={
            "activities": activities,
            "count": len(activities),
            "total_co2e_kg": total_co2e,
        }
    )


@activity_bp.get("/<activity_id>")
@require_auth
def get_activity(activity_id: str):
    store = current_app.extensions["data_store"]
    activity = store.get_activity(g.user_id, activity_id)
    if not activity:
        return error_response("Activity not found.", status=404)
    return success_response(data={"activity": activity})


@activity_bp.put("/<activity_id>")
@require_auth
def update_activity(activity_id: str):
    store = current_app.extensions["data_store"]
    existing = store.get_activity(g.user_id, activity_id)
    if not existing:
        return error_response("Activity not found.", status=404)

    try:
        payload = ActivityUpdateRequest.model_validate(request.get_json(silent=True) or {})
    except ValidationError as exc:
        return error_response("Invalid update payload.", status=400, details=exc.errors())

    updates = payload.model_dump(exclude_none=True)
    if not updates:
        return error_response("No fields provided for update.", status=400)

    new_category = updates.get("category", existing["category"])
    new_type = updates.get("activity_type", existing["activity_type"])
    new_qty = updates.get("quantity", existing["input_quantity"])
    new_unit = updates.get("unit", existing["input_unit"])

    try:
        calc = calculate_emissions(
            category=new_category,
            activity_type=new_type,
            quantity=float(new_qty),
            unit=new_unit,
        )
    except CalculationError as exc:
        return error_response(str(exc), status=400)

    merged_updates = {
        **calc,
        "activity_date": updates.get("activity_date", existing["activity_date"]),
        "notes": updates.get("notes", existing.get("notes", "")),
        "metadata": updates.get("metadata", existing.get("metadata", {})),
    }

    updated = store.update_activity(g.user_id, activity_id, merged_updates)
    evaluate_achievements(store, g.user_id)
    return success_response(
        data={"activity": updated},
        message="Activity updated successfully.",
    )


@activity_bp.delete("/<activity_id>")
@require_auth
def delete_activity(activity_id: str):
    store = current_app.extensions["data_store"]
    deleted = store.delete_activity(g.user_id, activity_id)
    if not deleted:
        return error_response("Activity not found.", status=404)
    evaluate_achievements(store, g.user_id)
    return success_response(message="Activity deleted successfully.")
