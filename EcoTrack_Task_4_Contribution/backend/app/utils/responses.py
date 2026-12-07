"""Standardized JSON API response helpers."""

from typing import Any, Optional
from flask import jsonify


def success_response(data: Any = None, message: str = "Success", status: int = 200):
    payload = {"success": True, "message": message}
    if data is not None:
        payload["data"] = data
    return jsonify(payload), status


def error_response(message: str, status: int = 400, details: Optional[Any] = None):
    payload = {"success": False, "error": message}
    if details is not None:
        payload["details"] = details
    return jsonify(payload), status
