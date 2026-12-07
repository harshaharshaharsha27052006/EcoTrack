# EcoTrack — REST API Documentation (Task 3.1 / Deliverable 3)

**Base URL:** `http://localhost:5000/api`  
**Authentication:** `Authorization: Bearer <JWT_OR_FIREBASE_ID_TOKEN>`

---

## System
| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `GET` | `/api/health` | No | Health check, datastore mode, and integration status |
| `GET` | `/api/status` | No | Alias for `/api/health` |

## Authentication & Profile
| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `POST` | `/api/auth/register` | No | Register new user (`name`, `email`, `password`, `location`) |
| `POST` | `/api/auth/login` | No | Login with email/password or `firebase_id_token` |
| `GET` | `/api/auth/profile` | Yes | Retrieve authenticated user profile |
| `PUT` | `/api/auth/profile` | Yes | Update profile fields |

## Activities
| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `POST` | `/api/activities` | Yes | Log activity, compute CO₂e, optionally verify externally, evaluate badges |
| `GET` | `/api/activities` | Yes | List activities with optional `?category=`, `?start_date=`, `?end_date=` |
| `GET` | `/api/activities/<id>` | Yes | Get single activity owned by user |
| `PUT` | `/api/activities/<id>` | Yes | Update activity & recalculate CO₂e |
| `DELETE` | `/api/activities/<id>` | Yes | Delete activity & re-evaluate badges |

## Carbon Calculations
| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `GET` | `/api/calculations/factors` | No | List documented emission factors (`?category=` optional) |
| `POST` | `/api/calculations/preview` | Yes | Preview CO₂e calculation without saving |
| `POST` | `/api/calculations/transportation` | Yes | Calculate transportation CO₂e |
| `POST` | `/api/calculations/food` | Yes | Calculate food CO₂e |
| `POST` | `/api/calculations/energy` | Yes | Calculate household energy CO₂e |
| `GET` | `/api/calculations/summary` | Yes | Emission summary |

## Carbon Budgets
| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `GET` | `/api/budgets` | Yes | Retrieve daily, weekly, monthly budget progress |
| `GET` | `/api/budgets/<period>` | Yes | Retrieve single period progress |
| `POST` | `/api/budgets` | Yes | Create or update budget (`period`, `amount_kg`) |
| `PUT` | `/api/budgets/<period>` | Yes | Update specific period budget |

## Achievements
| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `GET` | `/api/achievements/available` | No | List all 8 badge definitions |
| `GET` | `/api/achievements` | Yes | Evaluate and return user badge progress |
| `POST` | `/api/achievements/evaluate` | Yes | Force re-evaluation of user badges |

## AI Recommendations (Groq)
| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `POST` | `/api/recommendations/generate` | Yes | Generate personalized recommendations via Groq LLM (rate-limited: 10/min) |
| `GET` | `/api/recommendations` | Yes | Retrieve saved recommendation history |

## Analytics
| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `GET` | `/api/analytics/summary` | Yes | Full summary + daily trends (`?days=30`) + 8-week trends |
| `GET` | `/api/analytics/categories` | Yes | Category totals and percentage breakdown |
| `GET` | `/api/analytics/trends` | Yes | Daily and weekly time-series data |
