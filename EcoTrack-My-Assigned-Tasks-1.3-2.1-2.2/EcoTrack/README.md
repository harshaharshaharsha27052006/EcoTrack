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
**megacharan88:** Environment Setup (Task 1.3), Daily Habit Logging (Task 2.1), Carbon Calculation Engine (Task 2.2)


  # EcoTrack --- My Assigned Contributions

This document describes the EcoTrack project work mapped to **Member 2
(`megacharan88`)** in the team's `docs/deliverables-summary.md`.

## Assigned responsibilities

### Task 1.3 --- Configure Development Environment and External Services

#### Subtask 1.3.1 --- Configure Development Tools

-   Prepare the Python/Flask backend environment.
-   Prepare the React, TypeScript and Vite frontend environment.
-   Install project dependencies using the backend requirements file and
    frontend npm package manifest.
-   Use the provided environment templates for local configuration.

#### Subtask 1.3.2 --- Configure Firebase Services

-   Configure the Firebase-related settings used by the application.
-   The project includes Firebase Admin SDK configuration on the backend
    and Firebase Web SDK configuration on the frontend.
-   The backend environment template supports service-account
    credentials through a file path or JSON value.
-   Local development can use the configured local-store fallback when
    Firebase credentials are not supplied.

#### Subtask 1.3.3 --- Configure External API Credentials

-   Configure optional Carbon Interface API credentials for supported
    external carbon estimates.
-   Keep API keys and service-account credentials in local environment
    files; never commit real secrets.
-   The project provides `.env.example` templates as configuration
    references.

### Task 2.1 --- Develop Daily Habit Logging Module

#### Subtask 2.1.1 --- Implement Travel Activity Logging

-   Support recording transportation-related activities as part of daily
    habit tracking.
-   Capture activity details through the tracking interface and submit
    them to the backend activity API.

#### Subtask 2.1.2 --- Implement Food Consumption Logging

-   Support recording food-consumption activities.
-   Use the activity logging flow and the project's supported units and
    activity categories.

#### Subtask 2.1.3 --- Implement Household Energy Logging

-   Support recording household energy activities, including the
    units/categories supported by the project.

The EcoTrack application describes daily habit logging for
transportation, food consumption and household energy, with activity
creation, editing, deletion, and date/category filtering. It supports
documented activity types and unit conversions such as `km`, `miles`,
`serving`, `kg`, `kWh`, and `cylinder`.

### Task 2.2 --- Develop Carbon Footprint Calculation Engine

#### Subtask 2.2.1 --- Implement Transportation Emission Calculation

-   Calculate transportation-related emissions using the project's
    configured emission factors and unit handling.

#### Subtask 2.2.2 --- Implement Food Emission Calculation

-   Calculate food-consumption emissions using the configured food
    emission factors.

#### Subtask 2.2.3 --- Implement Household Energy Emission Calculation

-   Calculate household-energy emissions using the configured energy
    emission factors.

The project describes a deterministic carbon calculation engine that
returns emissions in **kg CO₂e**. Its documented emission-factor
references include Indian sources (CEA v19.0, India GHG Program, ARAI
and MoEFCC) and international sources (IPCC 2006, DEFRA 2024, and Poore
& Nemecek 2018).

## Main implementation files

The following files are identified in the project as the main
implementation points related to these tasks. Other shared application
files may be required for the full application to run.

  ---------------------------------------------------------------------------------
  Responsibility                      Main project files
  ----------------------------------- ---------------------------------------------
  Backend development dependencies    `backend/requirements.txt`

  Backend environment template and    `backend/.env.example`,
  settings                            `backend/app/config/settings.py`

  Frontend development dependencies   `frontend/package.json`

  Frontend environment template and   `frontend/.env.example`,
  Firebase setup                      `frontend/src/services/firebase.ts`

  Activity API                        `backend/app/routes/activity_routes.py`

  Activity input validation           `backend/app/models/schemas.py`

  Activity tracking interface         `frontend/src/pages/TrackActivityPage.tsx`

  Activity management interface       `frontend/src/pages/ActivitiesPage.tsx`

  Frontend API client                 `frontend/src/services/api.ts`

  Emission factor definitions         `backend/app/config/emission_factors.py`

  Carbon calculation logic            `backend/app/services/carbon_calculator.py`

  Calculation API                     `backend/app/routes/calculation_routes.py`
  ---------------------------------------------------------------------------------

## Technology stack

-   **Backend:** Python 3.10, Flask, Flask-CORS, Pydantic
-   **Frontend:** React 18, TypeScript, Tailwind CSS, Vite
-   **Firebase:** Firebase Admin SDK and Firebase Web SDK
-   **External carbon service:** Carbon Interface API v1 (optional)
-   **Testing:** pytest

## Local setup

Run the commands from the project root in separate VS Code terminals.

### 1. Backend setup (Windows PowerShell)

``` powershell
cd backend
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python app.py
```

Edit `backend/.env` locally if you need to configure Firebase or Carbon
Interface. The example configuration enables the local-store fallback
for credential-free local development.

### 2. Frontend setup (second terminal)

``` powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run dev
```

The frontend environment template sets the backend API base URL to
`http://localhost:5000/api` by default.

### 3. Run backend tests and build the frontend

``` powershell
cd backend
python -m pytest -v
```

In a separate terminal:

``` powershell
cd frontend
npm run build
```

Run these checks in your own environment before claiming that they pass
for your local copy.

## Environment and secret handling

-   Do not commit `backend/.env` or `frontend/.env`.
-   Do not commit Firebase service-account JSON files.
-   Do not put API keys, passwords, tokens, or real user data in source
    code or Git history.
-   Commit only the `.env.example` templates with blank or placeholder
    values.
-   Keep `.venv`, `node_modules`, caches, and generated build output out
    of Git.

## GitHub contribution workflow

This work belongs in the team's existing EcoTrack repository:

`https://github.com/harshaharshaharsha27052006/EcoTrack`

Before copying files into the cloned repository: 1. Compare the ZIP
project with the latest GitHub version. 2. Check whether each target
file already exists and whether it has newer team changes. 3. Merge the
relevant changes rather than blindly replacing shared files. 4. Run the
backend tests and frontend build. 5. Review `git status` and ensure no
secrets or generated folders are staged. 6. Commit with a clear message
and push to an agreed team branch or submit a pull request.

Example commit message:

``` bash
git add <reviewed-files>
git commit -m "Implement daily activity logging and carbon calculations"
git push
```

## Contribution and attribution note

The team's `docs/deliverables-summary.md` maps Tasks 1.3, 2.1 and 2.2 to
**Member 2 --- `megacharan88`**. The source ZIP is a completed shared
team project. This README records the assigned task scope and the
related implementation locations; it does not claim that every file in
the full project was independently authored by one person. Describe only
the work you personally completed, configured, tested, or contributed
when presenting your individual contribution.

