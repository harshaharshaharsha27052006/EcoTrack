# EcoTrack — Assigned Work Package (Tasks 1.3, 2.1 and 2.2)

This archive is extracted from the completed EcoTrack team project ZIP supplied for this conversation. It preserves the original project folder structure and includes the application source, supporting modules, dependency manifests, tests, configuration templates, and project documentation needed to inspect and work with the assigned areas.

## Assigned responsibilities (from `docs/deliverables-summary.md`)

**Member 2 — megacharan88**

### Task 1.3 — Configure Development Environment and External Services
- 1.3.1 Configure Development Tools
- 1.3.2 Configure Firebase Services
- 1.3.3 Configure External API Credentials

### Milestone 2 — Core Carbon Tracking and Application Functionality Development

**Task 2.1 — Develop Daily Habit Logging Module**
- 2.1.1 Implement Travel Activity Logging
- 2.1.2 Implement Food Consumption Logging
- 2.1.3 Implement Household Energy Logging

**Task 2.2 — Develop Carbon Footprint Calculation Engine**
- 2.2.1 Implement Transportation Emission Calculation
- 2.2.2 Implement Food Emission Calculation
- 2.2.3 Implement Household Energy Emission Calculation

## Main implementation locations

- `backend/app/config/settings.py` — environment and external-service settings
- `backend/requirements.txt` — Python dependencies
- `backend/.env.example` — backend configuration template
- `frontend/package.json` and `frontend/package-lock.json` — frontend dependencies
- `frontend/.env.example` — frontend configuration template
- `frontend/src/services/firebase.ts` — Firebase Web SDK configuration
- `backend/app/routes/activity_routes.py` — activity logging endpoints
- `backend/app/models/schemas.py` — activity input validation
- `frontend/src/pages/TrackActivityPage.tsx` — daily activity entry UI
- `frontend/src/pages/ActivitiesPage.tsx` — activity history and management UI
- `backend/app/config/emission_factors.py` — documented emission factors
- `backend/app/services/carbon_calculator.py` — unit conversion and CO2e calculations
- `backend/app/routes/calculation_routes.py` — calculation endpoints
- `backend/tests/` — backend test suite, including calculator and activity tests
- `docs/` — project requirements, architecture, API, testing, user guide, and official task mapping

## Why this archive contains supporting files beyond the main task files

The Flask app registers multiple blueprints and shared services, while the React app imports shared contexts, components, API services, and types. The related backend and frontend source trees are therefore retained so the assigned modules can be inspected and run without missing imports. Other team members' modules remain present as project dependencies; their inclusion does not change the official responsibility mapping.

## Setup overview

### Backend (PowerShell)

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python app.py
```

Edit `backend/.env` with your own local values. For local testing without Firebase credentials, follow the documented local fallback setting in `.env.example` and the project documentation.

### Frontend (PowerShell, in a second terminal)

```powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run dev
```

Set the frontend API URL in `frontend/.env` to match the backend URL configured for your local run.

### Tests

```powershell
cd backend
pytest -v
```

## Security and packaging notes

- Real `.env` files were intentionally excluded. They may contain API keys, Firebase credentials, or other secrets.
- Virtual environments, `node_modules`, caches, compiled frontend output, and local runtime data were excluded. Recreate dependencies using the manifests above.
- Never commit real API keys, Firebase service-account JSON files, passwords, or private credentials to GitHub.
- This package is a source extraction from the team's completed project, not a claim that every included line was independently authored by the package recipient. Use the team's agreed contribution and attribution process when committing or presenting it.
