# Production Deployment Guide: Docker & Railway – PEACOCK

This guide provides end-to-end instructions for deploying the **PEACOCK – Smart Wedding Reception Management System** to production using **Docker** and **Railway**.

---

## 🏗️ Architecture Options

You can deploy PEACOCK using either of the following two architectures:

```
Option A: Unified Full-Stack (Recommended for Simple 1-Click Railway Deploy)
┌────────────────────────────────────────────────────────┐
│                   Railway Cloud                        │
│                                                        │
│  ┌─────────────────────────┐   ┌────────────────────┐  │
│  │   Railway PostgreSQL    │◄──┤   PEACOCK Service  │  │
│  │ (High Availability DB)  │   │   (FastAPI/Uvicorn)│  │
│  └─────────────────────────┘   └─────────▲──────────┘  │
│                                          │             │
└──────────────────────────────────────────┼─────────────┘
                                           │ HTTPS
                                        Couples & Admin

Option B: Split Services (Backend Microservice + Frontend Nginx CDN)
┌─────────────────────────────────────────────────────────────────┐
│                        Railway Cloud                            │
│                                                                 │
│  ┌──────────────────┐   ┌────────────────┐    ┌───────────────┐ │
│  │Railway PostgreSQL│◄──┤ Backend Service│◄───┤Frontend Nginx │ │
│  │   (Database)     │   │ (FastAPI:8000) │    │  (Static/CDN) │ │
│  └──────────────────┘   └────────────────┘    └───────▲───────┘ │
│                                                       │         │
└───────────────────────────────────────────────────────┼─────────┘
                                                        │ HTTPS
                                                     End Users
```

---

## 🚀 Option A: 1-Click Unified Railway Deployment

This approach builds the entire application into a single container and connects directly to Railway's managed PostgreSQL database.

### Step 1: Provision PostgreSQL on Railway
1. Navigate to your [Railway Dashboard](https://railway.app/).
2. Click **New Project** → Select **Provision PostgreSQL**.
3. Railway will provision a high-performance PostgreSQL 16 container.

### Step 2: Deploy PEACOCK
1. In the same project, click **+ New** → **GitHub Repo** → Choose your repository.
2. Railway detects the root `Dockerfile` and `railway.json`.
3. Under the service **Settings**:
   - **Root Directory**: `/`
   - **Dockerfile Path**: `Dockerfile`
4. Under the service **Variables**, link Railway's PostgreSQL database:
   - Railway automatically provides `DATABASE_URL` (format `postgresql://...` or `postgres://...`).
   - *Peacock automatically normalizes `postgres://` to `postgresql://`.*
   - Add custom environment variables:
     ```env
     SECRET_KEY=peacock-super-secure-production-key-2026-wedding
     PROJECT_NAME="Peacock – Smart Wedding Reception Management System"
     PORT=8000
     ```

### Step 3: Automated Startup & Seeding
On first container launch:
1. `entrypoint.sh` runs a database connectivity check with automatic retry.
2. Alembic migrations verify and configure table schemas.
3. `scripts/seed_data.py` auto-seeds:
   - Default administrator (`admin@peacock.com` / `AdminPassword123!`).
   - Default customer couple (`customer@peacock.com` / `CustomerPassword123!`).
   - 12 authentic Myanmar & International catering banquet menus.
   - 13 high-resolution wedding invitation stationery card templates.
   - Luxury venue halls, decor styles, and sample packages.
4. Uvicorn starts serving on `$PORT`.
5. Railway's health check verifies `GET /health` and marks the deployment **Active**.

---

## 🌐 Option B: Separate Backend & Frontend Services

For advanced microservice scaling where static assets are cached at the edge via Nginx.

### Step 1: Deploy Backend (`backend/`)
1. In Railway, click **+ New** → **GitHub Repo**.
2. Name service: `backend`.
3. Under **Settings**:
   - **Root Directory**: `/`
   - **Dockerfile Path**: `backend/Dockerfile`
4. Under **Variables**:
   - Add MySQL connection from the provisioned MySQL plugin.
   - Add `SECRET_KEY`.
5. Under **Networking**:
   - Note the Railway Private Domain (e.g., `backend.railway.internal`).

### Step 2: Deploy Frontend (`frontend/`)
1. Click **+ New** → **GitHub Repo**.
2. Name service: `frontend`.
3. Under **Settings**:
   - **Root Directory**: `/frontend`
   - **Dockerfile Path**: `Dockerfile`
4. Under **Variables**:
   - `BACKEND_URL`: `http://${{backend.RAILWAY_PRIVATE_DOMAIN}}:8000` (or `https://${{backend.RAILWAY_STATIC_URL}}`).
5. Under **Networking**:
   - Click **Generate Domain** or link your custom domain (e.g. `wedding.peacock.com`).
   - The frontend Nginx container listens on dynamic `$PORT`, caches `/static/` files with 30-day cache headers, and proxies all other requests to the backend.

---

## 🐳 Local Multi-Container Deployment via Docker Compose

To run MySQL, Backend, and Frontend locally in Docker:

```bash
# Start all three services in background
docker compose up -d --build

# View container logs
docker compose logs -f

# Check running status
docker compose ps
```

Services exposed locally:
- **Frontend (Nginx Reverse Proxy):** `http://localhost:80`
- **Backend API Direct:** `http://localhost:8000`
- **Backend Health Check:** `http://localhost:8000/health`
- **Frontend Health Check:** `http://localhost/healthz`
- **MySQL Database:** `127.0.0.1:3306` (user: `root`, password: `root`)

To stop containers and keep data:
```bash
docker compose down
```

To clean everything including persistent MySQL volumes:
```bash
docker compose down -v
```

---

## 🔒 Security Best Practices for Railway Deployment

1. **Secret Key:** Always set a unique, cryptographically random `SECRET_KEY` in Railway Variables.
2. **Database Passwords:** Use Railway's internal private networking (`railway.internal`) so the database is never exposed to the public internet.
3. **SSL/TLS:** Railway automatically provisions and renews Let's Encrypt SSL certificates for all generated or custom domains.
4. **Data Encryption:** Customer telephone numbers are protected at rest using AES-128 Fernet encryption (`app/core/encryption.py`).
5. **Session Cookies:** Set `HttpOnly`, `SameSite=Lax`, and `Secure` headers in production.
