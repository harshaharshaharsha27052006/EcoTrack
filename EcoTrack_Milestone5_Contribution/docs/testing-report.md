# EcoTrack — Testing & Quality Validation Report (Task 5.2 / Deliverable 5)

**Original Assignment:** Member 6 — syednumannuman2

---

## 1. Automated Backend Test Suite (`pytest -v`)
Executed on `EcoTrack/backend` using `.venv\Scripts\pytest.exe -v`: **20 passed in 1.34s**.

| Test Case ID | Module | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-CALC-01 | `test_carbon_calculator.py` | Petrol car 10 km (`0.171 kg/km`) | `1.71 kg CO₂e` | `1.71 kg CO₂e` | PASS |
| TC-CALC-02 | `test_carbon_calculator.py` | Unit conversion 10 miles to km (`16.0934 km`) | `2.752 kg CO₂e` | `2.752 kg CO₂e` | PASS |
| TC-CALC-03 | `test_carbon_calculator.py` | Zero-emission walking (5 km) & bicycle (12 km) | `0.0 kg CO₂e` | `0.0 kg CO₂e` | PASS |
| TC-CALC-04 | `test_carbon_calculator.py` | Vegetarian meal (2 servings) & kg conversion (`1 kg = 2.5 servings`) | `1.7 kg` and `2.125 kg` | `1.7 kg` and `2.125 kg` | PASS |
| TC-CALC-05 | `test_carbon_calculator.py` | India CEA electricity (100 kWh) & LPG (1 cylinder = 14.2 kg) | `71.6 kg` and `42.3586 kg` | `71.6 kg` and `42.3586 kg` | PASS |
| TC-CALC-06 | `test_carbon_calculator.py` | Zero quantity input (`0 kWh`) | `0.0 kg CO₂e` | `0.0 kg CO₂e` | PASS |
| TC-CALC-07 | `test_carbon_calculator.py` | Negative quantity (`-5 kWh`) | Raises `CalculationError` | Raised `CalculationError` | PASS |
| TC-CALC-08 | `test_carbon_calculator.py` | Unsupported unit (`liters` for electricity) | Raises `CalculationError` | Raised `CalculationError` | PASS |
| TC-CALC-09 | `test_carbon_calculator.py` | Unknown activity type fallback | Uses documented approximate default (`is_approximate=True`) | `1.2 kg CO₂e`, `is_approximate=True` | PASS |
| TC-API-01 | `test_api_activities.py` | `GET /api/health` | HTTP 200, healthy status | HTTP 200 | PASS |
| TC-API-02 | `test_api_activities.py` | Unauthenticated `GET /api/activities` | HTTP 401 Unauthorized | HTTP 401 | PASS |
| TC-API-03 | `test_api_activities.py` | Full CRUD + analytics consistency (create 3, update, filter, delete) | Totals match exact sum (`6.99 -> 5.28 kg`) | `6.99 -> 5.28 kg` | PASS |
| TC-API-04 | `test_api_activities.py` | Negative quantity via `POST /api/activities` | HTTP 400 Validation Error | HTTP 400 | PASS |
| TC-API-05 | `test_api_activities.py` | Cross-user data isolation (User 2 reading User 1 activity) | `count=0` and HTTP 404 | `count=0`, HTTP 404 | PASS |
| TC-BUD-01 | `test_budgets_achievements.py` | Budget state transitions (`Within Budget` -> `Approaching Budget Limit` -> `Budget Exceeded`) | Accurate percentage & remaining allowance | `85.5%` (Approaching), `-1.97 kg` (Exceeded) | PASS |
| TC-ACH-01 | `test_budgets_achievements.py` | Achievement evaluation on 3 consecutive days of metro commute | Unlocks `first_step`, `consistent_tracker`, `green_commuter`; keeps `eco_foodie` locked | Exact match | PASS |
| TC-EXT-01 | `test_external_services.py` | Groq unconfigured (`GROQ_API_KEY=""`) | HTTP 200 with `status="not_configured"` | `ai_connected=False`, `not_configured` | PASS |
| TC-EXT-02 | `test_external_services.py` | Carbon Interface unconfigured | `configured=False`, `not_configured` | Exact match | PASS |
| TC-EXT-03 | `test_external_services.py` | Carbon Interface electricity for India (`country="in"`) | `supported=False`, `unsupported_region` | Exact match | PASS |
| TC-EXT-04 | `test_external_services.py` | Carbon Interface mocked US electricity `POST /estimates` | `status="verified"`, `carbon_kg=42.5` | Exact match | PASS |

## 2. Frontend Build & TypeScript Verification
Executed `npm run build` (`tsc -b && vite build`) in `EcoTrack/frontend`:
- **TypeScript (`tsc -b`):** 0 errors.
- **Vite Production Bundle:** Built 2092 modules into `dist/index.html`, `dist/assets/index-DqUjY-HS.css` (28.72 kB), and `dist/assets/index-DBSFlGe4.js` (779.87 kB) in 9.53s.
