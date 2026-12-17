
"""Application configuration loaded from environment variables."""

import os
from pathlib import Path
from dataclasses import dataclass
from dotenv import load_dotenv

# Explicitly load the backend/.env file, regardless of the current directory.
BACKEND_ENV_FILE = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=BACKEND_ENV_FILE, override=False)


@dataclass(frozen=True)
class Settings:
    """Centralized configuration for the EcoTrack Flask backend."""

    flask_env: str = os.getenv("FLASK_ENV", "development")
    debug: bool = os.getenv("FLASK_DEBUG", "True").lower() in ("1", "true", "yes")
    port: int = int(os.getenv("PORT", "5000"))
    secret_key: str = os.getenv("SECRET_KEY", "ecotrack-dev-secret-key-change-in-prod")
    cors_origins: str = os.getenv(
        "CORS_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173",
    )

    # Firebase configuration
    firebase_credentials_path: str = os.getenv("FIREBASE_CREDENTIALS_PATH", "")
    firebase_credentials_json: str = os.getenv("FIREBASE_CREDENTIALS_JSON", "")
    use_local_store_fallback: bool = (
        os.getenv("USE_LOCAL_STORE_FALLBACK", "true").lower()
        in ("1", "true", "yes")
    )

    # Groq AI configuration
    groq_api_key: str = os.getenv("GROQ_API_KEY", "")
    groq_model: str = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    groq_timeout_seconds: int = int(os.getenv("GROQ_TIMEOUT_SECONDS", "20"))

    # Carbon Interface API configuration
    carbon_interface_api_key: str = os.getenv("CARBON_INTERFACE_API_KEY", "")
    carbon_interface_base_url: str = os.getenv(
        "CARBON_INTERFACE_BASE_URL",
        "https://www.carboninterface.com/api/v1",
    )
    carbon_interface_timeout_seconds: int = int(
        os.getenv("CARBON_INTERFACE_TIMEOUT_SECONDS", "10")
    )


def get_settings() -> Settings:
    """Return a fresh Settings instance reading current environment variables."""
    return Settings(
        flask_env=os.getenv("FLASK_ENV", "development"),
        debug=os.getenv("FLASK_DEBUG", "True").lower() in ("1", "true", "yes"),
        port=int(os.getenv("PORT", "5000")),
        secret_key=os.getenv(
            "SECRET_KEY",
            "ecotrack-dev-secret-key-change-in-prod",
        ),
        cors_origins=os.getenv(
            "CORS_ORIGINS",
            "http://localhost:5173,http://127.0.0.1:5173",
        ),
        firebase_credentials_path=os.getenv("FIREBASE_CREDENTIALS_PATH", ""),
        firebase_credentials_json=os.getenv("FIREBASE_CREDENTIALS_JSON", ""),
        use_local_store_fallback=(
            os.getenv("USE_LOCAL_STORE_FALLBACK", "true").lower()
            in ("1", "true", "yes")
        ),
        groq_api_key=os.getenv("GROQ_API_KEY", ""),
        groq_model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
        groq_timeout_seconds=int(os.getenv("GROQ_TIMEOUT_SECONDS", "20")),
        carbon_interface_api_key=os.getenv("CARBON_INTERFACE_API_KEY", ""),
        carbon_interface_base_url=os.getenv(
            "CARBON_INTERFACE_BASE_URL",
            "https://www.carboninterface.com/api/v1",
        ),
        carbon_interface_timeout_seconds=int(
            os.getenv("CARBON_INTERFACE_TIMEOUT_SECONDS", "10")
        ),
    )
