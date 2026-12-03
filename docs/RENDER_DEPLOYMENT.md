# Deploy PEACOCK to Render

This project uses FastAPI and Jinja2 to serve both the website and backend from
the same process. You do not need a separate frontend service. For a free demo,
run the web service on Render's Free plan and connect it to a free Neon
PostgreSQL database.

## Free-plan limitations

- Render Free web services sleep after 15 minutes without traffic and can take
  about a minute to wake up. The free instance-hour allowance is 750 hours per
  workspace per month.
- Free web services have an ephemeral filesystem. Uploaded receipts and other
  user files disappear when the service sleeps, restarts, or redeploys. The
  static images committed in this repository are not affected.
- The app currently stores user uploads on its local filesystem; it does not
  yet integrate an external object-storage service. Persistent uploads on a
  free web plan require adding that integration.
- Render's own free PostgreSQL database expires 30 days after creation. This
  guide uses Neon Free for a longer-lived hobby/demo database instead.
- These free services are for demos and hobby projects, not production.

## 1. Prepare the repository

1. Push the project to a GitHub repository that Render can access.
2. Confirm that `render.yaml` is at the repository root.
3. Keep `.env` and all credentials out of Git. Configure production secrets in
   Render, not in source files.

## 2. Create a free PostgreSQL database

1. Create a free account at [Neon](https://neon.tech/).
2. Create a PostgreSQL project. Select a region close to Singapore if available.
3. In Neon, open **Connect** and copy the connection string. Use the pooled
   connection option if Neon offers it, and ensure the URL includes
   `sslmode=require`.
4. Keep this connection string private. You will paste it into Render as
   `DATABASE_URL`; do not commit it to Git or put it in `render.yaml`.

Neon's current Free plan includes a permanent free tier with usage limits and
automatically suspends idle compute. Check its current [plan limits](https://neon.com/pricing).

## 3. Deploy the free web service

1. Sign in to [Render](https://render.com/) and choose **New > Blueprint**.
2. Connect the GitHub repository and select the branch to deploy.
3. Render reads `render.yaml` and configures `peacock-web` as a **Free** Python
   web service. It does not create a paid Render database or disk.
4. When prompted for environment values, enter:
   - `DATABASE_URL`: the Neon connection string from the previous section.
   - `ADMIN_PASSWORD`: a unique password of at least 12 characters.
   - `ADMIN_PHONE`: the administrator's phone number.
5. Render generates `SECRET_KEY`; leave it private.
6. Apply the Blueprint. Render installs `requirements.txt` and starts Uvicorn
   on the port Render provides. The app creates missing PostgreSQL tables when
   it starts. The Blueprint's initial deploy hook then creates the administrator
   using the environment values you entered.

## 4. Confirm the administrator

Render Free does not provide Shell access. The initial deploy hook runs
`python scripts/create_admin.py` after the first successful deployment, so no
manual shell command is needed. Check the service's **Events/Logs** for the
message that confirms the administrator account was created.

The script uses `ADMIN_EMAIL`, `ADMIN_NAME`, `ADMIN_PASSWORD`, and `ADMIN_PHONE`
from the service environment. It encrypts the phone number and refuses to
overwrite an existing account. Sign in with the configured email and password.

Do not run `python scripts/seed_data.py` on a real production database. That
script creates demo customer accounts with published sample passwords and
sample wedding records. Use it only in a disposable demo environment.

## 5. Verify the deployment

1. Wait for the Render service status to become **Live**.
2. Open `https://<your-service>.onrender.com/health`. A working app and database
   return `{"status":"ok"}`.
3. Open the service URL and confirm the home page and static images load.
4. Sign in as the administrator and try the main pages. You can test file
   uploads, but treat them as temporary on Render Free.

The application creates missing database tables on startup using SQLAlchemy
metadata. The current Alembic initial revision is empty, so do not rely on
`alembic upgrade head` to create the tables. For future schema changes, add and
test real Alembic migrations before deploying.

## 6. How the connections work

```text
Browser -- HTTPS --> peacock-web (FastAPI + Jinja2 templates/static files)
                           |
                           +-- DATABASE_URL --> Neon PostgreSQL
                           +-- temporary filesystem --> uploaded files
```

The browser loads pages and static assets from the same web service, so there
is no separate frontend API URL or CORS configuration to set. The Render
Neon URL is normalized to SQLAlchemy's `postgresql+psycopg` driver by the
application. Local MySQL URLs continue to work for development.

## Optional: use Render's free PostgreSQL

You can create a Render Free PostgreSQL database instead of Neon and paste its
internal connection string into `DATABASE_URL`. This keeps the database under
Render, but Render's free database expires 30 days after creation. Export or
migrate your data before it expires.

## Troubleshooting

- **Health check fails:** Check the `peacock-web` logs and verify the
  `DATABASE_URL` value and its `sslmode=require` option.
- **Database connection error:** Confirm the Neon database is active and that
  `psycopg` is installed from `requirements.txt`.
- **Admin creation fails:** Confirm `ADMIN_EMAIL`, `ADMIN_PASSWORD`, and
  `ADMIN_PHONE` are set in the web service environment, then rerun the command
  from the service Shell.
- **Uploads disappear:** This is expected on Render Free. Use an external object
  storage provider after integrating it with the app, or upgrade to a paid
  Render service with a persistent disk if uploaded files need to survive
  sleeps and deployments.
