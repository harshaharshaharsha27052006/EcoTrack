
import sys
import uuid

sys.path.insert(0, "backend")

from app.services.firebase_service import DataStoreService

service = DataStoreService()

if not service.firebase_enabled:
    raise RuntimeError("Firebase is not enabled. Test stopped.")

suffix = uuid.uuid4().hex
user_id = "_ecotrack_smoke_" + suffix
user_ref = service.db.collection("users").document(user_id)

print("FIREBASE MODE:", service.mode)

try:
    # 1. User profile
    service.create_user(user_id, {
        "name": "Temporary Firebase Test",
        "email": "firebase-smoke-" + suffix + "@example.invalid"
    })
    assert service.get_user(user_id) is not None
    print("USER CREATE AND READ: PASS")

    # 2. Activity
    activity = service.create_activity(user_id, {
        "category": "Transportation",
        "activity_date": "2026-12-16",
        "emission_kg": 2.5
    })
    activities = service.list_activities(user_id)
    assert any(a.get("id") == activity["id"] for a in activities)
    print("ACTIVITY CREATE AND LIST: PASS")

    # 3. Budget
    period = "smoke-" + suffix
    service.upsert_budget(user_id, period, {
        "target_kg": 150,
        "period_type": "monthly"
    })
    assert service.get_budget(user_id, period) is not None
    print("BUDGET SAVE AND READ: PASS")

    # 4. Achievement
    service.save_achievement(user_id, "smoke_badge", {
        "name": "Temporary Test Badge",
        "unlocked": True
    })
    badges = service.get_achievements(user_id)
    assert "smoke_badge" in badges
    print("ACHIEVEMENT SAVE AND READ: PASS")

    # 5. Recommendations
    service.save_recommendations_batch(
        user_id,
        [{"title": "Temporary test recommendation"}],
        {"source": "firebase_smoke_test"}
    )
    recommendations = service.list_recommendations(user_id)
    assert any(
        r.get("meta", {}).get("source") == "firebase_smoke_test"
        for r in recommendations
    )
    print("RECOMMENDATION SAVE AND LIST: PASS")

    print("ALL FIVE STORAGE TESTS: PASS")

finally:
    # Delete only this unique temporary user's data.
    for collection_name in (
        "activities",
        "budgets",
        "achievements",
        "recommendations"
    ):
        for document in user_ref.collection(collection_name).stream():
            document.reference.delete()

    user_ref.delete()
    print("TEMPORARY TEST DATA CLEANUP: COMPLETE")
