# Implementation Traceability — Tasks 1.1 and 1.2

This note maps statements in the requirements and architecture documents to source files found in the supplied frontend and backend ZIP archives. The source files are evidence of the project structure and implemented capabilities; they are not copied into this documentation-only contribution bundle.

## Architecture components checked

| Architecture element | Source files inspected | What the files support |
|---|---|---|
| React application and page navigation | `frontend/src/App.tsx` | React Router routes for landing, login, registration, dashboard, activity tracking/history, budgets, recommendations, analytics, achievements, and profile. |
| Frontend technology and dependencies | `frontend/package.json` | React, TypeScript-related tooling, Vite, Axios, Firebase client SDK, and Recharts dependencies. |
| Frontend-to-API communication | `frontend/src/services/api.ts` | Central Axios client, configured API base URL, and request interceptor that attaches a bearer token from local storage. |
| Flask REST API composition | `backend/app/__init__.py` | Flask application factory, CORS setup, datastore initialization, and registration of system, auth, activity, calculation, budget, achievement, recommendation, and analytics blueprints. |
| Request validation and domain schemas | `backend/app/models/schemas.py` | Pydantic request models used to validate API input. |
| Authentication boundary | `backend/app/utils/auth_middleware.py`, `backend/app/routes/auth_routes.py` | Bearer-token authentication middleware and authentication endpoints. |
| Activity logging and carbon calculations | `backend/app/routes/activity_routes.py`, `backend/app/routes/calculation_routes.py`, `backend/app/services/carbon_calculator.py`, `backend/app/config/emission_factors.py` | Activity endpoints, calculation endpoints, deterministic calculation logic, and documented emission-factor configuration. |
| Budgets and achievements | `backend/app/routes/budget_routes.py`, `backend/app/services/budget_service.py`, `backend/app/routes/achievement_routes.py`, `backend/app/services/achievement_service.py` | Budget APIs and progress evaluation, plus achievement retrieval/evaluation. |
| Analytics | `backend/app/routes/analytics_routes.py`, `backend/app/services/analytics_service.py` | Summary, category, and trend endpoints backed by analytics calculations. |
| Persistence and local fallback | `backend/app/services/firebase_service.py`, `backend/firestore.rules` | Firestore-backed data access, a local JSON fallback implementation, and user-scoped Firestore security rules. |
| Optional external integrations | `backend/app/services/groq_service.py`, `backend/app/services/carbon_interface_service.py`, `backend/app/config/settings.py` | Groq and Carbon Interface service integrations and environment-based configuration. |

## Requirements-to-module cross-check

| Requirement area in Task 1.1 | Project evidence |
|---|---|
| Authentication and profile management | `frontend/src/pages/LoginPage.tsx`, `frontend/src/pages/RegisterPage.tsx`, `frontend/src/pages/ProfilePage.tsx`, `backend/app/routes/auth_routes.py` |
| Daily habit logging | `frontend/src/pages/TrackActivityPage.tsx`, `frontend/src/pages/ActivitiesPage.tsx`, `backend/app/routes/activity_routes.py` |
| Carbon calculation engine | `backend/app/config/emission_factors.py`, `backend/app/services/carbon_calculator.py`, `backend/app/routes/calculation_routes.py` |
| External estimation | `backend/app/services/carbon_interface_service.py` |
| Carbon budgets | `frontend/src/pages/BudgetPage.tsx`, `backend/app/services/budget_service.py`, `backend/app/routes/budget_routes.py` |
| Achievement badges | `frontend/src/pages/AchievementsPage.tsx`, `backend/app/services/achievement_service.py`, `backend/app/routes/achievement_routes.py` |
| AI sustainability recommendations | `frontend/src/pages/RecommendationsPage.tsx`, `backend/app/services/groq_service.py`, `backend/app/routes/recommendation_routes.py` |
| Historical analytics and dashboard | `frontend/src/pages/DashboardPage.tsx`, `frontend/src/pages/AnalyticsPage.tsx`, `backend/app/services/analytics_service.py`, `backend/app/routes/analytics_routes.py` |

## Scope and publication notes

- The traceability paths refer to files in the original full project archives. This bundle intentionally does not include the complete frontend or backend source code.
- The supplied archives also contained `.env` files and a populated local datastore. Those files are excluded because environment files can contain secrets and local datastore records can contain personal information.
- Do not publish real API keys, Firebase service-account credentials, JWT secrets, user records, password hashes, virtual environments, or `node_modules` directories.
- The external service availability and emission-factor statements in the original requirements document reflect the project documentation supplied for this review. Re-verify those external facts before treating them as current research claims.
