# EcoTrack – AI-Powered Personal Carbon Footprint Monitoring & Sustainability Recommendation System

EcoTrack is a full-stack web application that helps individuals monitor their carbon footprint across transportation, food consumption, and household energy. It provides carbon emission calculations, personal carbon budgets, achievement badges, historical analytics, and AI-powered sustainability recommendations.

Project URL: https://ecotrack-6312.ai.studio/
## Key Features

- Daily activity logging for transportation, food, and household energy.
- Carbon emission calculation using documented emission factors.
- Personal daily, weekly, and monthly carbon budgets.
- Streak tracking and eight achievement badges.
- Interactive dashboard and historical carbon analytics.
- AI-powered sustainability recommendations using Groq.
- Optional Carbon Interface API integration.
- Firebase Firestore storage with a local JSON fallback.
- Authentication, protected routes, and user data isolation.

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React 18, TypeScript, Tailwind CSS v4, Vite |
| Routing and UI | React Router, Recharts, Lucide React |
| API communication | Axios |
| Backend | Python, Flask, Flask-CORS |
| Validation and security | Pydantic, PyJWT |
| Database | Firebase Firestore |
| AI integration | Groq API |
| External emissions | Carbon Interface API |
| Testing | Pytest, TypeScript, Vite production build |

## Project Structure

```text
EcoTrack/
├── backend/
│   ├── app/
│   ├── tests/
│   ├── app.py
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   ├── package.json
│   └── package-lock.json
├── docs/
│   ├── requirements.md
│   ├── architecture.md
│   ├── database-design.md
│   ├── api-documentation.md
│   ├── testing-report.md
│   ├── user-guide.md
│   └── deliverables-summary.md
├── contributions/
│   ├── Harsha/
│   ├── Megha/
│   ├── Lakshmi/
│   ├── Hariom/
│   ├── Shara/
│   └── Syed/
├── .gitignore
├── LICENSE
└── README.md
```

## Getting Started – Windows

### Prerequisites

- Python 3.10 or later
- Node.js and npm
- Firebase credentials for cloud database functionality
- Groq API key for AI recommendations (optional)
- Carbon Interface API key for supported external calculations (optional)

### 1. Backend Setup

From the repository root:

```cmd
cd backend
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
copy .env.example .env
```

Edit `backend\.env` and configure the required settings and optional service credentials. Never commit real credentials.

Start the backend:

```cmd
python app.py
```

### 2. Frontend Setup

Open a second Command Prompt at the repository root:

```cmd
cd frontend
npm ci
npm run dev
```

Open the local development URL displayed by Vite, normally:

```text
http://localhost:5173
```

### 3. Run Backend Tests

From the repository root:

```cmd
backend\.venv\Scripts\python -m pytest backend\tests -v
```

### 4. Build Frontend for Production

From the repository root:

```cmd
cd frontend
npm ci
npm run build
```

## Verification Results

The integrated application was independently tested during repository integration.

| Verification | Result |
|---|---|
| Backend test suite | 20 passed |
| Frontend TypeScript check | Passed |
| Frontend Vite production build | Passed |
| npm security audit | 0 vulnerabilities |
| Firebase SDK | 11.10.0 |
| Patched gRPC dependency | 1.14.7 |

The frontend build reports a large JavaScript bundle warning. This is a performance optimization opportunity and does not prevent the production build.

External services requiring credentials must be configured and tested separately. A successful local test suite does not establish that live third-party integrations or deployment are operational.

## Team Contributions – Work Breakdown Structure

The following assignments reflect the team's agreed Work Breakdown Structure. The application is a shared team integration; contribution folders preserve supporting documentation and original member evidence.

### Milestone 1 – Requirement Analysis, System Architecture and Environment Setup

**Harsha**
- 1.1 Analyse Project Requirements and Define Application Scope.
  - Functional requirements.
  - Non-functional requirements.
  - Technology stack selection.
- 1.2 Design System Architecture and Data Flow.
  - Application architecture.
  - Database structure and API requirements.
  - AI integration workflow.

**Megha (megacharan88)**
- 1.3 Configure Development Environment and External Services.
  - Development tools.
  - Firebase services.
  - External API credentials.

### Milestone 2 – Core Carbon Tracking and Application Functionality

**Megha (megacharan88)**
- 2.1 Develop Daily Habit Logging Module.
  - Transportation activity logging.
  - Food consumption logging.
  - Household energy logging.
- 2.2 Develop Carbon Footprint Calculation Engine.
  - Transportation emission calculation.
  - Food emission calculation.
  - Household energy emission calculation.

**Lakshmi (lakshmikd1986)**
- 2.3 Implement Carbon Budget and Achievement Features.
  - Personal carbon budget.
  - Streak tracking logic.
  - Achievement badge evaluation.

### Milestone 3 – Backend Development, Database Management and AI Integration

**Lakshmi (lakshmikd1986)**
- 3.1 Develop Flask Backend and REST API Services.
  - Flask application structure.
  - Carbon calculation and habit management APIs.
  - User settings and achievement APIs.

**Hariom (hariompup17)**
- 3.2 Integrate Firebase and External Data Services.
  - Firebase Firestore.
  - Carbon Interface API.
  - Backend validation and error handling.
- 3.3 Implement Groq AI-Powered Eco Recommendations.
  - Prepare user emission data for AI processing.
  - Integrate Groq LLM API.
  - Parse and validate AI responses.

### Milestone 4 – Frontend Development and Interactive Dashboard

**Shara (sharaarjumand)**
- 4.1 Develop Application Layout and Navigation.
  - React application and routing.
  - Responsive layout.
  - Navigation and authentication interface.
- 4.2 Develop Dashboard and Data Visualisation Components.
  - Carbon footprint dashboard.
  - Historical charts and heatmap.
  - AI suggestions and achievement components.
- 4.3 Integrate Frontend Components with Backend APIs.
  - Axios API communication.
  - Dynamic dashboard updates.
  - Loading, error, and empty states.

### Milestone 5 – Application Integration, Testing, Validation and Deployment

**Syed (syednumannuman2)**
- 5.1 Complete Full-Stack Application Integration.
  - Frontend and backend integration.
  - Cloud and AI service integration verification.
  - Complete application workflow validation.
- 5.2 Perform Application Testing and Quality Validation.
  - Functional testing.
  - Integration and error handling testing.
  - Responsive and performance testing.
- 5.3 Configure Deployment and Prepare Final Demonstration.
  - Deployment configuration.
  - Public access using ngrok.
  - Final project demonstration and documentation.

## Documentation

Additional project documentation is available in `docs/`:

- `requirements.md` – Functional and non-functional requirements.
- `architecture.md` – Application architecture and data flow.
- `database-design.md` – Database structure and security design.
- `api-documentation.md` – Backend API reference.
- `testing-report.md` – Testing documentation.
- `user-guide.md` – User and setup guidance.
- `deliverables-summary.md` – Milestone and deliverable summary.

Original member contribution records and supporting files are retained under `contributions/`.

## Configuration and Security

- Keep real API keys, Firebase credentials, and secrets in local environment files.
- Do not commit `.env` files, private keys, or service-account JSON files.
- Use `.env.example` as the configuration template.
- Never expose backend service credentials in frontend code.
- The repository `.gitignore` excludes local environments, dependencies, build output, and sensitive files.

## License

See the repository's `LICENSE` file for licensing information.

---

**EcoTrack – Academic Team Project**
AI-Powered Personal Carbon Footprint Monitoring and Sustainability Recommendation System.
