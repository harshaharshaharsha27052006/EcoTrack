"""Authentication & JWT/Firebase token verification middleware."""

from datetime import datetime, timedelta, timezone
from functools import wraps
import jwt
from flask import current_app, g, request

from app.config.settings import get_settings
from app.utils.responses import error_response


def create_access_token(user_id: str, email: str) -> str:
    """Issue a signed HS256 JWT token for local/hybrid authentication."""
    settings = get_settings()
    now = datetime.now(timezone.utc)
    payload = {
        "sub": user_id,
        "email": email,
        "iat": now,
        "exp": now + timedelta(days=7),
    }
    return jwt.encode(payload, settings.secret_key, algorithm="HS256")


def decode_access_token(token: str) -> dict:
    """Verify and decode an HS256 JWT token."""
    settings = get_settings()
    return jwt.decode(token, settings.secret_key, algorithms=["HS256"])


def require_auth(fn):
    """Protect routes by verifying Bearer token (Firebase ID token or EcoTrack JWT)."""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return error_response("Missing or invalid Authorization header.", status=401)

        token = auth_header.split(" ", 1)[1].strip()
        if not token:
            return error_response("Empty authentication token.", status=401)

        store = current_app.extensions["data_store"]

        # 1. Try EcoTrack signed JWT first
        try:
            claims = decode_access_token(token)
            g.user_id = claims["sub"]
            g.user_email = claims.get("email", "")
            return fn(*args, **kwargs)
        except jwt.PyJWTError:
            pass

        # 2. Try Firebase ID token if Firebase Admin is configured
        if store.firebase_enabled:
            try:
                decoded = store.verify_firebase_token(token)
                g.user_id = decoded["uid"]
                g.user_email = decoded.get("email", "")
                return fn(*args, **kwargs)
            except Exception:
                return error_response("Invalid or expired Firebase ID token.", status=401)

        return error_response("Invalid or expired authentication token.", status=401)

    return wrapper
