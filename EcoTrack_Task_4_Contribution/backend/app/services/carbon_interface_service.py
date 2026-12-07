"""Carbon Interface API v1 client for external emission estimation and verification."""

import logging
from typing import Dict, Any, Optional
import requests
from app.config.settings import get_settings

logger = logging.getLogger(__name__)

# Countries supported by Carbon Interface electricity endpoint (North America & Europe)
SUPPORTED_ELECTRICITY_COUNTRIES = {
    "us", "ca", "at", "be", "bg", "hr", "cy", "cz", "dk", "ee",
    "fi", "fr", "de", "gr", "hu", "ie", "it", "lv", "lt", "lu",
    "mt", "nl", "pl", "pt", "ro", "sk", "si", "es", "se", "gb",
}


class CarbonInterfaceService:
    """Wrapper around Carbon Interface API v1 with timeout & graceful fallback."""

    def __init__(self) -> None:
        settings = get_settings()
        self.api_key = settings.carbon_interface_api_key.strip()
        self.base_url = settings.carbon_interface_base_url.rstrip("/")
        self.timeout = settings.carbon_interface_timeout_seconds

    @property
    def is_configured(self) -> bool:
        return bool(self.api_key)

    def _headers(self) -> Dict[str, str]:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

    def check_auth(self) -> Dict[str, Any]:
        """Verify Carbon Interface API key via GET /auth."""
        if not self.is_configured:
            return {
                "configured": False,
                "authenticated": False,
                "message": "CARBON_INTERFACE_API_KEY is not configured.",
            }
        try:
            resp = requests.get(
                f"{self.base_url}/auth",
                headers=self._headers(),
                timeout=self.timeout,
            )
            if resp.status_code == 200:
                return {
                    "configured": True,
                    "authenticated": True,
                    "message": resp.json().get("message", "auth successful"),
                }
            return {
                "configured": True,
                "authenticated": False,
                "message": f"Auth check failed with status {resp.status_code}",
            }
        except requests.RequestException as exc:
            logger.warning("Carbon Interface auth check failed: %s", exc)
            return {
                "configured": True,
                "authenticated": False,
                "message": str(exc),
            }

    def estimate_emission(
        self,
        category: str,
        activity_type: str,
        quantity: float,
        unit: str,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Request an external estimate from Carbon Interface API v1 where supported.

        Returns a standardized dict describing whether the external estimate was
        supported, succeeded, and the resulting `carbon_kg`.
        """
        if not self.is_configured:
            return {
                "configured": False,
                "supported": False,
                "status": "not_configured",
                "message": "Carbon Interface API key not configured; using local calculation engine.",
            }

        metadata = metadata or {}
        payload: Optional[Dict[str, Any]] = None

        if category == "energy" and activity_type == "electricity":
            country = str(metadata.get("country", "in")).strip().lower()
            if country not in SUPPORTED_ELECTRICITY_COUNTRIES:
                return {
                    "configured": True,
                    "supported": False,
                    "status": "unsupported_region",
                    "message": (
                        f"Carbon Interface electricity endpoint does not support country '{country.upper()}'. "
                        "Using India CEA local factor instead."
                    ),
                }
            norm_unit = unit.strip().lower()
            if norm_unit not in ("kwh", "mwh"):
                return {
                    "configured": True,
                    "supported": False,
                    "status": "unsupported_unit",
                    "message": f"Electricity unit '{unit}' is not directly supported by Carbon Interface.",
                }
            payload = {
                "type": "electricity",
                "electricity_unit": norm_unit,
                "electricity_value": quantity,
                "country": country,
            }
            if metadata.get("state"):
                payload["state"] = str(metadata["state"]).strip().lower()

        elif category == "transportation" and activity_type.startswith("flight"):
            dep = str(metadata.get("departure_airport", "")).strip().lower()
            dest = str(metadata.get("destination_airport", "")).strip().lower()
            if len(dep) == 3 and len(dest) == 3:
                payload = {
                    "type": "flight",
                    "passengers": int(metadata.get("passengers", 1)),
                    "legs": [{"departure_airport": dep, "destination_airport": dest}],
                    "cabin_class": str(metadata.get("cabin_class", "economy")).lower(),
                }
            else:
                return {
                    "configured": True,
                    "supported": False,
                    "status": "missing_airport_codes",
                    "message": "Flight external verification requires 3-letter IATA departure_airport and destination_airport codes.",
                }

        elif category == "transportation" and activity_type.startswith("car"):
            vehicle_model_id = metadata.get("vehicle_model_id")
            norm_unit = unit.strip().lower()
            if vehicle_model_id and norm_unit in ("km", "mi", "miles"):
                payload = {
                    "type": "vehicle",
                    "distance_unit": "mi" if norm_unit in ("mi", "miles") else "km",
                    "distance_value": quantity,
                    "vehicle_model_id": str(vehicle_model_id),
                }
            else:
                return {
                    "configured": True,
                    "supported": False,
                    "status": "missing_vehicle_model_id",
                    "message": "Vehicle external verification requires a Carbon Interface vehicle_model_id.",
                }
        else:
            return {
                "configured": True,
                "supported": False,
                "status": "unsupported_category",
                "message": f"Carbon Interface API does not provide an endpoint for '{activity_type}'.",
            }

        try:
            resp = requests.post(
                f"{self.base_url}/estimates",
                headers=self._headers(),
                json=payload,
                timeout=self.timeout,
            )
            if resp.status_code in (200, 201):
                data = resp.json().get("data", {})
                attrs = data.get("attributes", {})
                return {
                    "configured": True,
                    "supported": True,
                    "status": "verified",
                    "estimate_id": data.get("id"),
                    "carbon_kg": attrs.get("carbon_kg"),
                    "carbon_g": attrs.get("carbon_g"),
                    "estimated_at": attrs.get("estimated_at"),
                    "source": "Carbon Interface API v1",
                }
            logger.warning(
                "Carbon Interface API returned status %s: %s",
                resp.status_code,
                resp.text[:200],
            )
            return {
                "configured": True,
                "supported": True,
                "status": "api_error",
                "message": f"Carbon Interface API returned HTTP {resp.status_code}.",
            }
        except requests.Timeout:
            logger.warning("Carbon Interface API request timed out after %ss", self.timeout)
            return {
                "configured": True,
                "supported": True,
                "status": "timeout",
                "message": "Carbon Interface API request timed out; local calculation retained.",
            }
        except requests.RequestException as exc:
            logger.warning("Carbon Interface API request error: %s", exc)
            return {
                "configured": True,
                "supported": True,
                "status": "request_error",
                "message": f"Carbon Interface API error: {exc}",
            }
