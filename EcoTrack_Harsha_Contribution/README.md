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

**My Contributions**
# EcoTrack – Harsha's Contribution

**Project:** EcoTrack: AI-Powered Personal Carbon Footprint Monitoring and Sustainability Recommendation System

**Assigned Tasks:**
- Task 1.1 – Analyse Project Requirements and Define Application Scope
- Task 1.2 – Design System Architecture and Data Flow

## 1. Project Overview

EcoTrack is an AI-powered web application designed to help individuals monitor and reduce their personal carbon footprint.

The application tracks carbon emissions generated through:
- Transportation
- Food Consumption
- Household Energy

It also provides carbon budget management, sustainability recommendations, historical analytics, and achievement badges.

## 2. My Assigned Responsibilities

### Task 1.1: Analyse Project Requirements and Define Application Scope

**1.1.1 Identify Functional Requirements**

Identified the core functional requirements of EcoTrack, including:
- User registration and authentication.
- User profile management.
- Daily carbon activity tracking.
- Carbon footprint calculation.
- Carbon budget management.
- Sustainability achievement badges.
- AI-powered sustainability recommendations.
- Historical carbon analytics and dashboard.

**1.1.2 Identify Non-Functional Requirements**

Identified the quality requirements of the application:
- Security and user data protection.
- Reliability and error handling.
- Responsive user interface.
- Maintainability and modular architecture.
- Performance and usability.
- Graceful handling of external API failures.

**1.1.3 Select Technology Stack**

The technology stack reflected in the completed project:

| Component | Technology |
|---|---|
| Frontend | React, TypeScript |
| Build Tool | Vite |
| Styling | Tailwind CSS |
| Backend | Python, Flask |
| API | REST API |
| Database | Firebase Firestore |
| AI Integration | Groq LLM |
| Charts | Recharts |
| External API | Carbon Interface API |

### Task 1.2: Design System Architecture and Data Flow

**1.2.1 Design Application Architecture**

Defined the high-level architecture connecting the frontend, Flask backend, database services, carbon calculation engine, and AI recommendation service.

The application follows a modular architecture that separates:
- Frontend presentation.
- Backend API routes.
- Business logic and services.
- Database operations.
- AI integration.

**1.2.2 Define Database Structure and API Requirements**

Reviewed the database structure and API requirements needed for communication between application components.

The database design uses Firebase Firestore collections for:
- Users
- Activities
- Budgets
- Achievements
- Recommendations

The API documentation covers authentication, activity tracking, carbon calculations, budgets, achievements, recommendations, and analytics.

**1.2.3 Define AI Integration Workflow**

Defined the AI recommendation workflow using Groq LLM.

The workflow uses relevant user activity information, carbon emission summaries, and budget information to generate personalized sustainability recommendations.

## 3. Project Architecture

The major application components are:

1. React frontend – User interaction and visualization.
2. Flask backend – Application logic and REST API handling.
3. Firebase Firestore – Data persistence.
4. Carbon calculation service – Carbon emission calculations.
5. Groq AI service – Personalized sustainability recommendations.
6. Carbon Interface API – Optional external emission verification.

## 4. Repository Structure

```text
EcoTrack_Harsha_Contribution/
│
├── README.md
│
├── docs/
│   ├── requirements.md
│   ├── architecture.md
│   ├── database-design.md
│   └── api-documentation.md
│
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   ├── .env.example
│   └── app/
│       ├── config/
│       ├── models/
│       ├── routes/
│       ├── services/
│       └── utils/
│
└── frontend/
    ├── package.json
    └── src/
        └── services/
```

## 5. Dependencies

Backend dependencies are listed in:

`backend/requirements.txt`

Frontend dependencies are listed in:

`frontend/package.json`

Refer to these files for the exact dependency versions.

## 6. Contribution Mapping

| Task | Main Documentation |
|---|---|
| 1.1.1 Functional Requirements | docs/requirements.md |
| 1.1.2 Non-Functional Requirements | docs/requirements.md |
| 1.1.3 Technology Stack | docs/requirements.md |
| 1.2.1 Application Architecture | docs/architecture.md |
| 1.2.2 Database and API Requirements | docs/database-design.md and docs/api-documentation.md |
| 1.2.3 AI Integration Workflow | docs/architecture.md |

## 7. Security Considerations

- API keys and credentials must be stored in environment variables.
- Never upload `.env` files or Firebase service-account credentials to GitHub.
- User information must be protected through authentication and database security rules.

## 8. Note on Team Attribution

This contribution package organizes relevant project documentation and implementation files from the completed team project.

Some supporting implementation files and documents were created or assigned to other team members. Their original authorship should be preserved when publishing this repository.

## 9. Conclusion

Through Tasks 1.1 and 1.2, the requirements, application scope, technology stack, system architecture, database/API needs, and AI integration workflow of EcoTrack are documented and organized.

These deliverables establish the technical foundation for the development and integration of the EcoTrack application.

