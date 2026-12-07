# EcoTrack — Requirement Analysis & Application Scope (Task 1.1 / Deliverable 1)

**Original Assignment:** Member 1 — Harsha  
**Project:** EcoTrack: AI-Powered Personal Carbon Footprint Monitoring and Sustainability Recommendation System

---

## 1. Problem Statement & Objectives
Individuals generate daily carbon emissions through transportation, food consumption, and household energy usage, yet lack an accessible platform that combines deterministic scientific emission calculations, budget management, historical analytics, and personalized AI sustainability coaching. EcoTrack addresses this by providing a unified full-stack web application.

## 2. Functional Requirements
1. **User Authentication & Profile Management:** Secure registration, login (Email/Password with Werkzeug password hashing + HS256 JWT, and Firebase ID token verification when configured), and editable sustainability profile (location, household size, primary commute, diet preference).
2. **Daily Habit Logging:** Create, view, filter (by category and date range), edit, and delete activities across Transportation, Food Consumption, and Household Energy. Reject negative or invalid quantities.
3. **Carbon Footprint Calculation Engine:** Deterministic `CO2e = Converted Quantity × Emission Factor` calculations in kg CO₂e using documented Indian (CEA, India GHG Program, ARAI, MoEFCC) and international (IPCC 2006, DEFRA 2024, Poore & Nemecek 2018) factors with unit conversions.
4. **External Verification (Carbon Interface API v1):** Optional comparison against Carbon Interface API for supported categories (electricity in North America/Europe, flights with IATA codes, vehicles with model IDs), with graceful fallback.
5. **Carbon Budget Management:** Configure daily, weekly, and monthly CO₂e budgets; compute remaining allowance, usage percentage, previous-period comparison, and states (`Within Budget`, `Approaching Budget Limit`, `Budget Exceeded`).
6. **Achievement & Badge System:** Evaluate 8 badges dynamically from actual stored activities and budgets (`First Step`, `Consistent Tracker`, `Budget Champion`, `Green Commuter`, `Eco Foodie`, `Energy Saver`, `Carbon Reducer`, `Sustainability Star`).
7. **AI Sustainability Recommendations (Groq LLM):** Generate context-aware recommendations grounded in the user's actual activities, category totals, budgets, and deterministic savings benchmarks.
8. **Historical Analytics & Dashboard:** Interactive Recharts visualizations for daily trends (7/14/30/90 days), 8-week stacked trends, and category breakdowns.

## 3. Non-Functional Requirements
- **Reliability & Error Recovery:** Graceful degradation when external APIs or Firebase credentials are absent; deterministic local calculation engine always available.
- **Security & Data Isolation:** Server-side `g.user_id` derived strictly from verified Bearer tokens; Firestore security rules enforce `request.auth.uid == userId`; secrets excluded from frontend and Git.
- **Responsiveness & Usability:** Mobile-first Tailwind CSS layout with collapsible drawer navigation, loading/empty/error states, and toast notifications.
- **Maintainability:** Modular separation across routes, services, schemas, config, and React components/pages.

## 4. Application Modules (14 Modules)
1. User Authentication (`auth_routes.py`, `auth_middleware.py`, `LoginPage.tsx`, `RegisterPage.tsx`)
2. User Profile Management (`/api/auth/profile`, `ProfilePage.tsx`)
3. Daily Habit Logging (`activity_routes.py`, `TrackActivityPage.tsx`, `ActivitiesPage.tsx`)
4. Transportation Tracking (13 documented transport modes with distance unit conversions)
5. Food Consumption Tracking (7 documented food categories with serving/kg/g conversions)
6. Household Energy Tracking (Electricity, LPG, PNG, and default fallback with kWh/MWh/kg/cylinder conversions)
7. Carbon Emission Calculation (`carbon_calculator.py`, `emission_factors.py`, `calculation_routes.py`)
8. Carbon Budget Management (`budget_service.py`, `budget_routes.py`, `BudgetPage.tsx`)
9. Sustainability Recommendations (`groq_service.py`, `recommendation_routes.py`, `RecommendationsPage.tsx`)
10. Historical Analytics (`analytics_service.py`, `analytics_routes.py`, `AnalyticsPage.tsx`)
11. Achievement Badges (`achievement_service.py`, `achievement_routes.py`, `AchievementsPage.tsx`)
12. Notifications / Progress Alerts (`ToastContext.tsx`, budget threshold badges)
13. Dashboard (`DashboardPage.tsx`)
14. Reports & Summaries (`/api/analytics/summary`, `/api/calculations/summary`)

## 5. Limitations
- Carbon Interface API v1's electricity endpoint supports North America and Europe (`us`, `gb`, `ca`, etc.) and does not cover India (`in`); EcoTrack transparently uses the CEA India grid factor (0.716 kg CO₂e/kWh) for Indian electricity.
- Live Groq AI recommendations and Firestore persistence require valid API keys / service account credentials in `backend/.env`.
