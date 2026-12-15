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
- **hariompup17:** Firebase & External Data Services (Task 3.2), Groq AI Eco Recommendations (Task 3.3)
# EcoTrack - Hariom's Contribution

## Overview

This folder contains my assigned contribution to the **EcoTrack** project, focused on integrating external services, Firebase, backend validation, and AI-powered eco recommendations.

The implementation is extracted and organized separately so that the team lead can review and integrate it into the complete project.

## Assigned Tasks

### 1. Task 3.2: Firebase and External Data Services Integration

- **3.2.1 Firebase Firestore:** Integration of Firebase services for application data storage and management.
- **3.2.2 Carbon Interface API:** Integration with the Carbon Interface API for carbon emission-related data.
- **3.2.3 Backend Validation and Error Handling:** Validation of backend requests and handling of service errors and exceptions.

### 2. Task 3.3: Groq AI-Powered Eco Recommendations

- **3.3.1 Prepare User Emission Data:** Prepare user emission information for AI processing.
- **3.3.2 Groq LLM API Integration:** Connect the Groq language model API to generate eco-friendly recommendations.
- **3.3.3 Parse and Validate AI Responses:** Process and validate AI-generated responses before returning them to the application.

## Project Structure

```text
EcoTrack_Hariom_Contribution/
│
├── backend/
│   ├── app.py
│   ├── firestore.indexes.json
│   ├── firestore.rules
│   ├── pytest.ini
│   │
│   ├── app/
│   │   ├── config/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── services/
│   │   └── utils/
│   │
│   └── tests/
│
├── .env.example
├── .gitignore
└── requirements.txt
```

## Technologies Used

- Python
- Firebase / Cloud Firestore
- Carbon Interface API
- Groq LLM API
- Backend REST API
- Pytest

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/harshaharshaharsha27052006/EcoTrack.git
```

### 2. Switch to the Contribution Branch

```bash
cd EcoTrack
git checkout Hariom
```

### 3. Navigate to the Contribution Folder

```bash
cd EcoTrack_Hariom_Contribution
```

### 4. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Use `.env.example` as the reference for the required environment variables.

Create a local `.env` file and provide the required credentials for:

- Firebase
- Carbon Interface API
- Groq API

**Important:** Never commit real API keys, passwords, Firebase credentials, or other secrets to GitHub.

## Testing

The contribution includes backend test files under:

```text
backend/tests/
```

The test configuration is available in:

```text
backend/pytest.ini
```

Tests can be executed using:

```bash
pytest
```

Configure the required environment variables and dependencies before running tests.

## Contribution Scope

This contribution focuses specifically on:

1. Firebase and Firestore integration.
2. Carbon Interface API integration.
3. Backend validation and error handling.
4. Preparing user emission data for AI processing.
5. Groq LLM API integration.
6. Parsing and validating AI-generated recommendations.

The folder also includes supporting backend files required by these implementations.

## GitHub Information

- **Repository:** https://github.com/harshaharshaharsha27052006/EcoTrack
- **Contributor:** Hariom
- **Branch:** `Hariom`
- **Contribution Folder:** `EcoTrack_Hariom_Contribution`

## Note for Team Integration

This folder is provided as a separate contribution package for review and integration into the main EcoTrack application.

The team lead is responsible for integrating this contribution with the complete project and resolving any integration requirements.

---

**Contributor: Hariom**  
**Project: EcoTrack**
