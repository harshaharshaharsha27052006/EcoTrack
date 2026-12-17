"""Historical emission analytics routes."""

from flask import Blueprint, current_app, g, request
from app.services.analytics_service import compute_analytics_summary
from app.utils.auth_middleware import require_auth
from app.utils.responses import success_response

analytics_bp = Blueprint("analytics", __name__, url_prefix="/api/analytics")


@analytics_bp.get("/summary")
@require_auth
def analytics_summary():
    try:
        days = int(request.args.get("days", 30))
        days = max(7, min(days, 365))
    except ValueError:
        days = 30
    store = current_app.extensions["data_store"]
    data = compute_analytics_summary(store, g.user_id, days=days)
    return success_response(data=data)


@analytics_bp.get("/categories")
@require_auth
def analytics_categories():
    store = current_app.extensions["data_store"]
    data = compute_analytics_summary(store, g.user_id, days=30)
    return success_response(
        data={
            "category_totals": data["category_totals"],
            "category_breakdown": data["category_breakdown"],
            "total_emissions_kg": data["total_emissions_kg"],
        }
    )


@analytics_bp.get("/trends")
@require_auth
def analytics_trends():
    try:
        days = int(request.args.get("days", 30))
        days = max(7, min(days, 365))
    except ValueError:
        days = 30
    store = current_app.extensions["data_store"]
    data = compute_analytics_summary(store, g.user_id, days=days)
    return success_response(
        data={
            "daily_trends": data["daily_trends"],
            "weekly_trends": data["weekly_trends"],
        }
    )
