# FastAPI Backend — Initial Setup Guide

> **Stack:** FastAPI · MySQL · SQLAlchemy · Alembic · Pydantic · JWT Auth

---

## Prerequisites

| Tool | Minimum Version |
|---|---|
| Python | 3.11+ |
| MySQL | 8.0+ |
| pip | latest |

---

## 1 — Clone & Virtual Environment

```bash
# Clone the repo (adjust URL as needed)
git clone <your-repo-url>
cd fastapi_app

# Create and activate a virtual environment
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

---

## 2 — Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3 — Environment Variables

Copy the sample and fill in your values:

```bash
cp .env .env.local   # optional: keep a local copy
```

Open `.env` and update:

```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=fastapi_db
DB_USER=root
DB_PASSWORD=your_mysql_password

SECRET_KEY=your-super-secret-key
JWT_SECRET_KEY=your-jwt-secret-key
```

---

## 4 — Create MySQL Database

```sql
-- Run in MySQL shell or any GUI (TablePlus, DBeaver, etc.)
CREATE DATABASE fastapi_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

---

## 5 — Run Alembic Migrations

```bash
# Generate the first migration (auto-detects models)
alembic revision --autogenerate -m "initial_users_table"

# Apply migrations to the database
alembic upgrade head
```

To roll back the last migration:
```bash
alembic downgrade -1
```

---

## 6 — Start the Application

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Expected startup output:
```
INFO  | Application startup complete.
INFO  | ✅ Database connection verified successfully.
INFO  | Uvicorn running on http://0.0.0.0:8000
```

---

## 7 — Verify Setup

### Health Check
```bash
curl http://localhost:8000/health
```
Expected response:
```json
{
  "status": "healthy",
  "app": "FastAPI Backend",
  "version": "1.0.0",
  "environment": "development",
  "database": "connected"
}
```

### Version
```bash
curl http://localhost:8000/version
```

### Swagger UI
Open in browser: [http://localhost:8000/docs](http://localhost:8000/docs)

### ReDoc
Open in browser: [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

## 8 — Test Auth Flow

```bash
# Register a user
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"dev@example.com","username":"devuser","password":"secret123"}'

# Login and get JWT token
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=dev@example.com&password=secret123"

# Use the token
curl http://localhost:8000/auth/me \
  -H "Authorization: Bearer <your_token_here>"
```

---

## Project Structure

```
fastapi_app/
├── alembic/
│   ├── versions/          ← generated migration files
│   ├── env.py             ← alembic runtime config
│   └── script.py.mako     ← migration file template
├── core/
│   ├── config.py          ← pydantic-settings (reads .env)
│   └── database.py        ← engine, session, Base, get_db
├── models/
│   └── user.py            ← SQLAlchemy User model
├── routes/
│   ├── auth.py            ← /auth  (register, login, me)
│   ├── users.py           ← /users CRUD
│   ├── tenants.py         ← /tenants (stub)
│   ├── marketplace.py     ← /marketplace (stub)
│   ├── subscriptions.py   ← /subscriptions (stub)
│   ├── notifications.py   ← /notifications (stub)
│   ├── admin.py           ← /admin (stub)
│   ├── ai_chatbot.py      ← /ai/chatbot (stub)
│   ├── ai_resume.py       ← /ai/resume (stub)
│   └── ai_document.py     ← /ai/document (stub)
├── templates/
├── .env
├── alembic.ini
├── main.py                ← app factory, middleware, system routes
└── requirements.txt
```

---

## Completion Checklist

- [ ] Project structure created
- [ ] Virtual environment set up and dependencies installed
- [ ] `.env` configured with DB credentials
- [ ] MySQL database created
- [ ] `alembic upgrade head` ran successfully
- [ ] `uvicorn main:app --reload` starts without errors
- [ ] `GET /health` returns `"status": "healthy"`
- [ ] `GET /version` returns version info
- [ ] `/docs` Swagger UI is accessible
- [ ] Auth flow (register → login → /me) tested
- [ ] Code committed and pushed to repository

---

## Common Issues

| Problem | Fix |
|---|---|
| `Access denied for user` | Check `DB_USER` / `DB_PASSWORD` in `.env` |
| `Unknown database` | Run `CREATE DATABASE fastapi_db;` in MySQL |
| `ModuleNotFoundError` | Activate venv and run `pip install -r requirements.txt` |
| `alembic: command not found` | Ensure venv is active; alembic is installed via requirements |
| Port 8000 already in use | Use `--port 8001` or kill the existing process |
