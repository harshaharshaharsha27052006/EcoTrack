"""Authentication and user profile management routes."""

import uuid
from flask import Blueprint, current_app, g, request
from pydantic import ValidationError
from werkzeug.security import check_password_hash, generate_password_hash

from app.models.schemas import LoginRequest, ProfileUpdateRequest, RegisterRequest
from app.utils.auth_middleware import create_access_token, require_auth
from app.utils.rate_limiter import limit_requests
from app.utils.responses import error_response, success_response

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


def _sanitize_user(user: dict) -> dict:
    return {k: v for k, v in user.items() if k != "password_hash"}


@auth_bp.post("/register")
@limit_requests(max_requests=20, window_seconds=60)
def register():
    try:
        payload = RegisterRequest.model_validate(request.get_json(silent=True) or {})
    except ValidationError as exc:
        return error_response("Validation failed.", status=400, details=exc.errors())

    store = current_app.extensions["data_store"]
    existing = store.get_user_by_email(payload.email)
    if existing:
        return error_response("An account with this email already exists.", status=409)

    user_id = str(uuid.uuid4())
    user_record = store.create_user(
        user_id=user_id,
        profile_data={
            "name": payload.name.strip(),
            "email": payload.email,
            "password_hash": generate_password_hash(payload.password),
            "location": payload.location or "India",
            "household_size": 1,
            "primary_commute": "public_transit",
            "diet_preference": "mixed",
        },
    )
    token = create_access_token(user_id=user_id, email=payload.email)
    return success_response(
        data={"token": token, "user": _sanitize_user(user_record)},
        message="Account registered successfully.",
        status=201,
    )


@auth_bp.post("/login")
@limit_requests(max_requests=30, window_seconds=60)
def login():
    try:
        payload = LoginRequest.model_validate(request.get_json(silent=True) or {})
    except ValidationError as exc:
        return error_response("Validation failed.", status=400, details=exc.errors())

    store = current_app.extensions["data_store"]

    # Firebase ID token login flow
    if payload.firebase_id_token:
        if not store.firebase_enabled:
            return error_response(
                "Firebase Authentication is not configured on the backend.", status=400
            )
        try:
            decoded = store.verify_firebase_token(payload.firebase_id_token)
        except Exception:
            return error_response("Invalid Firebase ID token.", status=401)

        uid = decoded["uid"]
        email = (decoded.get("email") or "").lower()
        user = store.get_user(uid)
        if not user:
            user = store.create_user(
                user_id=uid,
                profile_data={
                    "name": decoded.get("name") or email.split("@")[0] or "EcoTrack User",
                    "email": email,
                    "location": "India",
                    "household_size": 1,
                },
            )
        token = create_access_token(user_id=uid, email=email)
        return success_response(
            data={"token": token, "user": _sanitize_user(user)},
            message="Authenticated with Firebase.",
        )

    # Standard email/password login flow
    if not payload.email or not payload.password:
        return error_response("Email and password are required.", status=400)

    user = store.get_user_by_email(payload.email)
    if not user or not user.get("password_hash"):
        return error_response("Invalid email or password.", status=401)

    if not check_password_hash(user["password_hash"], payload.password):
        return error_response("Invalid email or password.", status=401)

    token = create_access_token(user_id=user["user_id"], email=user["email"])
    return success_response(
        data={"token": token, "user": _sanitize_user(user)},
        message="Login successful.",
    )


@auth_bp.get("/profile")
@require_auth
def get_profile():
    store = current_app.extensions["data_store"]
    user = store.get_user(g.user_id)
    if not user:
        return error_response("User profile not found.", status=404)
    return success_response(data={"user": _sanitize_user(user)})


@auth_bp.put("/profile")
@require_auth
def update_profile():
    try:
        payload = ProfileUpdateRequest.model_validate(request.get_json(silent=True) or {})
    except ValidationError as exc:
        return error_response("Validation failed.", status=400, details=exc.errors())

    updates = payload.model_dump(exclude_none=True)
    if not updates:
        return error_response("No valid profile fields provided to update.", status=400)

    store = current_app.extensions["data_store"]
    updated = store.update_user(g.user_id, updates)
    if not updated:
        return error_response("User profile not found.", status=404)
    return success_response(
        data={"user": _sanitize_user(updated)},
        message="Profile updated successfully.",
    )
