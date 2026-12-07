"""System health and integration status routes."""

from datetime import datetime, timezone
from flask import Blueprint, current_app
from app.config.settings import get_settings
from app.services.carbon_interface_service import CarbonInterfaceService
from app.utils.responses import success_response

system_bp = Blueprint("system", __name__, url_prefix="/api")


@system_bp.get("/health")
def health_check():
    store = current_app.extensions["data_store"]
    settings = get_settings()
    ci_service = CarbonInterfaceService()
    return success_response(
        data={
            "status": "healthy",
            "service": "EcoTrack API",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "database": store.get_status(),
            "integrations": {
                "groq_configured": bool(settings.groq_api_key.strip()),
                "groq_model": settings.groq_model,
                "carbon_interface_configured": ci_service.is_configured,
            },
        },
        message="EcoTrack backend is running.",
    )


@system_bp.get("/status")
def system_status():
    return health_check()
