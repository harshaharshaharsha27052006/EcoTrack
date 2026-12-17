"""AI-powered sustainability recommendation routes (Groq)."""

from flask import Blueprint, current_app, g
from app.services.groq_service import generate_ai_recommendations
from app.utils.auth_middleware import require_auth
from app.utils.rate_limiter import limit_requests
from app.utils.responses import success_response

recommendation_bp = Blueprint("recommendations", __name__, url_prefix="/api/recommendations")


@recommendation_bp.post("/generate")
@require_auth
@limit_requests(max_requests=10, window_seconds=60)
def generate_recommendations():
    store = current_app.extensions["data_store"]
    result = generate_ai_recommendations(store, g.user_id)
    status_code = 200 if result["status"] in ("generated", "not_configured") else 502
    return success_response(
        data=result,
        message=result.get("message", "AI recommendations generated."),
        status=status_code,
    )


@recommendation_bp.get("")
@require_auth
def get_recommendation_history():
    store = current_app.extensions["data_store"]
    history = store.list_recommendations(g.user_id, limit=10)
    return success_response(data={"history": history, "count": len(history)})
