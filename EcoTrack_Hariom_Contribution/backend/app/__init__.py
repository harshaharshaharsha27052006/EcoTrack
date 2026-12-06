"""Focused Flask application for Hariom's assigned EcoTrack modules."""

import logging
from typing import Optional

from flask import Flask
from flask_cors import CORS

from app.config.settings import get_settings
from app.services.firebase_service import DataStoreService
from app.routes.auth_routes import auth_bp
from app.routes.activity_routes import activity_bp
from app.routes.recommendation_routes import recommendation_bp
from app.utils.responses import error_response


def create_app(local_store_path: Optional[str] = None) -> Flask:
    """Create a Flask app exposing the relevant contribution endpoints."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )

    app = Flask(__name__)
    settings = get_settings()
    app.config["SECRET_KEY"] = settings.secret_key

    origins = [
        origin.strip()
        for origin in settings.cors_origins.split(",")
        if origin.strip()
    ]

    CORS(
        app,
        resources={r"/api/*": {"origins": origins or "*"}},
        supports_credentials=True,
    )

    app.extensions["data_store"] = DataStoreService(
        local_store_path=local_store_path
    )

    app.register_blueprint(auth_bp)
    app.register_blueprint(activity_bp)
    app.register_blueprint(recommendation_bp)

    @app.errorhandler(404)
    def not_found(_error):
        return error_response("Endpoint not found.", status=404)

    @app.errorhandler(405)
    def method_not_allowed(_error):
        return error_response("HTTP method not allowed.", status=405)

    @app.errorhandler(500)
    def internal_error(error):
        app.logger.exception("Unhandled server error: %s", error)
        return error_response(
            "An internal server error occurred.",
            status=500,
        )

    return app
