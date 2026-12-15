"""Historical analytics and emission aggregation service."""

from collections import defaultdict
from datetime import date, timedelta
from typing import Dict, Any, List, Optional
from app.services.firebase_service import DataStoreService


def compute_analytics_summary(
    store: DataStoreService,
    user_id: str,
    days: int = 30,
    reference_date: Optional[date] = None,
) -> Dict[str, Any]:
    """Compute overall totals, today/weekly/monthly emissions, category breakdown, and daily trends."""
    ref = reference_date or date.today()
    activities = store.list_activities(user_id)

    today_s = ref.isoformat()
    week_start_s = (ref - timedelta(days=ref.weekday())).isoformat()
    month_start_s = ref.replace(day=1).isoformat()

    total_kg = 0.0
    today_kg = 0.0
    weekly_kg = 0.0
    monthly_kg = 0.0

    category_totals = {"transportation": 0.0, "food": 0.0, "energy": 0.0}
    daily_map: Dict[str, Dict[str, float]] = defaultdict(
        lambda: {"transportation": 0.0, "food": 0.0, "energy": 0.0, "total": 0.0}
    )

    for act in activities:
        co2 = float(act.get("co2e_kg", 0.0))
        cat = act.get("category", "other")
        act_date = act.get("activity_date", "")

        total_kg += co2
        if cat in category_totals:
            category_totals[cat] += co2

        if act_date == today_s:
            today_kg += co2
        if week_start_s <= act_date <= today_s:
            weekly_kg += co2
        if month_start_s <= act_date <= today_s:
            monthly_kg += co2

        if act_date:
            if cat in daily_map[act_date]:
                daily_map[act_date][cat] += co2
            daily_map[act_date]["total"] += co2

    # Build contiguous daily series for the last `days` days
    daily_trends: List[Dict[str, Any]] = []
    for offset in range(days - 1, -1, -1):
        d_str = (ref - timedelta(days=offset)).isoformat()
        entry = daily_map.get(
            d_str, {"transportation": 0.0, "food": 0.0, "energy": 0.0, "total": 0.0}
        )
        daily_trends.append(
            {
                "date": d_str,
                "transportation": round(entry["transportation"], 4),
                "food": round(entry["food"], 4),
                "energy": round(entry["energy"], 4),
                "total": round(entry["total"], 4),
            }
        )

    # Weekly trends (last 8 weeks)
    weekly_trends: List[Dict[str, Any]] = []
    current_week_start = ref - timedelta(days=ref.weekday())
    for w in range(7, -1, -1):
        w_start = current_week_start - timedelta(days=w * 7)
        w_end = w_start + timedelta(days=6)
        w_start_s = w_start.isoformat()
        w_end_s = w_end.isoformat()
        w_cats = {"transportation": 0.0, "food": 0.0, "energy": 0.0}
        for act in activities:
            if w_start_s <= act.get("activity_date", "") <= w_end_s:
                c = act.get("category")
                if c in w_cats:
                    w_cats[c] += float(act.get("co2e_kg", 0.0))
        weekly_trends.append(
            {
                "week": f"{w_start.strftime('%b %d')}",
                "start_date": w_start_s,
                "end_date": w_end_s,
                "transportation": round(w_cats["transportation"], 4),
                "food": round(w_cats["food"], 4),
                "energy": round(w_cats["energy"], 4),
                "total": round(sum(w_cats.values()), 4),
            }
        )

    # Category breakdown with percentages
    rounded_cats = {k: round(v, 4) for k, v in category_totals.items()}
    category_breakdown = []
    for cat, val in rounded_cats.items():
        pct = round((val / total_kg) * 100.0, 2) if total_kg > 0 else 0.0
        category_breakdown.append(
            {"category": cat, "co2e_kg": val, "percentage": pct}
        )

    return {
        "total_emissions_kg": round(total_kg, 4),
        "today_emissions_kg": round(today_kg, 4),
        "weekly_emissions_kg": round(weekly_kg, 4),
        "monthly_emissions_kg": round(monthly_kg, 4),
        "activity_count": len(activities),
        "category_totals": rounded_cats,
        "category_breakdown": category_breakdown,
        "daily_trends": daily_trends,
        "weekly_trends": weekly_trends,
    }
