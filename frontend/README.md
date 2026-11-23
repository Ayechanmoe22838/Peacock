# Frontend Reverse Proxy & Static CDN Guide – PEACOCK

This directory contains the production-ready Nginx Docker and Railway deployment configurations for the **PEACOCK** frontend reverse proxy layer.

---

## 📁 Architecture Overview

- `Dockerfile`: Lightweight Nginx Alpine image with `envsubst` and healthcheck support.
- `nginx.conf.template`: Template listening on Railway dynamic `$PORT`, caching `/static/` files with 30-day cache headers & gzip compression, and reverse-proxying application requests to `${BACKEND_URL}`.
- `entrypoint.sh`: Injects dynamic Railway port `$PORT` and backend endpoint `$BACKEND_URL` into Nginx configuration at startup.
- `railway.json`: Railway service configuration with `/healthz` healthchecks.
- `50x.html`: Peacock-branded fallback page shown if the backend is booting.

---

## 🚀 Deploying to Railway (Frontend Microservice)

### Step 1: Add Frontend Service in Railway
1. In your existing Railway Project containing MySQL and the Backend service:
2. Click **+ New** → **GitHub Repo** → select this repository.
3. Under the service **Settings**:
   - **Service Name**: `frontend`
   - **Root Directory**: `/frontend`
   - **Dockerfile Path**: `Dockerfile`

### Step 2: Configure Environment Variables
Under the **Variables** tab for the `frontend` service:
- `BACKEND_URL` (or `NEXT_PUBLIC_API_URL` / `NextAPIURL`): Set to your backend's internal or public URL.
  - Using Railway Private Networking: `http://${{backend.RAILWAY_PRIVATE_DOMAIN}}:8000`
  - Or using Backend Public Domain: `https://${{backend.RAILWAY_STATIC_URL}}`
- `PORT`: (Injected automatically by Railway, defaults to 80 locally).

### Step 3: Add Custom Domain or Public URL
Under service **Settings** → **Networking**:
- Click **Generate Domain** or bind your custom wedding reception domain.
- Users visiting the domain will reach Nginx, which serves static assets with sub-millisecond response times and proxies dynamic requests to FastAPI.

---

## 🐳 Local Docker Run

### Build Frontend Image
```bash
docker build -t peacock-frontend -f frontend/Dockerfile frontend/
```

### Run Frontend Container
```bash
docker run -d \
  -p 80:80 \
  -e PORT=80 \
  -e BACKEND_URL=http://host.docker.internal:8000 \
  --name peacock-frontend-container \
  peacock-frontend
```
