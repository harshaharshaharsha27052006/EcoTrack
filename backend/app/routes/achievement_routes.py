"""Achievement and badge evaluation routes."""

from flask import Blueprint, current_app, g
from app.services.achievement_service import BADGE_DEFINITIONS, evaluate_achievements
from app.utils.auth_middleware import require_auth
from app.utils.responses import success_response

achievement_bp = Blueprint("achievements", __name__, url_prefix="/api/achievements")


@achievement_bp.get("/available")
def get_available_badges():
    return success_response(data={"badges": BADGE_DEFINITIONS})


@achievement_bp.get("")
@require_auth
def get_user_achievements():
    store = current_app.extensions["data_store"]
    result = evaluate_achievements(store, g.user_id)
    return success_response(data=result)


@achievement_bp.post("/evaluate")
@require_auth
def trigger_achievement_evaluation():
    store = current_app.extensions["data_store"]
    result = evaluate_achievements(store, g.user_id)
    return success_response(data=result, message="Achievements evaluated.")
