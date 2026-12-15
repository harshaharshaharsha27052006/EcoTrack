"""Groq AI Personalized Sustainability Recommendation Service."""

import json
import logging
from typing import Dict, Any, List
from groq import Groq

from app.config.settings import get_settings
from app.services.carbon_calculator import calculate_emissions
from app.services.firebase_service import DataStoreService
from app.services.analytics_service import compute_analytics_summary
from app.services.budget_service import get_all_budget_progress

logger = logging.getLogger(__name__)


def _compute_deterministic_saving(
    category: str, from_type: str, to_type: str, quantity: float, unit: str
) -> str | None:
    """Use the deterministic carbon calculation engine to quantify an action swap."""
    try:
        before = calculate_emissions(category, from_type, quantity, unit)["co2e_kg"]
        after = calculate_emissions(category, to_type, quantity, unit)["co2e_kg"]
        diff = round(before - after, 2)
        if diff > 0:
            return f"Replacing {quantity} {unit} of {from_type.replace('_', ' ')} with {to_type.replace('_', ' ')} saves ~{diff} kg CO2e."
    except Exception:
        return None
    return None


def _build_user_context(store: DataStoreService, user_id: str) -> Dict[str, Any]:
    activities = store.list_activities(user_id)
    analytics = compute_analytics_summary(store, user_id, days=30)
    budgets = get_all_budget_progress(store, user_id)
    user = store.get_user(user_id) or {}

    recent_activities = [
        {
            "category": a.get("category"),
            "activity_type": a.get("activity_type"),
            "quantity": a.get("input_quantity"),
            "unit": a.get("input_unit"),
            "co2e_kg": a.get("co2e_kg"),
            "date": a.get("activity_date"),
        }
        for a in activities[:20]
    ]

    # Deterministic benchmark savings from user's top categories
    deterministic_benchmarks: List[str] = []
    if analytics["category_totals"]["transportation"] > 0:
        s = _compute_deterministic_saving("transportation", "car_petrol", "metro", 10, "km")
        if s:
            deterministic_benchmarks.append(s)
    if analytics["category_totals"]["food"] > 0:
        s = _compute_deterministic_saving("food", "non_veg_poultry", "vegetarian_meal", 2, "serving")
        if s:
            deterministic_benchmarks.append(s)
    if analytics["category_totals"]["energy"] > 0:
        s = _compute_deterministic_saving("energy", "electricity", "electricity", 2, "kwh")
        # Direct 2 kWh reduction calculation
        saved_kwh = calculate_emissions("energy", "electricity", 2, "kwh")["co2e_kg"]
        deterministic_benchmarks.append(
            f"Saving 2 kWh of grid electricity per day avoids {round(saved_kwh, 2)} kg CO2e/day (CEA India factor)."
        )

    return {
        "user_location": user.get("location", "India"),
        "total_emissions_kg": analytics["total_emissions_kg"],
        "weekly_emissions_kg": analytics["weekly_emissions_kg"],
        "monthly_emissions_kg": analytics["monthly_emissions_kg"],
        "category_totals": analytics["category_totals"],
        "budgets": {
            p: {
                "configured": b["configured"],
                "total_budget_kg": b["total_budget_kg"],
                "actual_emissions_kg": b["actual_emissions_kg"],
                "status": b["status"],
            }
            for p, b in budgets.items()
        },
        "recent_activities": recent_activities,
        "deterministic_benchmarks": deterministic_benchmarks,
    }


def generate_ai_recommendations(store: DataStoreService, user_id: str) -> Dict[str, Any]:
    """Generate personalized sustainability recommendations using Groq LLM."""
    settings = get_settings()
    context = _build_user_context(store, user_id)

    if not settings.groq_api_key.strip():
        return {
            "ai_connected": False,
            "status": "not_configured",
            "message": (
                "GROQ_API_KEY is not configured in the backend environment. "
                "Add your Groq API key to backend/.env to enable live AI recommendations."
            ),
            "recommendations": [],
            "context_summary": context["category_totals"],
        }

    system_prompt = (
        "You are EcoTrack's sustainability advisor. Analyze the user's ACTUAL carbon footprint data "
        "and return strictly valid JSON (no markdown fences) with a top-level key 'recommendations' "
        "containing 4 to 5 personalized objects. Each object MUST have keys: "
        "'title', 'description', 'category' (one of: transportation, food, energy, budget, habit), "
        "'priority' (High, Medium, Low), 'reason', 'suggested_action', and 'potential_impact'. "
        "Rules: Base advice strictly on the provided user data; identify their highest emission category; "
        "do NOT invent activities they did not log; do NOT fabricate exact kg savings unless referencing "
        "the provided deterministic_benchmarks."
    )

    user_prompt = json.dumps(context, indent=2)

    try:
        client = Groq(
            api_key=settings.groq_api_key.strip(),
            timeout=settings.groq_timeout_seconds,
        )
        completion = client.chat.completions.create(
            model=settings.groq_model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.4,
            max_tokens=1200,
            response_format={"type": "json_object"},
        )
        raw_content = completion.choices[0].message.content or "{}"
        parsed = json.loads(raw_content)
        recs = parsed.get("recommendations", [])
        if not isinstance(recs, list) or not recs:
            raise ValueError("Groq response did not contain a valid recommendations list.")

        saved_batch = store.save_recommendations_batch(
            user_id=user_id,
            recommendations=recs,
            meta={
                "model": settings.groq_model,
                "provider": "groq",
                "total_emissions_kg": context["total_emissions_kg"],
            },
        )
        return {
            "ai_connected": True,
            "status": "generated",
            "batch_id": saved_batch["id"],
            "model": settings.groq_model,
            "recommendations": recs,
            "created_at": saved_batch["created_at"],
        }
    except Exception as exc:
        logger.error("Groq recommendation generation failed: %s", exc)
        return {
            "ai_connected": True,
            "status": "error",
            "message": f"Groq API request failed: {exc}",
            "recommendations": [],
        }
