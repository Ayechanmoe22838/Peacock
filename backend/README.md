# Backend Deployment & Docker Guide – PEACOCK

This directory contains the production-ready Docker and Railway deployment configurations for the **PEACOCK** FastAPI backend service.

---

## 📁 Architecture Overview

- `Dockerfile`: Multi-stage Python 3.11-slim container with PostgreSQL and MySQL client libraries, healthchecks, and cached package installation.
- `entrypoint.sh`: Auto-retries database connection, runs Alembic migrations, seeds default accounts and wedding catalogs if the database is fresh, and launches Uvicorn on dynamic `$PORT`.
- `railway.json`: Railway configuration defining Dockerfile build settings, healthchecks (`/health`), and restart policies.
- `requirements.txt`: Python package dependencies including `psycopg2-binary`.
- `run.py`: Local & container development entrypoint binding to `0.0.0.0:$PORT`.

---

## 🚀 Deploying to Railway (Backend Microservice)

### Step 1: Create a Railway Project & Add PostgreSQL
1. Go to your [Railway Dashboard](https://railway.app/).
2. Click **New Project** → **Provision PostgreSQL**.
3. Railway will provision a high-performance PostgreSQL 16 database.

### Step 2: Deploy the Backend Service
1. Click **+ New** → **GitHub Repo** and select this repository.
2. Under the service **Settings**:
   - **Root Directory**: Leave as `/` (or select `/backend`).
   - **Dockerfile Path**: `backend/Dockerfile` (if root directory is `/`) or `Dockerfile` (if root is `/backend`).
3. Under **Variables**, Railway automatically provides database credentials:
   - `DATABASE_URL` (format: `postgresql://postgres:...` or `postgres://...`, auto-normalized)
   - OR `POSTGRES_URL`
   - OR individual variables (`PGHOST`, `PGPORT`, `PGUSER`, `PGPASSWORD`, `PGDATABASE`).
4. Set optional variables:
   - `SECRET_KEY`: `your-random-32-character-secret-key`
   - `PROJECT_NAME`: `Peacock – Smart Wedding Reception Management System`

### Step 3: Verify Deployment
- Railway will perform a health check on `GET /health`.
- The entrypoint script will automatically run migrations and seed:
  - Admin account: `admin@peacock.com` / `AdminPassword123!`
  - Customer account: `customer@peacock.com` / `CustomerPassword123!`
  - 12 Myanmar & International Catering Menus
  - 13 Wedding Invitation Card Templates
  - Venues, Decor Styles, and Packages

---

## 🐳 Local Docker Run

### Build Backend Image
```bash
docker build -t peacock-backend -f backend/Dockerfile .
```

### Run Backend Container
```bash
docker run -d \
  -p 8000:8000 \
  -e PORT=8000 \
  -e DATABASE_URL="mysql+pymysql://root:root@host.docker.internal:3306/peacock_db?charset=utf8mb4" \
  --name peacock-backend-container \
  peacock-backend
```
