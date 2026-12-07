# EcoTrack: AI-Powered Personal Carbon Footprint Monitoring & Sustainability Recommendation System

EcoTrack is a full-stack web application that enables individuals to monitor daily carbon emissions across **Transportation**, **Food Consumption**, and **Household Energy**, manage personalized carbon budgets, unlock sustainability badges, explore historical analytics, and receive AI-generated recommendations powered by **Groq LLM**.

---

## Key Features
- **Daily Habit Logging:** Track 20+ documented activity types across transportation, food, and household energy with unit conversions (`km`, `miles`, `serving`, `kg`, `kWh`, `cylinder`, etc.) and full CRUD + date/category filtering.
- **Deterministic Carbon Calculation Engine:** Uses documented Indian (CEA v19.0, India GHG Program, ARAI, MoEFCC) and international (IPCC 2006, DEFRA 2024, Poore & Nemecek 2018) emission factors in kg CO₂e.
- **Carbon Interface API v1 Integration:** Optional external verification for supported electricity, vehicle, and flight estimates with graceful fallback.
- **Carbon Budget Management:** Daily, weekly, and monthly CO₂e budgets with remaining allowance, usage percentage, previous-period comparison, and status alerts (`Within Budget`, `Approaching Budget Limit`, `Budget Exceeded`).
- **Dynamic Achievement System:** 8 sustainability badges evaluated strictly against stored user activities and budgets.
- **Groq AI Sustainability Coach:** Context-aware recommendations grounded in real user activity data and deterministic calculator savings.
- **Interactive Dashboard & Analytics:** Recharts visualizations for 7/14/30/90-day trends, 8-week stacked history, and category breakdowns.

## Technology Stack
- **Frontend:** React 18, TypeScript, Tailwind CSS v4, React Router v7, Recharts, Lucide React, Axios
- **Backend:** Python 3.10, Flask, Flask-CORS, Pydantic, PyJWT, Werkzeug
- **Database & Auth:** Firebase Firestore & Firebase Admin SDK (with thread-safe local JSON store fallback for credential-free development)
- **AI & External APIs:** Groq Python SDK, Carbon Interface API v1

## Folder Structure
```text
EcoTrack/
├── backend/
│   ├── app/
│   │   ├── config/          # Settings & documented emission factors
│   │   ├── models/          # Pydantic validation schemas
│   │   ├── routes/          # 8 modular REST API blueprints
│   │   ├── services/        # Calculator, Firestore, Groq, Carbon Interface, Budgets, Achievements, Analytics
│   │   └── utils/           # Auth middleware, rate limiter, JSON responses
│   ├── tests/               # Pytest unit & integration test suite (20 tests)
│   ├── app.py               # Flask entrypoint
│   ├── firestore.rules      # Firestore user-isolation security rules
│   ├── firestore.indexes.json
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/      # ProtectedRoute, StatCard, StateViews
│   │   ├── context/         # AuthContext, ToastContext
│   │   ├── layouts/         # Responsive DashboardLayout
│   │   ├── pages/           # Landing, Login, Register, Dashboard, Track, Activities, Budget, Recommendations, Analytics, Achievements, Profile
│   │   ├── services/        # Axios API client & optional Firebase Web SDK
│   │   └── types/           # TypeScript interfaces
│   ├── package.json
│   └── .env.example
├── docs/
│   ├── requirements.md
│   ├── architecture.md
│   ├── database-design.md
│   ├── api-documentation.md
│   ├── testing-report.md
│   ├── user-guide.md
│   └── deliverables-summary.md
├── .gitignore
├── LICENSE
└── README.md
```

## Quick Start

### 1. Backend
```powershell
cd backend
.\.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python app.py
```

### 2. Frontend
```powershell
cd frontend
npm install
copy .env.example .env
npm run dev
```

### 3. Run Tests & Build
```powershell
# Backend tests (20/20 passing)
cd backend
.\.venv\Scripts\pytest.exe -v

# Frontend TypeScript & Vite production build
cd frontend
npm run build
```

## Team Contributions
- **Harsha:** Requirement Analysis (Task 1.1) & System Architecture (Task 1.2)
- **megacharan88:** Environment Setup (Task 1.3), Daily Habit Logging (Task 2.1), Carbon Calculation Engine (Task 2.2)
- **lakshmikd1986:** Carbon Budgets & Achievements (Task 2.3), Flask Backend & REST APIs (Task 3.1)
- **hariompup17:** Firebase & External Data Services (Task 3.2), Groq AI Eco Recommendations (Task 3.3)
- **sharaarjumand:** Application Layout & Navigation (Task 4.1), Dashboard & Visualizations (Task 4.2), Frontend-Backend Integration (Task 4.3)
- **syednumannuman2:** Full-Stack Integration (Task 5.1), Testing & Quality Validation (Task 5.2), Deployment & Demonstration (Task 5.3)



**My Contribution**
- **lakshmikd1986:** Carbon Budgets & Achievements (Task 2.3), Flask Backend & REST APIs (Task 3.1)
# EcoTrack – Contribution Documentation

**Contributor:** `lakshmikd1986`  
**Project:** EcoTrack – AI-Powered Personal Carbon Footprint Monitoring & Sustainability Recommendation System  
**Assigned work:** Task 2.3 and Task 3.1

> **Contribution scope:** This document describes the modules mapped to `lakshmikd1986` in the EcoTrack team's project README. The implementation is part of the shared team codebase. This documentation is intended to identify the assigned modules and make them easier to review; it does not claim that the entire project was independently developed by one contributor.

---

## 1. Project Overview

EcoTrack is a full-stack application for monitoring personal carbon emissions from transportation, food consumption, and household energy. Users can record activities, calculate their CO₂-equivalent emissions, manage personal carbon budgets, track achievements, view analytics, and receive sustainability recommendations.

### Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React, TypeScript, Tailwind CSS, React Router, Recharts, Lucide React, Axios |
| Backend | Python 3.10+, Flask, Flask-CORS, Pydantic, PyJWT, Werkzeug |
| Database and authentication | Firebase Firestore, Firebase Admin SDK, local JSON-store fallback |
| AI and external services | Groq SDK, Carbon Interface API |

---

## 2. Assigned Responsibilities

### Task 2.3 – Implement Carbon Budget and Achievement Features

#### 2.3.1 – Implement Personal Carbon Budget

**Relevant files**
- `backend/app/services/budget_service.py`
- `backend/app/routes/budget_routes.py`
- `frontend/src/pages/BudgetPage.tsx`

**Implemented behaviour**
- Supports daily, weekly, and monthly carbon-budget periods.
- Calculates actual emissions from the user's stored activities within the selected period.
- Calculates the previous matching period's emissions for comparison.
- Calculates remaining budget and percentage used.
- Provides an emissions breakdown for transportation, food, and energy.
- Returns a status based on budget usage:
  - `Within Budget` – below 80%.
  - `Approaching Budget Limit` – from 80% through 100%.
  - `Budget Exceeded` – above 100%.
- Returns `No Budget Set` when a usable budget has not been configured.

The budget service separates date-range calculation from budget evaluation, making the progress calculation reusable by the API routes.

#### 2.3.2 – Develop Streak Tracking Logic

**Relevant file**
- `backend/app/services/achievement_service.py`

**Implemented behaviour**
- Uses recorded activity dates to calculate the longest run of consecutive calendar days.
- The helper function `_max_consecutive_days()` performs the streak calculation.
- The `Consistent Tracker` achievement is unlocked when the user records activity on at least three consecutive days.
- Streak progress contributes to the achievement progress response.

**Implementation note:** Streak calculation is part of the achievement evaluation service. The inspected implementation does not expose a separate streak REST endpoint.

#### 2.3.3 – Implement Achievement Badge Evaluation

**Relevant files**
- `backend/app/services/achievement_service.py`
- `backend/app/routes/achievement_routes.py`
- `frontend/src/pages/AchievementsPage.tsx`

**Implemented behaviour**
- Defines eight achievement badges.
- Evaluates badge conditions against stored user activities and carbon-budget information.
- Calculates progress towards badge conditions.
- Returns unlocked and locked achievement information.
- Preserves the original unlock timestamp after a badge has been earned.
- Re-evaluates achievements when activities or budgets are created, updated, or deleted.

**Badge definitions in the implementation**

1. First Step
2. Consistent Tracker
3. Budget Champion
4. Green Commuter
5. Eco Foodie
6. Energy Saver
7. Carbon Reducer
8. Sustainability Star

---

### Task 3.1 – Develop Flask Backend and REST API Services

#### 3.1.1 – Configure Flask Application Structure

**Relevant files**
- `backend/app.py`
- `backend/app/__init__.py`
- `backend/app/config/`
- `backend/app/models/`
- `backend/app/routes/`
- `backend/app/services/`
- `backend/app/utils/`

**Implemented structure**
- `app.py` is the Flask application entry point.
- `create_app()` creates and configures the Flask application.
- Flask-CORS configures cross-origin access.
- The data-store service is initialized and attached to the Flask application.
- API modules are registered as Flask blueprints.
- Shared utilities provide authentication middleware, rate limiting, and standardized JSON responses.
- Application-level handlers provide consistent responses for common HTTP errors.

#### 3.1.2 – Develop Carbon Calculation and Habit Management APIs

**Relevant files**
- `backend/app/routes/calculation_routes.py`
- `backend/app/routes/activity_routes.py`
- `backend/app/services/carbon_calculator.py`
- `backend/app/config/emission_factors.py`
- `backend/app/models/schemas.py`

**Implemented behaviour**
- Provides emission-factor reference data.
- Provides authenticated carbon-calculation preview endpoints.
- Supports calculation routes for transportation, food, and household energy.
- Validates incoming request data using Pydantic schemas.
- Records user activities and calculates their CO₂-equivalent emissions.
- Supports listing, retrieving, updating, and deleting activities.
- Recalculates emissions when relevant activity fields are updated.
- Re-evaluates achievements after activity changes.
- Supports optional Carbon Interface verification for supported estimates.

#### 3.1.3 – Develop User Settings and Achievement APIs

**Relevant files**
- `backend/app/routes/auth_routes.py`
- `backend/app/routes/achievement_routes.py`
- `backend/app/models/schemas.py`

**Implemented behaviour**
- Provides registration and login endpoints.
- Supports authenticated profile retrieval and profile updates.
- Uses password hashing for password-based accounts.
- Issues JWT access tokens for the application's authenticated API flow.
- Removes the password hash from user objects returned by profile/authentication responses.
- Provides endpoints to list available badges, retrieve a user's achievement progress, and trigger achievement re-evaluation.

---

## 3. API Endpoint Reference

The following endpoints are implemented in the inspected backend route modules.

### Carbon Budgets

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/budgets` | Retrieve daily, weekly, and monthly budget progress |
| GET | `/api/budgets/<period>` | Retrieve progress for one period |
| POST | `/api/budgets` | Create or update a budget |
| PUT | `/api/budgets/<period>` | Update the budget for a selected period |

Supported periods: `daily`, `weekly`, `monthly`.

### Achievements

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/achievements/available` | List the eight badge definitions |
| GET | `/api/achievements` | Evaluate and retrieve the authenticated user's achievements |
| POST | `/api/achievements/evaluate` | Trigger achievement evaluation |

### Carbon Calculations

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/calculations/factors` | Retrieve documented emission factors |
| POST | `/api/calculations/preview` | Preview an emissions calculation |
| POST | `/api/calculations/transportation` | Calculate transportation emissions |
| POST | `/api/calculations/food` | Calculate food emissions |
| POST | `/api/calculations/energy` | Calculate household-energy emissions |
| GET | `/api/calculations/summary` | Retrieve an emissions summary |

### Activities / Habit Management

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/activities` | Record an activity and calculate emissions |
| GET | `/api/activities` | List activities, with optional filters |
| GET | `/api/activities/<id>` | Retrieve one activity |
| PUT | `/api/activities/<id>` | Update an activity and recalculate emissions |
| DELETE | `/api/activities/<id>` | Delete an activity |

### User Authentication and Profile

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/auth/register` | Register a user |
| POST | `/api/auth/login` | Authenticate a user |
| GET | `/api/auth/profile` | Retrieve the authenticated user's profile |
| PUT | `/api/auth/profile` | Update the authenticated user's profile |

Protected endpoints require the authentication token in the request's `Authorization` header.

---

## 4. Backend Setup

Run these commands from the repository's `backend` directory.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python app.py
```

The backend's default port is configured through the application settings. The project documentation uses `http://localhost:5000` for local development.

### Run Backend Tests

```powershell
python -m pytest -v
```

The test suite uses a temporary local JSON store through its pytest fixture, so the tests do not require production user data.

### Dependencies

The backend dependency list is maintained in `backend/requirements.txt`. It includes Flask, Flask-CORS, Firebase Admin, Groq, Requests, python-dotenv, Pydantic, PyJWT, and pytest.

---

## 5. Configuration and Security

1. Create a local `.env` from `.env.example`.
2. Add required configuration values locally; never commit real secrets.
3. Keep Firebase service-account credentials, API keys, passwords, and tokens out of Git.
4. Do not commit local user-data stores, virtual environments, or generated cache files.
5. Use authenticated API routes with the access token where required.

The project supports Firestore and a local JSON-store fallback for development. External integrations such as Groq and Carbon Interface require their own configuration and may report an unconfigured state when credentials are absent.

---

## 6. Testing Information

The team's `docs/testing-report.md` records a backend test run with **20 tests passing**. It includes test scenarios for:
- Carbon-calculation and unit-conversion behaviour.
- Invalid calculation input handling.
- Activity API validation and CRUD operations.
- Authentication requirements and user-data isolation.
- Carbon-budget status transitions.
- Achievement unlocking.
- External-service unconfigured and mocked responses.

This is the result recorded in the supplied team's testing report; run the tests locally in your current checkout to verify its present state.

---

## 7. Contribution and Review Notes

This contribution snapshot identifies the files and responsibilities associated with Tasks 2.3 and 3.1 in the team's project documentation.

For an accurate contribution history:
- Review the extracted files and understand the implementation before presenting it.
- Record your own changes in focused commits.
- Do not claim work completed by other team members as solely your own.
- Coordinate with the team before merging duplicate files into the shared repository.

### Suggested commit messages

```text
docs: document Lakshmi's Task 2.3 and Task 3.1 scope
feat: improve personal carbon budget evaluation
feat: improve streak and achievement evaluation
test: add or update budget and achievement tests
```

---

## 8. Repository

Team repository:  
https://github.com/harshaharshaharsha27052006/EcoTrack
