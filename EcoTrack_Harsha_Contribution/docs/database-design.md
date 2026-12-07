# EcoTrack — Database Design (Task 3.2 / Deliverable 3)

**Original Assignment:** Member 4 — hariompup17

---

## 1. Firestore Collection Hierarchy

```
users/{userId}
  ├── activities/{activityId}
  ├── budgets/{period}              (daily | weekly | monthly)
  ├── achievements/{badgeId}
  └── recommendations/{batchId}

emission_factors/{factorId}
```

## 2. Document Schemas

### `users/{userId}`
- `user_id` (string): Unique user identifier
- `name` (string), `email` (string), `password_hash` (string, Werkzeug PBKDF2/scrypt hash — never returned in API responses)
- `location` (string), `household_size` (int), `primary_commute` (string), `diet_preference` (string)
- `created_at` (ISO-8601 timestamp), `updated_at` (ISO-8601 timestamp)

### `users/{userId}/activities/{activityId}`
- `id` (string), `user_id` (string)
- `category` (`transportation` | `food` | `energy`)
- `activity_type` (string), `label` (string)
- `input_quantity` (float), `input_unit` (string)
- `base_quantity` (float), `base_unit` (string)
- `emission_factor` (float), `factor_unit` (string), `factor_source` (string), `geography` (string), `is_approximate` (bool)
- `co2e_kg` (float), `calculation_source` (string)
- `activity_date` (`YYYY-MM-DD`), `notes` (string), `metadata` (map), `external_estimate` (map | null)
- `created_at`, `updated_at`

### `users/{userId}/budgets/{period}`
- `id` (`daily` | `weekly` | `monthly`), `user_id` (string), `period` (string)
- `amount_kg` (float), `unit` (`kg CO2e`), `start_date` (`YYYY-MM-DD`), `end_date` (`YYYY-MM-DD`)
- `created_at`, `updated_at`

### `users/{userId}/achievements/{badgeId}`
- `id` (string), `name` (string), `description` (string), `condition` (string), `icon` (string)
- `unlocked` (bool), `progress_percentage` (int 0–100), `unlocked_at` (ISO-8601 | null)

### `users/{userId}/recommendations/{batchId}`
- `id` (string), `user_id` (string)
- `recommendations` (array of `{title, description, category, priority, reason, suggested_action, potential_impact}`)
- `meta` (`{model, provider, total_emissions_kg}`), `created_at`

## 3. Security Rules & Indexes
- Firestore rules are defined in `backend/firestore.rules` enforcing `request.auth != null && request.auth.uid == userId` on all user subcollections.
- Composite indexes are defined in `backend/firestore.indexes.json` for `activities(category, activity_date DESC)` and `recommendations(created_at DESC)`.
- When Firebase credentials are not configured in local development, `DataStoreService` in `backend/app/services/firebase_service.py` mirrors this exact structure in a thread-safe local JSON store (`USE_LOCAL_STORE_FALLBACK=true`).
