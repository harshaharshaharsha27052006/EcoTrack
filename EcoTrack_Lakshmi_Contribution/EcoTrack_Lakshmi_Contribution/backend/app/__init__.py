"""Flask application factory for EcoTrack."""

import logging
from typing import Optional
from flask import Flask
from flask_cors import CORS

from app.config.settings import get_settings
from app.services.firebase_service import DataStoreService
from app.routes.system_routes import system_bp
from app.routes.auth_routes import auth_bp
from app.routes.activity_routes import activity_bp
from app.routes.calculation_routes import calc_bp
from app.routes.budget_routes import budget_bp
from app.routes.achievement_routes import achievement_bp
from app.routes.recommendation_routes import recommendation_bp
from app.routes.analytics_routes import analytics_bp
from app.utils.responses import error_response


def create_app(local_store_path: Optional[str] = None) -> Flask:
    """Create and configure the EcoTrack Flask application."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )

    app = Flask(__name__)
    settings = get_settings()
    app.config["SECRET_KEY"] = settings.secret_key

    origins = [o.strip() for o in settings.cors_origins.split(",") if o.strip()]
    CORS(
        app,
        resources={r"/api/*": {"origins": origins or "*"}},
        supports_credentials=True,
    )

    # Initialize persistent data store (Firestore or local fallback)
    app.extensions["data_store"] = DataStoreService(local_store_path=local_store_path)

    # Register blueprints
    app.register_blueprint(system_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(activity_bp)
    app.register_blueprint(calc_bp)
    app.register_blueprint(budget_bp)
    app.register_blueprint(achievement_bp)
    app.register_blueprint(recommendation_bp)
    app.register_blueprint(analytics_bp)

    @app.errorhandler(404)
    def not_found(_err):
        return error_response("Endpoint not found.", status=404)

    @app.errorhandler(405)
    def method_not_allowed(_err):
        return error_response("HTTP method not allowed.", status=405)

    @app.errorhandler(500)
    def internal_error(err):
        app.logger.exception("Unhandled server error: %s", err)
        return error_response("An internal server error occurred.", status=500)

    return app
