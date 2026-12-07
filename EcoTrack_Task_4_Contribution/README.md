# EcoTrack — Task 4 Contribution Package

This package contains the original EcoTrack project files relevant to **Member 5 — sharaarjumand**, as identified in the original `docs/deliverables-summary.md` responsibility mapping.

## Assigned responsibilities

### Task 4.1 — Develop Application Layout and Navigation

Original implementation retained:
- `frontend/src/App.tsx` — application providers and React Router route definitions.
- `frontend/src/layouts/DashboardLayout.tsx` — authenticated application shell, desktop sidebar, mobile navigation drawer, route links, user identity area, sign-out action, header and nested page outlet.
- `frontend/src/components/ProtectedRoute.tsx` — route access guard.
- `frontend/src/context/AuthContext.tsx` — authentication state, persisted token bootstrap, login, registration, logout and profile refresh.
- `frontend/src/pages/LandingPage.tsx`, `LoginPage.tsx`, `RegisterPage.tsx` — public and authentication screens required by the route table.
- `frontend/src/main.tsx`, `frontend/index.html`, `frontend/src/index.css` — React entry point and application styling/bootstrap.

The route table includes Dashboard, Track Activities, My Activities, Carbon Budget, AI Recommendations, Analytics, Achievements and Profile/Settings. The authenticated routes are nested under `ProtectedRoute` and `DashboardLayout`.

### Task 4.2 — Develop Dashboard and Data Visualisation Components

Original implementation retained:
- `frontend/src/pages/DashboardPage.tsx` — dashboard data loading and KPI/chart presentation.
- `frontend/src/pages/AnalyticsPage.tsx` — historical analytics with selectable 7, 14, 30 and 90-day ranges.
- `frontend/src/components/StatCard.tsx` — reusable statistic/KPI card.
- `frontend/src/components/StateViews.tsx` — loading, error/retry and empty-state components.
- `frontend/src/types/index.ts` — typed analytics, budget, achievement, activity and recommendation response structures.

The dashboard requests analytics, budgets, achievements and recommendation history. It displays total, daily, weekly and monthly emissions, activity count, achievement progress, a 14-day emissions trend, category visualisations, budget context and recent recommendations. The analytics page displays category-wise daily trends and weekly comparisons using Recharts. Data is sourced from API responses; this package does not replace the original calculations with mock dashboard data.

### Task 4.3 — Integrate Frontend Components with Backend APIs

Original frontend integration retained:
- `frontend/src/services/api.ts` — shared Axios client, configurable API base URL, bearer-token request interceptor, response error handling and typed API functions.
- `frontend/src/context/AuthContext.tsx` — authentication API integration and token lifecycle.
- `frontend/src/services/firebase.ts` — optional Firebase Web SDK setup.
- `frontend/src/types/index.ts` — shared TypeScript data contracts.
- `frontend/.env.example` and `backend/.env.example` — variable templates only; real `.env` files are excluded.

Backend support retained so the integration can be run and tested:
- `backend/app.py` and `backend/app/` — Flask application factory, route blueprints, authentication middleware, response helpers, configuration and service modules used by the frontend API endpoints.
- `backend/requirements.txt` — backend dependencies.
- `backend/tests/` and `backend/pytest.ini` — original backend test suite and pytest configuration.
- `docs/api-documentation.md`, `docs/architecture.md` — endpoint and data-flow documentation.

The frontend API client defaults to `http://localhost:5000/api` and can be overridden using `VITE_API_BASE_URL`. The Vite development server proxies `/api` to `http://127.0.0.1:5000`.

## Features represented by these files

- Responsive desktop sidebar and mobile drawer navigation.
- Protected routes for signed-in users and public landing/login/register routes.
- User session restoration from `ecotrack_token`, sign-in, registration and sign-out.
- Dashboard KPI cards and chart visualisations for carbon emissions.
- Daily, weekly and category-wise emissions analytics.
- Loading, error/retry and no-data UI states.
- API requests for authentication, activity records, calculations, budgets, achievements, recommendations and analytics.
- Automatic bearer-token attachment and centralized API error messages.
- Flask API support for the frontend's REST integration.

## Source structure

```text
EcoTrack_Task_4_Contribution/
├── README.md
├── LICENSE
├── .gitignore
├── frontend/
│   ├── .env.example
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   ├── postcss.config.js
│   ├── tsconfig.json
│   ├── vite.config.ts
│   └── src/
│       ├── App.tsx
│       ├── main.tsx
│       ├── index.css
│       ├── components/
│       ├── context/
│       ├── layouts/
│       ├── pages/
│       ├── services/
│       ├── types/
│       └── utils/
├── backend/
│   ├── .env.example
│   ├── app.py
│   ├── pytest.ini
│   ├── requirements.txt
│   ├── app/
│   │   ├── config/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── services/
│   │   └── utils/
│   └── tests/
└── docs/
    ├── api-documentation.md
    ├── architecture.md
    ├── deliverables-summary.md
    ├── testing-report.md
    └── user-guide.md
```

The frontend source includes all original routed page modules because `App.tsx` imports them and a complete TypeScript/Vite build requires those imports to resolve. The backend application package is retained as a unit because its Flask application factory registers and imports the route and service modules together. These supporting files are included for build/runtime integrity, not as a claim that they are all part of Member 5's original assignment.

## Technologies and dependencies

### Frontend

- React 18.3.1 and React DOM 18.3.1
- TypeScript 5.7.3
- Vite 6.1.0 and `@vitejs/plugin-react`
- React Router DOM 7.1.5
- Tailwind CSS 4.0.9 and PostCSS
- Recharts 2.15.1
- Axios 1.7.9
- Lucide React 0.475.0
- Firebase Web SDK 11.4.0 (optional configuration)

Install exact resolved frontend packages using the included lockfile with `npm ci`.

### Backend support

- Python / Flask 3.1.3
- Flask-CORS 6.0.5
- Firebase Admin 7.8.0
- Groq 1.7.0
- Requests 2.34.2
- python-dotenv 1.2.4
- Pydantic 2.14.4
- PyJWT 2.15.1
- pytest 9.2.0

Exact backend package pins are in `backend/requirements.txt`.

## Setup and execution

Run the backend and frontend in separate terminals. Commands below are for Windows PowerShell; use the equivalent activation command for other shells.

### 1. Backend setup

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Review `backend/.env`. For local development without Firebase credentials, keep `USE_LOCAL_STORE_FALLBACK=true`. Set a private `SECRET_KEY` before using the application beyond local testing. Optional integrations require their own credentials (`GROQ_API_KEY`, Firebase credentials and/or `CARBON_INTERFACE_API_KEY`). Do not commit `.env` or credentials.

Start the API:

```powershell
python app.py
```

The backend listens on `http://localhost:5000` by default. Health endpoint: `http://localhost:5000/api/health`.

The local JSON datastore is created by the backend at `backend/local_data/ecotrack_store.json` when using local fallback. It is runtime data and intentionally is not bundled in this contribution ZIP.

### 2. Frontend setup

In a second terminal:

```powershell
cd frontend
npm ci
Copy-Item .env.example .env
npm run dev
```

The Vite development server normally runs at `http://localhost:5173`. The included `.env.example` sets `VITE_API_BASE_URL=http://localhost:5000/api`. The same API base URL can be configured in `frontend/.env` if required.

For a production build:

```powershell
npm run build
```

To preview the generated build:

```powershell
npm run preview
```

## Testing instructions

### Backend tests

From the `backend` directory with its virtual environment active:

```powershell
python -m pytest -v
```

The included tests cover API activity flows, budgets and achievements, carbon calculation and external-service configuration/behaviour. Test fixtures use temporary local data stores; they do not need the project's runtime user data file.

### Frontend validation

From the `frontend` directory:

```powershell
npm run build
```

The build script runs TypeScript project checks (`tsc -b`) and then the Vite production build. No dedicated frontend unit-test script is defined in the original `package.json`; do not interpret a successful build as a frontend unit-test run.

### Manual integration checks

1. Start the Flask backend and confirm `/api/health` responds.
2. Start the Vite frontend and open `http://localhost:5173`.
3. Register or sign in using the local API mode.
4. Confirm the authenticated layout and navigation links load the expected pages.
5. Log an activity through the existing Track Activities page.
6. Open Dashboard and Analytics and confirm the returned totals and chart series reflect stored activity data.
7. Change the analytics date range and verify the page reloads the selected range.
8. Sign out and confirm protected pages require authentication.

## Relevant documentation and test evidence

- `docs/deliverables-summary.md` — original team responsibility mapping and deliverable map.
- `docs/api-documentation.md` — REST endpoints and authentication requirements.
- `docs/architecture.md` — original frontend/backend architecture and API flow.
- `docs/testing-report.md` — original team's recorded backend and frontend build validation results. These are historical results recorded in the source project, not a claim that the current ZIP was re-tested during packaging.
- `docs/user-guide.md` — original environment setup and demo workflow.

## Attribution and scope

The original responsibility mapping identifies **Member 5 — sharaarjumand** for Tasks 4.1, 4.2 and 4.3. This package preserves the original implementation and team documentation. It does not rewrite the source or claim ownership of the complete EcoTrack application. Backend modules, other routed frontend pages and shared configuration are included only where needed to make the assigned frontend contribution buildable, runnable and testable. Original attribution for other members' work remains in `docs/deliverables-summary.md` and the relevant documentation.
