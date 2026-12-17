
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
        before = calculate_emissions(
            category, from_type, quantity, unit
        )["co2e_kg"]

        after = calculate_emissions(
            category, to_type, quantity, unit
        )["co2e_kg"]

        diff = round(before - after, 2)

        if diff > 0:
            return (
                f"Replacing {quantity} {unit} of "
                f"{from_type.replace('_', ' ')} with "
                f"{to_type.replace('_', ' ')} saves ~{diff} kg CO2e."
            )

    except Exception:
        logger.exception("Could not calculate deterministic savings.")

    return None


def _build_user_context(
    store: DataStoreService, user_id: str
) -> Dict[str, Any]:
    """Build personalized context from the user's actual EcoTrack data."""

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

    # Deterministic benchmark savings from the user's top categories.
    deterministic_benchmarks: List[str] = []

    if analytics["category_totals"]["transportation"] > 0:
        saving = _compute_deterministic_saving(
            "transportation", "car_petrol", "metro", 10, "km"
        )
        if saving:
            deterministic_benchmarks.append(saving)

    if analytics["category_totals"]["food"] > 0:
        saving = _compute_deterministic_saving(
            "food", "non_veg_poultry", "vegetarian_meal", 2, "serving"
        )
        if saving:
            deterministic_benchmarks.append(saving)

    if analytics["category_totals"]["energy"] > 0:
        saved_kwh = calculate_emissions(
            "energy", "electricity", 2, "kwh"
        )["co2e_kg"]

        deterministic_benchmarks.append(
            f"Saving 2 kWh of grid electricity per day avoids "
            f"{round(saved_kwh, 2)} kg CO2e/day (CEA India factor)."
        )

    return {
        "user_location": user.get("location", "India"),
        "total_emissions_kg": analytics["total_emissions_kg"],
        "weekly_emissions_kg": analytics["weekly_emissions_kg"],
        "monthly_emissions_kg": analytics["monthly_emissions_kg"],
        "category_totals": analytics["category_totals"],
        "budgets": {
            period: {
                "configured": budget["configured"],
                "total_budget_kg": budget["total_budget_kg"],
                "actual_emissions_kg": budget["actual_emissions_kg"],
                "status": budget["status"],
            }
            for period, budget in budgets.items()
        },
        "recent_activities": recent_activities,
        "deterministic_benchmarks": deterministic_benchmarks,
    }


def generate_ai_recommendations(
    store: DataStoreService, user_id: str
) -> Dict[str, Any]:
    """Generate personalized sustainability recommendations using Groq LLM."""

    settings = get_settings()
    context = _build_user_context(store, user_id)

    if not settings.groq_api_key.strip():
        return {
            "ai_connected": False,
            "status": "not_configured",
            "message": (
                "GROQ_API_KEY is not configured in the backend environment. "
                "Add your Groq API key to backend/.env to enable "
                "live AI recommendations."
            ),
            "recommendations": [],
            "context_summary": context["category_totals"],
        }

    system_prompt = (
        "You are EcoTrack's personalized sustainability advisor. "
        "Analyze the user's ACTUAL carbon footprint data and generate "
        "exactly 4 concise, useful and personalized recommendations. "
        "Return strictly valid JSON without markdown fences. "
        "The JSON must contain one top-level key named 'recommendations', "
        "whose value is an array of exactly 4 objects. "
        "Every object MUST contain these seven keys: "
        "'title', 'description', 'category', 'priority', 'reason', "
        "'suggested_action', and 'potential_impact'. "
        "The category must be exactly one of: transportation, food, "
        "energy, budget, habit. "
        "The priority must be exactly one of: High, Medium, Low. "
        "Keep titles short. Keep descriptions, reasons, actions and "
        "potential impacts concise, preferably one sentence each. "
        "Rules: Base advice strictly on the provided user data. "
        "Consider the user's highest-emission category and configured "
        "budgets. Do not invent activities the user did not log. "
        "Do not fabricate exact CO2e savings. Only state exact savings "
        "when supported by the provided deterministic_benchmarks. "
        "Do not include additional keys or explanatory text outside "
        "the JSON object. Ensure all four objects are complete."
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
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                },
            ],
            temperature=0.2,
            max_completion_tokens=4096,
            reasoning_effort="low",
            response_format={"type": "json_object"},
        )

        raw_content = completion.choices[0].message.content or ""

        if not raw_content.strip():
            raise ValueError(
                "Groq returned an empty recommendation response."
            )

        parsed = json.loads(raw_content)

        if not isinstance(parsed, dict):
            raise ValueError(
                "Groq response must be a JSON object."
            )

        recs = parsed.get("recommendations", [])

        if not isinstance(recs, list) or len(recs) != 4:
            raise ValueError(
                "Groq response must contain exactly 4 recommendations."
            )

        required_fields = {
            "title",
            "description",
            "category",
            "priority",
            "reason",
            "suggested_action",
            "potential_impact",
        }

        allowed_categories = {
            "transportation",
            "food",
            "energy",
            "budget",
            "habit",
        }

        allowed_priorities = {
            "High",
            "Medium",
            "Low",
        }

        for index, recommendation in enumerate(recs, start=1):

            if not isinstance(recommendation, dict):
                raise ValueError(
                    f"Recommendation {index} is not a JSON object."
                )

            missing_fields = required_fields - recommendation.keys()

            if missing_fields:
                raise ValueError(
                    f"Recommendation {index} is missing fields: "
                    f"{sorted(missing_fields)}"
                )

            if recommendation["category"] not in allowed_categories:
                raise ValueError(
                    f"Recommendation {index} has an invalid category."
                )

            if recommendation["priority"] not in allowed_priorities:
                raise ValueError(
                    f"Recommendation {index} has an invalid priority."
                )

            for field in required_fields:
                if not isinstance(recommendation[field], str) or not recommendation[field].strip():
                    raise ValueError(
                        f"Recommendation {index} has an empty or invalid "
                        f"'{field}' field."
                    )
        # Prevent unsupported numerical carbon-saving claims.
        allowed_benchmarks = set(
            context.get("deterministic_benchmarks", [])
        )

        for recommendation in recs:
            impact = recommendation["potential_impact"].strip()

            # Numerical impact claims must exactly match a verified benchmark.
            if any(character.isdigit() for character in impact):
                if impact not in allowed_benchmarks:
                    recommendation["potential_impact"] = (
                        "Can help reduce your carbon footprint. "
                        "Actual savings depend on your usage and "
                        "applicable emission factors."
                    )

        # Save only after the complete response has been validated.
        saved_batch = store.save_recommendations_batch(
            user_id=user_id,
            recommendations=recs,
            meta={
                "model": settings.groq_model,
                "provider": "groq",
                "total_emissions_kg": context["total_emissions_kg"],
            },
        )

        logger.info(
            "Successfully generated and saved %s AI recommendations "
            "for user %s.",
            len(recs),
            user_id,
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
        logger.exception(
            "Groq recommendation generation failed."
        )

        return {
            "ai_connected": True,
            "status": "error",
            "message": f"Groq API request failed: {exc}",
            "recommendations": [],
        }
