# MindBalance Tracker

A Full Stack Django + PostgreSQL (Supabase) web application that helps university students track daily wellness metrics and visualize weekly stress and sleep trends with role-based access control.

## Live Deployment

- **Deployment Link:** `https://[your-app-name].onrender.com`
- **GitHub Repository:** `https://github.com/CatOfMoonVeil/MindBalance-Radaza-Gyro-G6`

> **Note:** Hosted on Render's free tier. If the app has been idle, the first page load may take 30–60 seconds to wake up.

## Test Accounts

| Role | Username / Email | Password |
| :--- | :--- | :--- |
| **Student** | `[student-test-username]` | `[student-test-password]` |
| **Administrator** | `[admin-test-username]` | `[admin-test-password]` |

*(Test credentials only — created specifically for evaluation and demo purposes.)*

## Features Implemented

### Standard Features (Project Development 1)
- Account Registration, Login, and Logout (Django Auth with password hashing)
- Role-Based User Dashboards (University Student vs. System Administrator)
- User Profile Management

### Core Feature (Project Development 2 – Vertical Slice)
- **Daily Wellness Logging (Full CRUD):** Authenticated students can create, view, edit, and delete daily wellness logs (sleep hours, mood, stress level 1–10, academic workload 1–10, stress triggers, and reflection notes) persisted in Supabase PostgreSQL.
- **Relational Data & Validation:** Uses `ForeignKey` to User and `ManyToManyField` to `StressTrigger`. Enforces one log per student per day, blocks future dates, validates numeric ranges, and restricts viewing/editing/deleting strictly to the record owner.
- **Weekly Trends & Role-Based Analytics:** Students view summary metrics and a 7-day interactive Chart.js trend graph; Administrators access anonymized, system-wide wellness statistics.

### Hardening & Reliability (Project Development 3)
- Server-side form validation, `transaction.atomic()` multi-step saves, and `IntegrityError` handling.
- Environment-controlled `SECRET_KEY`, `DEBUG`, and `ALLOWED_HOSTS` via `.env`.
- Custom `404.html` and `500.html` error pages and `get_object_or_404` owner-scoped lookups.
- Automated Django test suite covering validation, authentication, role-based access, and IDOR protection.

### Production Deployment (Project Development 4)
- Deployed publicly over HTTPS on **Render** from the `main` branch using **Gunicorn** and **WhiteNoise**.
- Connected to a hosted **Supabase PostgreSQL** database via `DATABASE_URL` with SSL required.
- Production settings enforced (`DEBUG=False`, environment-managed secrets, `ALLOWED_HOSTS`, and `CSRF_TRUSTED_ORIGINS`).

## Local Setup Steps

1. Clone the repository and navigate into the project folder:
   ```bash
   git clone [https://github.com/CatOfMoonVeil/MindBalance-Radaza-Gyro-G6.git](https://github.com/CatOfMoonVeil/MindBalance-Radaza-Gyro-G6.git)
   cd MindBalance-Radaza-Gyro-G6
