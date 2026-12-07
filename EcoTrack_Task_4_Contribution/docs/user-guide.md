# EcoTrack — Setup, Deployment & User Demonstration Guide (Task 5.3 / Deliverable 5)

**Original Assignment:** Member 6 — syednumannuman2

---

## 1. Environment Variables Setup

### Backend (`backend/.env`)
Copy `backend/.env.example` to `backend/.env` and configure:
- `SECRET_KEY`: Random string for JWT signing.
- `FIREBASE_CREDENTIALS_PATH` (or `FIREBASE_CREDENTIALS_JSON`): Path to your Firebase Admin SDK service account JSON. Leave blank with `USE_LOCAL_STORE_FALLBACK=true` to use the local JSON store during development.
- `GROQ_API_KEY`: Your Groq API key from console.groq.com.
- `GROQ_MODEL`: Default `llama-3.3-70b-versatile`.
- `CARBON_INTERFACE_API_KEY`: Optional API key from carboninterface.com.

### Frontend (`frontend/.env`)
Copy `frontend/.env.example` to `frontend/.env`:
- `VITE_API_BASE_URL=http://localhost:5000/api`
- Optional `VITE_FIREBASE_*` keys if using Firebase Web SDK client auth.

## 2. Local Startup Commands

### Start Flask Backend
```powershell
cd EcoTrack\backend
.\.venv\Scripts\activate
python app.py
```
Backend runs at `http://localhost:5000` (health check: `http://localhost:5000/api/health`).

### Start React Frontend
```powershell
cd EcoTrack\frontend
npm run dev
```
Frontend runs at `http://localhost:5173`.

## 3. Optional Public Demonstration via ngrok
To expose the frontend and backend for faculty demonstration:
1. Install ngrok and authenticate (`ngrok config add-authtoken <TOKEN>`).
2. Expose backend: `ngrok http 5000` -> copy the HTTPS URL and set `VITE_API_BASE_URL=<ngrok-backend-url>/api` in `frontend/.env`.
3. Expose frontend: `ngrok http 5173` -> share the HTTPS URL with evaluators.

## 4. Demonstration Workflow
1. Open `http://localhost:5173` and review the Landing Page.
2. Click **Get Started** to register a new user account.
3. Navigate to **Track Activities** and log:
   - Transportation: `Personal Car (Petrol)`, `15 km`
   - Food: `Vegetarian Meal`, `2 serving`
   - Energy: `Grid Electricity`, `8 kWh`
4. Open **Dashboard** to inspect live KPI cards, 14-day trend, and category donut/bar charts.
5. Open **Carbon Budget** and set a Daily (`10 kg`) and Monthly (`150 kg`) budget.
6. Open **AI Recommendations** and click **Generate New Recommendations** (requires `GROQ_API_KEY`).
7. Open **Achievements** to verify unlocked badges (`First Step`, etc.).
8. Open **My Activities** to filter, edit, or delete an activity and verify dashboard totals update immediately.
