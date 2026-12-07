# EcoTrack — Assigned Contribution Materials

**Assigned work:** Task 1.1 (Requirements Analysis and Application Scope) and Task 1.2 (System Architecture and Data Flow).

This package was prepared from the completed EcoTrack ZIP supplied by a teammate. It groups the project files relevant to the assigned tasks so they can be reviewed and published separately. It is an extraction of existing project artifacts, not a claim that every included source file was independently authored by the person publishing this package. Keep team authorship and contribution records accurate.

## Task-to-file mapping

| Assigned task | Main deliverable | Supporting implementation
|---|---|---|
| 1.1.1 Identify Functional Requirements | `docs/requirements.md` — Functional Requirements and Application Modules | `backend/app/routes/`, `backend/app/services/`, `frontend/src/services/` |
| 1.1.2 Identify Non-Functional Requirements | `docs/requirements.md` — Non-Functional Requirements and Limitations | `backend/app/utils/`, `backend/app/config/settings.py` |
| 1.1.3 Select Technology Stack | `docs/requirements.md` and original `README.md` | `backend/requirements.txt`, `frontend/package.json` |
| 1.2.1 Design Application Architecture | `docs/architecture.md` — High-Level Architecture and Data Flow | `backend/app.py`, `backend/app/__init__.py`, `backend/app/routes/`, `backend/app/services/` |
| 1.2.2 Define Database Structure and API Requirements | `docs/database-design.md` and `docs/api-documentation.md` | `backend/app/services/firebase_service.py`, `backend/app/models/schemas.py`, `backend/app/routes/` |
| 1.2.3 Define AI Integration Workflow | `docs/architecture.md` — AI Recommendation Workflow | `backend/app/services/groq_service.py`, `backend/app/routes/recommendation_routes.py`, `backend/app/config/settings.py` |

## Folder structure

- `docs/` — requirement analysis, architecture, database design and API documentation.
- `backend/` — Flask API, validation schemas, route modules, service layer, datastore integration, carbon calculation and Groq AI integration.
- `frontend/` — package manifest and API/Firebase client integration files used to describe frontend-to-backend communication.

## Important source-attribution note

The supplied `docs/database-design.md` identifies its original assignment as **Member 4 — hariompup17**. It is included because Task 1.2.2 needs the database structure as a supporting reference; do not represent that document as your independently authored work unless your team confirms the attribution. The API documentation identifies itself as Task 3.1 / Deliverable 3, so it is included as a supporting artifact for the API requirements portion of Task 1.2.2.

## Technology stack reflected in the supplied project

- Frontend: React, TypeScript, Vite, Tailwind CSS, Axios, Firebase client SDK, Recharts.
- Backend: Python, Flask, Flask-CORS, Pydantic request schemas.
- Persistence: Firebase Firestore, with a local JSON fallback in development.
- AI: Groq chat completions API.
- Optional external emissions verification: Carbon Interface API v1.

These are described from the supplied project files. Check the implementation before changing the descriptions.

## Setup overview

1. Install Python dependencies from `backend/requirements.txt` in a virtual environment.
2. Copy `backend/.env.example` to `backend/.env` and provide your own development secret and optional service credentials. Never commit `.env`.
3. Start the backend from the `backend` directory using the project's documented Flask entry point.
4. Install frontend dependencies with `npm install` in the original frontend project; this contribution package contains only the frontend package manifest and API integration files, not the complete UI.

## Security

Real `.env` files, API keys, Firebase service-account credentials, virtual environments, `node_modules`, caches, and local user data are intentionally excluded. Use your own credentials and keep them out of GitHub.
