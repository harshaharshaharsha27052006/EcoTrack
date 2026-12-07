"""Carbon budget management routes."""

from flask import Blueprint, current_app, g, request
from pydantic import ValidationError

from app.models.schemas import BudgetRequest
from app.services.achievement_service import evaluate_achievements
from app.services.budget_service import evaluate_budget_progress, get_all_budget_progress, get_period_bounds
from app.utils.auth_middleware import require_auth
from app.utils.responses import error_response, success_response

budget_bp = Blueprint("budgets", __name__, url_prefix="/api/budgets")


@budget_bp.get("")
@require_auth
def get_budgets():
    store = current_app.extensions["data_store"]
    progress = get_all_budget_progress(store, g.user_id)
    return success_response(data={"budgets": progress})


@budget_bp.get("/<period>")
@require_auth
def get_budget_by_period(period: str):
    if period not in ("daily", "weekly", "monthly"):
        return error_response("Period must be daily, weekly, or monthly.", status=400)
    store = current_app.extensions["data_store"]
    activities = store.list_activities(user_id=g.user_id)
    budget = store.get_budget(g.user_id, period)
    progress = evaluate_budget_progress(budget, activities, period)
    return success_response(data={"budget": progress})


@budget_bp.post("")
@require_auth
def create_or_update_budget():
    try:
        payload = BudgetRequest.model_validate(request.get_json(silent=True) or {})
    except ValidationError as exc:
        return error_response("Invalid budget data.", status=400, details=exc.errors())

    store = current_app.extensions["data_store"]
    start_s, end_s, _, _ = get_period_bounds(payload.period)
    record = store.upsert_budget(
        user_id=g.user_id,
        period=payload.period,
        budget_data={
            "amount_kg": round(payload.amount_kg, 2),
            "unit": "kg CO2e",
            "start_date": payload.start_date or start_s,
            "end_date": end_s,
        },
    )
    evaluate_achievements(store, g.user_id)
    progress = get_all_budget_progress(store, g.user_id)
    return success_response(
        data={"budget": record, "budgets": progress},
        message=f"{payload.period.capitalize()} carbon budget saved.",
    )


@budget_bp.put("/<period>")
@require_auth
def update_budget_by_period(period: str):
    if period not in ("daily", "weekly", "monthly"):
        return error_response("Period must be daily, weekly, or monthly.", status=400)
    body = request.get_json(silent=True) or {}
    body["period"] = period
    try:
        payload = BudgetRequest.model_validate(body)
    except ValidationError as exc:
        return error_response("Invalid budget data.", status=400, details=exc.errors())

    store = current_app.extensions["data_store"]
    start_s, end_s, _, _ = get_period_bounds(period)
    record = store.upsert_budget(
        user_id=g.user_id,
        period=period,
        budget_data={
            "amount_kg": round(payload.amount_kg, 2),
            "unit": "kg CO2e",
            "start_date": payload.start_date or start_s,
            "end_date": end_s,
        },
    )
    evaluate_achievements(store, g.user_id)
    progress = get_all_budget_progress(store, g.user_id)
    return success_response(
        data={"budget": record, "budgets": progress},
        message=f"{period.capitalize()} carbon budget updated.",
    )
