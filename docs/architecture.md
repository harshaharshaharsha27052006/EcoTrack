# EcoTrack — System Architecture & Data Flow (Task 1.2 / Deliverable 1)

**Original Assignment:** Member 1 — Harsha

---

## 1. High-Level System Architecture

```mermaid
flowchart LR
    User["User Browser (Desktop / Mobile)"] --> React["React + TypeScript + Tailwind Frontend (Vite)"]
    React -->|"REST JSON + Bearer JWT/Firebase Token"| Flask["Python Flask REST API"]
    Flask -->|"Pydantic Validation & Auth Middleware"| Services["Business Logic Services"]
    Services --> Calc["Deterministic Carbon Calculator"]
    Services --> Budget["Budget & Achievement Engines"]
    Services --> Store["Firebase Firestore / Local JSON Fallback"]
    Services -->|"HTTPS Bearer Auth"| Groq["Groq LLM API"]
    Services -->|"HTTPS Bearer Auth"| CI["Carbon Interface API v1"]
```

## 2. Carbon Calculation & Activity Logging Flow

```mermaid
sequenceDiagram
    participant U as User
    participant FE as React Frontend
    participant API as Flask /api/activities
    participant Calc as CarbonCalculator
    participant CI as Carbon Interface API
    participant DB as Firestore / Local Store
    participant Ach as AchievementService

    U->>FE: Submit activity (category, type, qty, unit, date)
    FE->>API: POST /api/activities (Bearer Token)
    API->>API: Validate JWT & Pydantic Schema
    API->>Calc: calculate_emissions()
    Calc-->>API: co2e_kg, factor, source, is_approximate
    opt verify_external = true
        API->>CI: POST /api/v1/estimates
        CI-->>API: external carbon_kg or unsupported/fallback notice
    end
    API->>DB: Persist activity under users/{uid}/activities/{id}
    API->>Ach: Re-evaluate 8 badges from stored activities & budgets
    API-->>FE: 201 Created + activity + unlocked_badges_count
```

## 3. AI Recommendation Workflow

```mermaid
flowchart TD
    Req["POST /api/recommendations/generate"] --> Rate["Rate Limiter (10 req / 60s)"]
    Rate --> Ctx["Aggregate User Context (Activities, Totals, Budgets)"]
    Ctx --> Bench["Compute Deterministic Savings via CarbonCalculator"]
    Bench --> Check{"GROQ_API_KEY configured?"}
    Check -->|No| Fallback["Return status: not_configured"]
    Check -->|Yes| GroqCall["Call Groq Chat Completions (JSON mode)"]
    GroqCall --> Save["Persist batch in users/{uid}/recommendations/{id}"]
    Save --> Resp["Return structured recommendations to Frontend"]
```

## 4. Component & API Communication
- **Frontend (`src/services/api.ts`):** Uses a centralized Axios instance configured with `VITE_API_BASE_URL` and an automatic `Authorization: Bearer <token>` interceptor.
- **Backend (`app/__init__.py`):** Registers 8 modular Flask blueprints (`system`, `auth`, `activities`, `calculations`, `budgets`, `achievements`, `recommendations`, `analytics`) with CORS and standardized JSON error handlers.
- **External Secrets Isolation:** Firebase service account credentials, `GROQ_API_KEY`, and `CARBON_INTERFACE_API_KEY` are read exclusively by the Flask backend via environment variables and are never exposed to the React bundle.
