# EcoTrack — Lakshmi's Assigned Contribution Snapshot

This folder is a focused extraction from the completed EcoTrack team project ZIP.
The team project documentation maps **Member 3 — `lakshmikd1986`** to:

- **Task 2.3:** Carbon Budget and Achievement Features
  - 2.3.1 Personal Carbon Budget
  - 2.3.2 Streak Tracking Logic
  - 2.3.3 Achievement Badge Evaluation
- **Task 3.1:** Flask Backend and REST API Services
  - 3.1.1 Flask application structure
  - 3.1.2 Carbon calculation and habit management APIs
  - 3.1.3 User settings/profile and achievement APIs

> Attribution note: This is an extracted contribution snapshot from the shared team implementation supplied as a ZIP. It is intended to make the assigned modules, dependencies, tests and documentation easy to review. Do not represent the entire team codebase as independently authored code. Preserve team attribution and use Git commits/PRs to document the files you personally reviewed, tested, adapted or extended.

## What is included

### Backend
- `backend/app.py` and `backend/app/`: Flask app factory, configuration, Pydantic request schemas, route blueprints, services, authentication middleware and JSON response helpers.
- `backend/app/services/budget_service.py`: daily/weekly/monthly budget windows, current and previous period emissions, remaining allowance, usage percentage and budget status.
- `backend/app/services/achievement_service.py`: eight achievement definitions, progress evaluation, three-consecutive-day streak calculation, and persisted unlock timestamps.
- `backend/app/routes/budget_routes.py` and `achievement_routes.py`: authenticated budget and achievement endpoints.
- `backend/app/routes/activity_routes.py`: activity CRUD, deterministic emissions calculation and automatic achievement re-evaluation.
- `backend/app/routes/auth_routes.py`: registration/login and authenticated profile retrieval/update.
- `backend/tests/`: pytest tests, including budget states, badge unlocking, activity CRUD, authentication and calculator behaviour.
- `backend/requirements.txt` and `backend/.env.example`: Python dependencies and a safe environment-variable template.

The complete backend package is retained because the Flask application factory imports and registers multiple route and service modules together.

### Frontend integration references
- `frontend/src/pages/BudgetPage.tsx`
- `frontend/src/pages/AchievementsPage.tsx`
- `frontend/src/services/api.ts`
- `frontend/src/types/index.ts`
- Supporting state/toast components and package manifests.

These are the relevant UI/API integration files, not a complete standalone frontend application.

### Documentation
- `docs/api-documentation.md`
- `docs/architecture.md`
- `docs/testing-report.md`
- `docs/deliverables-summary.md`

## Task-to-code mapping

| Assigned work | Main implementation |
|---|---|
| 2.3.1 Personal carbon budget | `backend/app/services/budget_service.py`, `backend/app/routes/budget_routes.py`, `frontend/src/pages/BudgetPage.tsx` |
| 2.3.2 Streak tracking | `_max_consecutive_days()` in `backend/app/services/achievement_service.py`; used by the `consistent_tracker` badge |
| 2.3.3 Achievement badge evaluation | `backend/app/services/achievement_service.py`, `backend/app/routes/achievement_routes.py`, `frontend/src/pages/AchievementsPage.tsx` |
| 3.1.1 Flask structure | `backend/app.py`, `backend/app/__init__.py`, `backend/app/config/`, `backend/app/routes/` |
| 3.1.2 Carbon calculation & habit APIs | `backend/app/routes/calculation_routes.py`, `backend/app/routes/activity_routes.py`, `backend/app/services/carbon_calculator.py`, `backend/app/models/schemas.py` |
| 3.1.3 User settings & achievement APIs | `backend/app/routes/auth_routes.py` (profile GET/PUT), `backend/app/routes/achievement_routes.py`, `backend/app/models/schemas.py` |

## Behaviour visible in the implementation

### Personal carbon budget
- Supports `daily`, `weekly` and `monthly` periods.
- Calculates actual emissions from stored activities.
- Returns remaining allowance, usage percentage and category breakdown.
- Compares emissions with the previous matching period.
- Uses these states: `Within Budget`, `Approaching Budget Limit` (80% or more, up to 100%), and `Budget Exceeded` (over 100%).

### Streaks and achievements
- A tracking day counts when at least one activity exists for that calendar date.
- The streak helper finds the longest consecutive-day run across recorded activity dates.
- `Consistent Tracker` unlocks at three consecutive days.
- The evaluator defines eight badges and calculates progress from actual activities and configured budgets.
- Unlock timestamps are preserved once a badge is earned.

### Important implementation scope note
The streak is calculated inside the achievement evaluation service; the extracted code does **not** define a separate streak REST endpoint or a dedicated streak-history table. The UI obtains badge progress through the achievements API.

## Setup

Use Python 3.10+ (the original project README specifies Python 3.10).

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python app.py
```

Backend runs on `http://localhost:5000` by default.

Run tests:

```powershell
cd backend
python -m pytest -v
```

The tests use a temporary local JSON store through the pytest fixture. They do not require committing Firebase credentials.

## Security and extraction exclusions

The original ZIP contained local environment files, a virtual environment, and local datastore content. They have intentionally been excluded:
- `.env` files (may contain secrets)
- `.venv/`, caches and compiled Python files
- `backend/local_data/ecotrack_store.json` (local application data)

Only `backend/.env.example` is included. Never commit real API keys, Firebase service-account JSON, passwords or local user data.

## GitHub contribution workflow

Before pushing, inspect the target repository and agree with your team whether these modules should be added to the shared repository directly or through a feature branch / pull request. Keep commits scoped and truthful, for example:

- `feat: add carbon budget progress and status evaluation`
- `feat: implement streak-based achievement evaluation`
- `feat: add Flask budget and achievement API routes`
- `test: cover budget thresholds and badge unlock conditions`
- `docs: document assigned budget and achievement APIs`

Do not commit this extracted snapshot over an existing team project without first comparing the repository contents.
