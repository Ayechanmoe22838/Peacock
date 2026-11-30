# Deploy PEACOCK to Render

This project uses FastAPI and Jinja2 to serve both the website and backend from
the same process. You do not need a separate frontend service: Render runs one
web service for the application and one managed PostgreSQL database.

## 1. Prepare the repository

1. Push the project to a GitHub repository that Render can access.
2. Confirm that `render.yaml` is at the repository root.
3. Keep `.env` and all credentials out of Git. Configure production secrets in
   Render, not in source files.

## 2. Create the Render services

1. Sign in to [Render](https://render.com/) and choose **New > Blueprint**.
2. Connect the GitHub repository and select the branch to deploy.
3. Render reads `render.yaml` and creates:
   - `peacock-web`, the FastAPI service that renders the frontend and handles
     backend requests.
   - `peacock-db`, the PostgreSQL database connected to the web service using
     the private connection string.
   - A persistent disk mounted at `/opt/render/project/src/media` for uploaded
     receipts and other user-uploaded files.
4. When prompted, enter unique production values for `ADMIN_PASSWORD` and
   `ADMIN_PHONE`. Use a password of at least 12 characters. Render generates
   `SECRET_KEY`; leave that value private.
5. Apply the Blueprint. The initial build installs `requirements.txt`; the
   start command binds Uvicorn to Render's assigned `$PORT`.

The included Blueprint uses paid Render plans because persistent disks and the
configured database plan are not available on Render's free plans. You can
change plans in the Blueprint, but without persistent storage uploaded files
may be lost when a free service restarts or deploys.

## 3. Create the first administrator

On the `peacock-web` service, open **Shell** and run:

```bash
python scripts/create_admin.py
```

The script uses `ADMIN_EMAIL`, `ADMIN_NAME`, `ADMIN_PASSWORD`, and `ADMIN_PHONE`
from the service environment. It encrypts the phone number and refuses to
overwrite an existing account. Sign in with the configured email and password.

Do not run `python scripts/seed_data.py` on a real production database. That
script creates demo customer accounts with published sample passwords and
sample wedding records. Use it only in a disposable demo environment.

## 4. Verify the deployment

1. Wait for the Render service status to become **Live**.
2. Open `https://<your-service>.onrender.com/health`. A working app and database
   return `{"status":"ok"}`.
3. Open the service URL and confirm the home page and static images load.
4. Sign in as the administrator, create a venue, and check that newly uploaded
   files remain available after a redeploy.

The application creates missing database tables on startup using SQLAlchemy
metadata. The current Alembic initial revision is empty, so do not rely on
`alembic upgrade head` to create the tables. For future schema changes, add and
test real Alembic migrations before deploying.

## 5. How the connections work

```text
Browser -- HTTPS --> peacock-web (FastAPI + Jinja2 templates/static files)
                           |
                           +-- private DATABASE_URL --> peacock-db (PostgreSQL)
                           +-- persistent disk ------> /media uploads
```

The browser loads pages and static assets from the same web service, so there
is no separate frontend API URL or CORS configuration to set. The Render
PostgreSQL URL is normalized to SQLAlchemy's `postgresql+psycopg` driver by the
application. Local MySQL URLs continue to work for development.

## Troubleshooting

- **Health check fails:** Check the `peacock-web` logs and confirm Render
  populated `DATABASE_URL` from `peacock-db`.
- **Database connection error:** Ensure the database and web service are in the
  same Render region and that `psycopg` is installed from `requirements.txt`.
- **Admin creation fails:** Confirm `ADMIN_EMAIL`, `ADMIN_PASSWORD`, and
  `ADMIN_PHONE` are set in the web service environment, then rerun the command
  from the service Shell.
- **Uploads disappear:** Confirm the disk is mounted at the same path configured
  in `UPLOAD_DIR`. A local container filesystem without a mounted disk is
  ephemeral.
