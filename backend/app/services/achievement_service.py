"""Achievement & badge evaluation engine based on actual stored user records."""

from datetime import date, datetime, timedelta, timezone
from typing import Dict, Any, List
from app.services.firebase_service import DataStoreService
from app.services.budget_service import get_all_budget_progress

BADGE_DEFINITIONS: List[Dict[str, str]] = [
    {
        "id": "first_step",
        "name": "First Step",
        "description": "Log your very first carbon footprint activity.",
        "condition": "Log at least 1 activity in any category.",
        "icon": "footprints",
    },
    {
        "id": "consistent_tracker",
        "name": "Consistent Tracker",
        "description": "Build a tracking habit by logging activities on 3 consecutive days.",
        "condition": "Log at least 1 activity on 3 consecutive calendar days.",
        "icon": "calendar-check",
    },
    {
        "id": "budget_champion",
        "name": "Budget Champion",
        "description": "Keep your emissions within an active carbon budget.",
        "condition": "Set a carbon budget and stay Within Budget with logged activity.",
        "icon": "shield-check",
    },
    {
        "id": "green_commuter",
        "name": "Green Commuter",
        "description": "Choose low-emission transport modes like walking, cycling, metro, train, bus, or EV.",
        "condition": "Log at least 3 low-emission transportation activities.",
        "icon": "bike",
    },
    {
        "id": "eco_foodie",
        "name": "Eco Foodie",
        "description": "Prioritize plant-forward vegetarian or vegan meals.",
        "condition": "Log at least 3 vegetarian or vegan meal activities.",
        "icon": "salad",
    },
    {
        "id": "energy_saver",
        "name": "Energy Saver",
        "description": "Track and keep household energy emissions low.",
        "condition": "Log at least 3 household energy entries averaging <= 5.0 kg CO2e.",
        "icon": "zap",
    },
    {
        "id": "carbon_reducer",
        "name": "Carbon Reducer",
        "description": "Reduce your weekly emissions compared to the previous 7-day period.",
        "condition": "Current 7-day CO2e is lower than previous 7-day CO2e (both > 0).",
        "icon": "trending-down",
    },
    {
        "id": "sustainability_star",
        "name": "Sustainability Star",
        "description": "Achieve multiple sustainability milestones across EcoTrack.",
        "condition": "Unlock at least 5 other achievement badges.",
        "icon": "award",
    },
]

LOW_EMISSION_TRANSPORT = {"walking", "bicycle", "bus", "train", "metro", "car_electric"}
ECO_FOOD_TYPES = {"vegetarian_meal", "vegan_meal"}


def _max_consecutive_days(activity_dates: List[str]) -> int:
    """Compute the longest streak of consecutive calendar days."""
    parsed = sorted({date.fromisoformat(d) for d in activity_dates if d})
    if not parsed:
        return 0
    best = 1
    current = 1
    for i in range(1, len(parsed)):
        if parsed[i] - parsed[i - 1] == timedelta(days=1):
            current += 1
            best = max(best, current)
        else:
            current = 1
    return best


def evaluate_achievements(store: DataStoreService, user_id: str) -> Dict[str, Any]:
    """Evaluate all 8 badges against real user activities and budgets, persisting unlocks."""
    activities = store.list_activities(user_id)
    budgets_progress = get_all_budget_progress(store, user_id)
    existing_saved = store.get_achievements(user_id)

    total_activities = len(activities)
    streak = _max_consecutive_days([a.get("activity_date", "") for a in activities])

    green_commutes = sum(
        1
        for a in activities
        if a.get("category") == "transportation"
        and a.get("activity_type") in LOW_EMISSION_TRANSPORT
    )
    eco_meals = sum(
        1
        for a in activities
        if a.get("category") == "food" and a.get("activity_type") in ECO_FOOD_TYPES
    )
    energy_entries = [a for a in activities if a.get("category") == "energy"]
    avg_energy_kg = (
        sum(float(a.get("co2e_kg", 0.0)) for a in energy_entries) / len(energy_entries)
        if energy_entries
        else 0.0
    )

    within_active_budget = any(
        b.get("configured")
        and b.get("actual_emissions_kg", 0.0) > 0
        and b.get("status") == "Within Budget"
        for b in budgets_progress.values()
    )

    today = date.today()
    cur_7_start = (today - timedelta(days=6)).isoformat()
    prev_7_start = (today - timedelta(days=13)).isoformat()
    prev_7_end = (today - timedelta(days=7)).isoformat()

    cur_7_kg = sum(
        float(a.get("co2e_kg", 0.0))
        for a in activities
        if cur_7_start <= a.get("activity_date", "") <= today.isoformat()
    )
    prev_7_kg = sum(
        float(a.get("co2e_kg", 0.0))
        for a in activities
        if prev_7_start <= a.get("activity_date", "") <= prev_7_end
    )
    reduced_weekly = prev_7_kg > 0 and 0 < cur_7_kg < prev_7_kg

    # Evaluate first 7 badges
    evaluations: Dict[str, tuple[bool, int]] = {
        "first_step": (total_activities >= 1, min(100, total_activities * 100)),
        "consistent_tracker": (streak >= 3, min(100, int((streak / 3) * 100))),
        "budget_champion": (within_active_budget, 100 if within_active_budget else 0),
        "green_commuter": (green_commutes >= 3, min(100, int((green_commutes / 3) * 100))),
        "eco_foodie": (eco_meals >= 3, min(100, int((eco_meals / 3) * 100))),
        "energy_saver": (
            len(energy_entries) >= 3 and avg_energy_kg <= 5.0,
            min(100, int((len(energy_entries) / 3) * 100))
            if (not energy_entries or avg_energy_kg <= 5.0)
            else 50,
        ),
        "carbon_reducer": (reduced_weekly, 100 if reduced_weekly else (50 if prev_7_kg > 0 else 0)),
    }

    unlocked_count_first_7 = sum(1 for unlocked, _ in evaluations.values() if unlocked)
    evaluations["sustainability_star"] = (
        unlocked_count_first_7 >= 5,
        min(100, int((unlocked_count_first_7 / 5) * 100)),
    )

    badges_output: List[Dict[str, Any]] = []
    now_iso = datetime.now(timezone.utc).isoformat()

    for badge_def in BADGE_DEFINITIONS:
        bid = badge_def["id"]
        is_unlocked, progress_pct = evaluations[bid]
        prev_record = existing_saved.get(bid, {})

        # Preserve original unlock timestamp once earned; do not fake-unlock
        if is_unlocked:
            unlocked_at = prev_record.get("unlocked_at") or now_iso
        else:
            unlocked_at = None

        record = {
            **badge_def,
            "unlocked": is_unlocked,
            "progress_percentage": 100 if is_unlocked else progress_pct,
            "unlocked_at": unlocked_at,
        }

        if is_unlocked and not prev_record.get("unlocked"):
            store.save_achievement(user_id, bid, record)
        elif not prev_record:
            store.save_achievement(user_id, bid, record)

        badges_output.append(record)

    unlocked_badges = [b for b in badges_output if b["unlocked"]]
    locked_badges = [b for b in badges_output if not b["unlocked"]]

    return {
        "total_badges": len(badges_output),
        "unlocked_count": len(unlocked_badges),
        "locked_count": len(locked_badges),
        "badges": badges_output,
        "unlocked_badges": unlocked_badges,
        "locked_badges": locked_badges,
    }
