# EcoTrack — Milestone 5 Contribution Package

**Project:** EcoTrack – AI-Powered Personal Carbon Footprint Monitoring and Sustainability Recommendation System  
**Assigned member:** Member 6 — `syednumannuman2` (as recorded in the original project documentation)  
**Assigned milestone:** Milestone 5 — Application Integration, Testing, Validation and Deployment

> **Attribution and source preservation:** This package is a focused selection of the existing team project ZIP. Application source files are preserved from that archive; they have not been rewritten or re-attributed. The original project documentation assigns Tasks 5.1–5.3 to Member 6. This README documents the assigned scope and identifies the included implementation; it does not claim that every included frontend or backend module was individually authored by Member 6.

---

## 1. Assigned tasks and scope

### 5.1 — Complete Full-Stack Application Integration

The included application source shows the integration points between the React/TypeScript frontend and Flask REST API:

- The React application is bootstrapped through `frontend/src/main.tsx` and routed through `frontend/src/App.tsx`.
- Shared authentication and notification state are provided by `frontend/src/context/AuthContext.tsx` and `frontend/src/context/ToastContext.tsx`.
- The API client in `frontend/src/services/api.ts` centralizes the backend base URL, JSON requests, bearer-token attachment, and response error handling.
- `frontend/vite.config.ts` configures the Vite development server on port 5173 and proxies `/api` requests to the Flask service on port 5000.
- The Flask application factory in `backend/app/__init__.py` configures CORS, initializes the data store, registers the API blueprints, and installs common HTTP error handlers.
- `backend/app.py` is the Flask startup entrypoint.
- Backend route, service, schema, configuration, and utility modules are included because they are required for the integrated application to run.

### 5.2 — Perform Application Testing and Quality Validation

The original project includes a pytest suite and a testing report:

- `backend/tests/test_carbon_calculator.py` — carbon calculation, unit conversion, zero/negative quantity, unsupported unit, and fallback cases.
- `backend/tests/test_api_activities.py` — API health/authentication, activity CRUD, analytics consistency, validation, and user-isolation scenarios.
- `backend/tests/test_budgets_achievements.py` — budget state and achievement evaluation scenarios.
- `backend/tests/test_external_services.py` — optional Groq and Carbon Interface configuration, unsupported-region, and mocked-success behavior.
- `backend/tests/conftest.py` — shared test fixtures.
- `backend/pytest.ini` — pytest configuration.
- `docs/testing-report.md` — original test-case report and recorded results.

The report in the source ZIP records **20 backend tests passing** and a successful frontend TypeScript/Vite production build. These are results recorded by the supplied project documentation; they were not independently rerun while preparing this extraction. A fresh run should be performed in the target development environment using the commands in Section 5.

### 5.3 — Configure Deployment and Prepare Final Demonstration

Included setup and demonstration material:

- Backend and frontend environment-variable templates: `backend/.env.example` and `frontend/.env.example`.
- Frontend development/proxy configuration: `frontend/vite.config.ts`.
- Firestore deployment-support files: `backend/firestore.rules` and `backend/firestore.indexes.json`.
- Local startup and optional ngrok demonstration steps: `docs/user-guide.md`.
- Dependency manifests: `backend/requirements.txt`, `frontend/package.json`, and `frontend/package-lock.json`.

**Deployment limitation found during inspection:** the supplied ZIP does not contain a Dockerfile, Docker Compose file, CI/CD workflow, or hosting-provider deployment manifest. The documented deployment preparation is local startup plus optional ngrok-based public demonstration. No live deployment is claimed by this package.

---

## 2. Included functionality

The source code retained in this package supports the project's documented full-stack features:

- User registration, login, profile access, and authenticated API requests.
- Daily activity logging and activity management for transportation, food, and household energy.
- Deterministic carbon-emission calculations using configured emission factors.
- Carbon calculation preview and optional Carbon Interface verification.
- Firebase Firestore persistence with a local JSON fallback for development.
- Carbon budgets and budget-progress reporting.
- Sustainability achievements/badges.
- Analytics summaries and dashboard visualizations.
- AI sustainability recommendations through the optional Groq integration.
- Frontend pages for landing, authentication, dashboard, activity tracking/history, budgets, recommendations, analytics, achievements, and profile.

The included project documentation describes these features and their API/data flow. Optional third-party services require valid credentials and may report an unconfigured state when credentials are absent.

---

## 3. Package structure and exact source locations

```text
EcoTrack_Milestone5_Contribution/
├── README.md
├── .gitignore
├── LICENSE
├── backend/
│   ├── .env.example
│   ├── app.py
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config/
│   │   │   ├── __init__.py
│   │   │   ├── emission_factors.py
│   │   │   └── settings.py
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── schemas.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── achievement_routes.py
│   │   │   ├── activity_routes.py
│   │   │   ├── analytics_routes.py
│   │   │   ├── auth_routes.py
│   │   │   ├── budget_routes.py
│   │   │   ├── calculation_routes.py
│   │   │   ├── recommendation_routes.py
│   │   │   └── system_routes.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── achievement_service.py
│   │   │   ├── analytics_service.py
│   │   │   ├── budget_service.py
│   │   │   ├── carbon_calculator.py
│   │   │   ├── carbon_interface_service.py
│   │   │   ├── firebase_service.py
│   │   │   └── groq_service.py
│   │   └── utils/
│   │       ├── __init__.py
│   │       ├── auth_middleware.py
│   │       ├── rate_limiter.py
│   │       └── responses.py
│   ├── firestore.indexes.json
│   ├── firestore.rules
│   ├── pytest.ini
│   ├── requirements.txt
│   └── tests/
│       ├── conftest.py
│       ├── test_api_activities.py
│       ├── test_budgets_achievements.py
│       ├── test_carbon_calculator.py
│       └── test_external_services.py
├── docs/
│   ├── api-documentation.md
│   ├── architecture.md
│   ├── deliverables-summary.md
│   ├── testing-report.md
│   └── user-guide.md
└── frontend/
    ├── .env.example
    ├── index.html
    ├── package.json
    ├── package-lock.json
    ├── postcss.config.js
    ├── tsconfig.json
    ├── vite.config.ts
    └── src/
        ├── App.tsx
        ├── main.tsx
        ├── index.css
        ├── components/
        ├── context/
        ├── layouts/
        ├── pages/
        ├── services/
        ├── types/
        └── vite-env.d.ts
```

The `frontend/src/components`, `context`, `layouts`, `pages`, `services`, and `types` folders contain the original source modules from the ZIP. See the actual files in those folders for their full names and implementation.

### Key integration files

| Purpose | File |
|---|---|
| Flask application factory and blueprint registration | `backend/app/__init__.py` |
| Flask startup entrypoint | `backend/app.py` |
| Frontend root/routing | `frontend/src/App.tsx` |
| Frontend bootstrap | `frontend/src/main.tsx` |
| API client and token interceptor | `frontend/src/services/api.ts` |
| Frontend/backend dev proxy | `frontend/vite.config.ts` |
| Authentication state | `frontend/src/context/AuthContext.tsx` |
| API endpoint reference | `docs/api-documentation.md` |
| System integration/data flow | `docs/architecture.md` |
| Automated tests | `backend/tests/` |
| Test results as recorded in the original project | `docs/testing-report.md` |
| Startup and demonstration guide | `docs/user-guide.md` |

---

## 4. Technologies and dependencies

### Frontend

- React 18 and React DOM
- TypeScript
- Vite
- React Router
- Axios
- Recharts
- Lucide React
- Tailwind CSS v4 / PostCSS

The exact frontend dependency versions/ranges are recorded in `frontend/package.json`; `frontend/package-lock.json` is included for reproducible npm installation.

### Backend

- Python (the original project README specifies Python 3.10)
- Flask and Flask-CORS
- Firebase Admin SDK
- Pydantic
- PyJWT and Werkzeug (Flask dependency)
- Groq Python SDK
- Requests
- python-dotenv
- pytest

The backend dependency list is `backend/requirements.txt`.

### External services and configuration

- Firebase Firestore / Firebase Admin SDK (optional local JSON fallback for development)
- Groq API for AI-generated recommendations
- Carbon Interface API v1 for optional external carbon-estimate verification

Never commit real API keys, Firebase service-account JSON, or populated `.env` files.

---

## 5. Setup and execution

Run the backend and frontend in separate terminals from the extracted project directory.

### 5.1 Backend setup (Windows PowerShell)

```powershell
cd backend
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `backend/.env` locally as required:

- Set a strong `SECRET_KEY`.
- For credential-free local development, keep `USE_LOCAL_STORE_FALLBACK=true` and leave Firebase credentials empty.
- Add `FIREBASE_CREDENTIALS_PATH` or `FIREBASE_CREDENTIALS_JSON` only when configuring Firebase.
- Add `GROQ_API_KEY` to enable AI recommendations.
- Add `CARBON_INTERFACE_API_KEY` only if external estimate verification is required.

Start the backend:

```powershell
python app.py
```

The documented local backend address is `http://localhost:5000`. Health endpoint: `http://localhost:5000/api/health`.

### 5.2 Frontend setup (second PowerShell terminal)

```powershell
cd frontend
npm ci
Copy-Item .env.example .env
npm run dev
```

Open `http://localhost:5173`. The Vite development server proxies `/api` calls to `http://127.0.0.1:5000` as configured in `frontend/vite.config.ts`.

If the backend is hosted at a different address, update `VITE_API_BASE_URL` in `frontend/.env` to the backend API base URL, including `/api`.

---

## 6. Testing and quality validation

### Backend automated tests

From the `backend` directory, with the virtual environment activated and dependencies installed:

```powershell
python -m pytest -v
```

The suite includes the four test modules listed in Section 3. The source report records 20 passing tests. Use the fresh test output from your own environment as the current validation result.

### Frontend type-check and production build

From the `frontend` directory:

```powershell
npm run build
```

This runs the configured TypeScript build check (`tsc -b`) followed by the Vite production build.

To serve the generated build locally for a demonstration:

```powershell
npm run preview
```

Review the test report at `docs/testing-report.md`. The report records the original run's outcomes; it should not be interpreted as a newly executed test run for every later environment.

---

## 7. Deployment preparation and final demonstration

The source project documents optional public demonstration using ngrok:

1. Start the backend on port `5000`.
2. Start the frontend on port `5173`.
3. Use ngrok to expose the backend and frontend separately.
4. If the frontend uses the public backend address, set `VITE_API_BASE_URL` to the backend's HTTPS URL plus `/api`, then rebuild/restart the frontend as appropriate.
5. Share the frontend HTTPS URL with the evaluator. Do not share credentials or secret environment files.

For a demonstration, the original `docs/user-guide.md` suggests this workflow:

1. Open the landing page and register a test user.
2. Log sample transportation, food, and household-energy activities.
3. Review dashboard KPIs, trends, and category visualizations.
4. Set daily/monthly carbon budgets.
5. Generate recommendations if `GROQ_API_KEY` is configured.
6. Review achievements.
7. Edit/delete an activity and confirm the updated totals appear in the dashboard.

**Important:** ngrok is a temporary demonstration tunnel, not a production deployment platform. The original archive contains no production hosting configuration or CI/CD workflow. Any actual cloud deployment must be configured and validated separately for the chosen hosting provider, including secure secrets, HTTPS, persistent storage, CORS, and a production application server.

---

## 8. Files intentionally excluded

The following were present in the uploaded archive but are deliberately not included:

- `backend/.env` — real environment configuration may contain secrets.
- `backend/.venv/` and its installed packages — machine-specific virtual environment.
- `.pytest_cache/`, Python bytecode/cache folders, and other generated caches.
- `frontend/node_modules/` and generated frontend build output, if present.
- `frontend/tsconfig.tsbuildinfo` — generated TypeScript build metadata.
- `backend/local_data/ecotrack_store.json` — local runtime data/user records; a clean local store is created by the application when needed.

The `.env.example` templates are included and contain placeholders rather than actual credentials.

---

## 9. Original contributor attribution

The original project documentation (`docs/deliverables-summary.md` and the supplied project README) records the following responsibility mapping:

- Member 1 — Harsha: Tasks 1.1 and 1.2.
- Member 2 — `megacharan88`: Tasks 1.3, 2.1 and 2.2.
- Member 3 — `lakshmikd1986`: Tasks 2.3 and 3.1.
- Member 4 — `hariompup17`: Tasks 3.2 and 3.3.
- Member 5 — `sharaarjumand`: Tasks 4.1, 4.2 and 4.3.
- Member 6 — `syednumannuman2`: Tasks 5.1, 5.2 and 5.3.

The source implementation remains a team project. This extraction groups the files relevant to Member 6's assigned milestone while retaining the original project attribution.
