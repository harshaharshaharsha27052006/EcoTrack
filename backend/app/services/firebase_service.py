"""Firebase Firestore & Authentication service with secure local JSON fallback."""

import json
import logging
import os
import threading
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List, Optional

import firebase_admin
from firebase_admin import auth as fb_auth
from firebase_admin import credentials, firestore

from app.config.settings import get_settings
from app.config.emission_factors import EMISSION_FACTORS

logger = logging.getLogger(__name__)


class LocalJsonStore:
    """Thread-safe local JSON persistence mirroring Firestore collections."""

    def __init__(self, filepath: str) -> None:
        self.filepath = filepath
        self._lock = threading.Lock()
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        if not os.path.exists(filepath):
            self._write_data({"users": {}, "emission_factors": EMISSION_FACTORS})

    def _read_data(self) -> Dict[str, Any]:
        if not os.path.exists(self.filepath):
            return {"users": {}, "emission_factors": EMISSION_FACTORS}
        with open(self.filepath, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_data(self, data: Dict[str, Any]) -> None:
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, default=str)

    def reset(self) -> None:
        with self._lock:
            self._write_data({"users": {}, "emission_factors": EMISSION_FACTORS})


class DataStoreService:
    """Unified persistence layer using Firebase Firestore or local fallback store."""

    def __init__(self, local_store_path: Optional[str] = None) -> None:
        self.settings = get_settings()
        self.db = None
        self.firebase_enabled = False
        self.mode = "uninitialized"

        default_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
            "local_data",
            "ecotrack_store.json",
        )
        self.local_store = LocalJsonStore(local_store_path or default_path)
        if local_store_path is not None:
            self.mode = "local_fallback"
            logger.info("Using isolated local JSON store for this application instance.")
        else:
            self._init_firebase()

    def _init_firebase(self) -> None:
        cred_path = self.settings.firebase_credentials_path.strip()
        cred_json = self.settings.firebase_credentials_json.strip()

        if cred_path or cred_json:
            try:
                if not firebase_admin._apps:
                    if cred_path and os.path.exists(cred_path):
                        cred = credentials.Certificate(cred_path)
                    elif cred_json:
                        cred = credentials.Certificate(json.loads(cred_json))
                    else:
                        raise FileNotFoundError(
                            f"Firebase credentials file not found: {cred_path}"
                        )
                    firebase_admin.initialize_app(cred)
                self.db = firestore.client()
                self.firebase_enabled = True
                self.mode = "firebase_firestore"
                logger.info("Connected to Firebase Firestore.")
                return
            except Exception as exc:
                logger.error("Failed to initialize Firebase Admin SDK: %s", exc)
                if not self.settings.use_local_store_fallback:
                    raise

        if self.settings.use_local_store_fallback:
            self.mode = "local_fallback"
            logger.info("Using local JSON store fallback (Firebase credentials not configured).")
        else:
            raise RuntimeError(
                "Firebase credentials missing and USE_LOCAL_STORE_FALLBACK is disabled."
            )

    def get_status(self) -> Dict[str, Any]:
        return {
            "mode": self.mode,
            "firebase_enabled": self.firebase_enabled,
        }

    # ---------------- AUTH / TOKEN VERIFICATION ----------------
    def verify_firebase_token(self, id_token: str) -> Dict[str, Any]:
        if not self.firebase_enabled:
            raise RuntimeError("Firebase Authentication is not configured.")
        return fb_auth.verify_id_token(id_token)

    # ---------------- USERS ----------------
    def get_user_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        email_norm = email.strip().lower()
        if self.firebase_enabled:
            docs = (
                self.db.collection("users")
                .where("email", "==", email_norm)
                .limit(1)
                .stream()
            )
            for doc in docs:
                data = doc.to_dict()
                data["user_id"] = doc.id
                return data
            return None

        with self.local_store._lock:
            data = self.local_store._read_data()
            for uid, user in data.get("users", {}).items():
                profile = user.get("profile", {})
                if profile.get("email") == email_norm:
                    result = dict(profile)
                    result["user_id"] = uid
                    return result
        return None

    def get_user(self, user_id: str) -> Optional[Dict[str, Any]]:
        if self.firebase_enabled:
            doc = self.db.collection("users").document(user_id).get()
            if not doc.exists:
                return None
            data = doc.to_dict()
            data["user_id"] = doc.id
            return data

        with self.local_store._lock:
            data = self.local_store._read_data()
            user_node = data.get("users", {}).get(user_id)
            if not user_node:
                return None
            profile = dict(user_node.get("profile", {}))
            profile["user_id"] = user_id
            return profile

    def create_user(self, user_id: str, profile_data: Dict[str, Any]) -> Dict[str, Any]:
        now = datetime.now(timezone.utc).isoformat()
        record = {
            **profile_data,
            "user_id": user_id,
            "created_at": profile_data.get("created_at", now),
            "updated_at": now,
        }
        if self.firebase_enabled:
            self.db.collection("users").document(user_id).set(record)
            return record

        with self.local_store._lock:
            data = self.local_store._read_data()
            data.setdefault("users", {})[user_id] = {
                "profile": record,
                "activities": {},
                "budgets": {},
                "achievements": {},
                "recommendations": {},
            }
            self.local_store._write_data(data)
        return record

    def update_user(self, user_id: str, updates: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        updates["updated_at"] = datetime.now(timezone.utc).isoformat()
        if self.firebase_enabled:
            ref = self.db.collection("users").document(user_id)
            if not ref.get().exists:
                return None
            ref.update(updates)
            doc = ref.get().to_dict()
            doc["user_id"] = user_id
            return doc

        with self.local_store._lock:
            data = self.local_store._read_data()
            user_node = data.get("users", {}).get(user_id)
            if not user_node:
                return None
            user_node["profile"].update(updates)
            self.local_store._write_data(data)
            result = dict(user_node["profile"])
            result["user_id"] = user_id
            return result

    # ---------------- ACTIVITIES ----------------
    def create_activity(self, user_id: str, activity_data: Dict[str, Any]) -> Dict[str, Any]:
        activity_id = str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat()
        record = {
            **activity_data,
            "id": activity_id,
            "user_id": user_id,
            "created_at": now,
            "updated_at": now,
        }
        if self.firebase_enabled:
            (
                self.db.collection("users")
                .document(user_id)
                .collection("activities")
                .document(activity_id)
                .set(record)
            )
            return record

        with self.local_store._lock:
            data = self.local_store._read_data()
            user_node = data.setdefault("users", {}).setdefault(
                user_id,
                {"profile": {"user_id": user_id}, "activities": {}, "budgets": {}, "achievements": {}, "recommendations": {}},
            )
            user_node.setdefault("activities", {})[activity_id] = record
            self.local_store._write_data(data)
        return record

    def list_activities(
        self,
        user_id: str,
        category: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        if self.firebase_enabled:
            query = (
                self.db.collection("users")
                .document(user_id)
                .collection("activities")
            )
            if category:
                query = query.where("category", "==", category)
            if start_date:
                query = query.where("activity_date", ">=", start_date)
            if end_date:
                query = query.where("activity_date", "<=", end_date)
            items = [doc.to_dict() for doc in query.stream()]
        else:
            with self.local_store._lock:
                data = self.local_store._read_data()
                raw = data.get("users", {}).get(user_id, {}).get("activities", {})
                items = list(raw.values())
            if category:
                items = [a for a in items if a.get("category") == category]
            if start_date:
                items = [a for a in items if a.get("activity_date", "") >= start_date]
            if end_date:
                items = [a for a in items if a.get("activity_date", "") <= end_date]

        items.sort(key=lambda x: (x.get("activity_date", ""), x.get("created_at", "")), reverse=True)
        return items

    def get_activity(self, user_id: str, activity_id: str) -> Optional[Dict[str, Any]]:
        if self.firebase_enabled:
            doc = (
                self.db.collection("users")
                .document(user_id)
                .collection("activities")
                .document(activity_id)
                .get()
            )
            return doc.to_dict() if doc.exists else None

        with self.local_store._lock:
            data = self.local_store._read_data()
            return (
                data.get("users", {})
                .get(user_id, {})
                .get("activities", {})
                .get(activity_id)
            )

    def update_activity(
        self, user_id: str, activity_id: str, updates: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        updates["updated_at"] = datetime.now(timezone.utc).isoformat()
        if self.firebase_enabled:
            ref = (
                self.db.collection("users")
                .document(user_id)
                .collection("activities")
                .document(activity_id)
            )
            if not ref.get().exists:
                return None
            ref.update(updates)
            return ref.get().to_dict()

        with self.local_store._lock:
            data = self.local_store._read_data()
            activities = data.get("users", {}).get(user_id, {}).get("activities", {})
            if activity_id not in activities:
                return None
            activities[activity_id].update(updates)
            self.local_store._write_data(data)
            return dict(activities[activity_id])

    def delete_activity(self, user_id: str, activity_id: str) -> bool:
        if self.firebase_enabled:
            ref = (
                self.db.collection("users")
                .document(user_id)
                .collection("activities")
                .document(activity_id)
            )
            if not ref.get().exists:
                return False
            ref.delete()
            return True

        with self.local_store._lock:
            data = self.local_store._read_data()
            activities = data.get("users", {}).get(user_id, {}).get("activities", {})
            if activity_id not in activities:
                return False
            del activities[activity_id]
            self.local_store._write_data(data)
            return True

    # ---------------- BUDGETS ----------------
    def upsert_budget(self, user_id: str, period: str, budget_data: Dict[str, Any]) -> Dict[str, Any]:
        now = datetime.now(timezone.utc).isoformat()
        record = {
            **budget_data,
            "id": period,
            "user_id": user_id,
            "period": period,
            "updated_at": now,
            "created_at": budget_data.get("created_at", now),
        }
        if self.firebase_enabled:
            (
                self.db.collection("users")
                .document(user_id)
                .collection("budgets")
                .document(period)
                .set(record)
            )
            return record

        with self.local_store._lock:
            data = self.local_store._read_data()
            user_node = data.setdefault("users", {}).setdefault(
                user_id,
                {"profile": {"user_id": user_id}, "activities": {}, "budgets": {}, "achievements": {}, "recommendations": {}},
            )
            user_node.setdefault("budgets", {})[period] = record
            self.local_store._write_data(data)
        return record

    def list_budgets(self, user_id: str) -> List[Dict[str, Any]]:
        if self.firebase_enabled:
            docs = (
                self.db.collection("users")
                .document(user_id)
                .collection("budgets")
                .stream()
            )
            return [d.to_dict() for d in docs]

        with self.local_store._lock:
            data = self.local_store._read_data()
            return list(
                data.get("users", {}).get(user_id, {}).get("budgets", {}).values()
            )

    def get_budget(self, user_id: str, period: str) -> Optional[Dict[str, Any]]:
        if self.firebase_enabled:
            doc = (
                self.db.collection("users")
                .document(user_id)
                .collection("budgets")
                .document(period)
                .get()
            )
            return doc.to_dict() if doc.exists else None

        with self.local_store._lock:
            data = self.local_store._read_data()
            return (
                data.get("users", {})
                .get(user_id, {})
                .get("budgets", {})
                .get(period)
            )

    # ---------------- ACHIEVEMENTS ----------------
    def get_achievements(self, user_id: str) -> Dict[str, Dict[str, Any]]:
        if self.firebase_enabled:
            docs = (
                self.db.collection("users")
                .document(user_id)
                .collection("achievements")
                .stream()
            )
            return {d.id: d.to_dict() for d in docs}

        with self.local_store._lock:
            data = self.local_store._read_data()
            return dict(
                data.get("users", {}).get(user_id, {}).get("achievements", {})
            )

    def save_achievement(self, user_id: str, badge_id: str, badge_data: Dict[str, Any]) -> Dict[str, Any]:
        if self.firebase_enabled:
            (
                self.db.collection("users")
                .document(user_id)
                .collection("achievements")
                .document(badge_id)
                .set(badge_data)
            )
            return badge_data

        with self.local_store._lock:
            data = self.local_store._read_data()
            user_node = data.setdefault("users", {}).setdefault(
                user_id,
                {"profile": {"user_id": user_id}, "activities": {}, "budgets": {}, "achievements": {}, "recommendations": {}},
            )
            user_node.setdefault("achievements", {})[badge_id] = badge_data
            self.local_store._write_data(data)
        return badge_data

    # ---------------- RECOMMENDATIONS ----------------
    def save_recommendations_batch(
        self, user_id: str, recommendations: List[Dict[str, Any]], meta: Dict[str, Any]
    ) -> Dict[str, Any]:
        batch_id = str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat()
        record = {
            "id": batch_id,
            "user_id": user_id,
            "recommendations": recommendations,
            "meta": meta,
            "created_at": now,
        }
        if self.firebase_enabled:
            (
                self.db.collection("users")
                .document(user_id)
                .collection("recommendations")
                .document(batch_id)
                .set(record)
            )
            return record

        with self.local_store._lock:
            data = self.local_store._read_data()
            user_node = data.setdefault("users", {}).setdefault(
                user_id,
                {"profile": {"user_id": user_id}, "activities": {}, "budgets": {}, "achievements": {}, "recommendations": {}},
            )
            user_node.setdefault("recommendations", {})[batch_id] = record
            self.local_store._write_data(data)
        return record

    def list_recommendations(self, user_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        if self.firebase_enabled:
            docs = (
                self.db.collection("users")
                .document(user_id)
                .collection("recommendations")
                .order_by("created_at", direction=firestore.Query.DESCENDING)
                .limit(limit)
                .stream()
            )
            return [d.to_dict() for d in docs]

        with self.local_store._lock:
            data = self.local_store._read_data()
            recs = list(
                data.get("users", {}).get(user_id, {}).get("recommendations", {}).values()
            )
        recs.sort(key=lambda r: r.get("created_at", ""), reverse=True)
        return recs[:limit]
