"""Carbon budget calculation and status evaluation service."""

from datetime import date, timedelta
from typing import Dict, Any, List, Optional
from app.services.firebase_service import DataStoreService


def get_period_bounds(period: str, reference_date: Optional[date] = None) -> tuple[str, str, str, str]:
    """Return (start_date, end_date, prev_start_date, prev_end_date) in ISO YYYY-MM-DD."""
    ref = reference_date or date.today()
    if period == "daily":
        start = ref
        end = ref
        prev_start = ref - timedelta(days=1)
        prev_end = prev_start
    elif period == "weekly":
        start = ref - timedelta(days=ref.weekday())
        end = start + timedelta(days=6)
        prev_start = start - timedelta(days=7)
        prev_end = start - timedelta(days=1)
    elif period == "monthly":
        start = ref.replace(day=1)
        if ref.month == 12:
            next_month = ref.replace(year=ref.year + 1, month=1, day=1)
        else:
            next_month = ref.replace(month=ref.month + 1, day=1)
        end = next_month - timedelta(days=1)
        prev_end = start - timedelta(days=1)
        prev_start = prev_end.replace(day=1)
    else:
        raise ValueError(f"Unsupported budget period: {period}")

    return start.isoformat(), end.isoformat(), prev_start.isoformat(), prev_end.isoformat()


def evaluate_budget_progress(
    budget: Optional[Dict[str, Any]],
    activities: List[Dict[str, Any]],
    period: str,
    reference_date: Optional[date] = None,
) -> Dict[str, Any]:
    """Compute remaining budget, usage percentage, status, and category breakdown."""
    start_s, end_s, prev_start_s, prev_end_s = get_period_bounds(period, reference_date)

    period_activities = [
        a for a in activities if start_s <= a.get("activity_date", "") <= end_s
    ]
    prev_activities = [
        a for a in activities if prev_start_s <= a.get("activity_date", "") <= prev_end_s
    ]

    actual_kg = round(sum(float(a.get("co2e_kg", 0.0)) for a in period_activities), 4)
    prev_actual_kg = round(sum(float(a.get("co2e_kg", 0.0)) for a in prev_activities), 4)

    category_breakdown = {"transportation": 0.0, "food": 0.0, "energy": 0.0}
    for act in period_activities:
        cat = act.get("category")
        if cat in category_breakdown:
            category_breakdown[cat] = round(
                category_breakdown[cat] + float(act.get("co2e_kg", 0.0)), 4
            )

    if not budget or float(budget.get("amount_kg", 0.0)) <= 0:
        return {
            "period": period,
            "configured": False,
            "total_budget_kg": 0.0,
            "actual_emissions_kg": actual_kg,
            "previous_period_emissions_kg": prev_actual_kg,
            "remaining_budget_kg": 0.0,
            "usage_percentage": 0.0,
            "status": "No Budget Set",
            "start_date": start_s,
            "end_date": end_s,
            "category_breakdown": category_breakdown,
        }

    total_budget = float(budget["amount_kg"])
    remaining = round(total_budget - actual_kg, 4)
    usage_pct = round((actual_kg / total_budget) * 100.0, 2) if total_budget > 0 else 0.0

    if usage_pct > 100.0:
        status = "Budget Exceeded"
    elif usage_pct >= 80.0:
        status = "Approaching Budget Limit"
    else:
        status = "Within Budget"

    return {
        "period": period,
        "configured": True,
        "total_budget_kg": total_budget,
        "actual_emissions_kg": actual_kg,
        "previous_period_emissions_kg": prev_actual_kg,
        "remaining_budget_kg": remaining,
        "usage_percentage": usage_pct,
        "status": status,
        "start_date": start_s,
        "end_date": end_s,
        "category_breakdown": category_breakdown,
        "updated_at": budget.get("updated_at"),
    }


def get_all_budget_progress(
    store: DataStoreService, user_id: str, reference_date: Optional[date] = None
) -> Dict[str, Any]:
    """Evaluate daily, weekly, and monthly budget progress for a user."""
    activities = store.list_activities(user_id)
    budgets = {b["period"]: b for b in store.list_budgets(user_id)}
    return {
        period: evaluate_budget_progress(
            budgets.get(period), activities, period, reference_date
        )
        for period in ("daily", "weekly", "monthly")
    }
