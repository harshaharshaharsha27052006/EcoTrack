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
