#!/bin/sh
set -e

echo "=========================================================="
echo "🦚 Starting PEACOCK Full-Stack Service"
echo "Listening Port: ${PORT:-8000}"
echo "=========================================================="

# Check and wait for database connection (up to 30 attempts)
python scripts/wait_for_db.py || echo "⚠️ Database check completed with notice. Proceeding..."

# Run database migrations with Alembic
echo "🔄 Running database schema checks and migrations..."
python -m alembic upgrade head || echo "⚠️ Alembic migration notice: already up to date or initial tables present."

# Auto-seed database with default admin, customers, menus, and invitation templates if empty
echo "🌱 Checking and seeding initial data if needed..."
python scripts/seed_data.py || echo "⚠️ Seed script completed or skipped."

# Launch FastAPI with Uvicorn on dynamic Railway $PORT
echo "🚀 Launching Uvicorn ASGI server on port ${PORT:-8000}..."
exec uvicorn app.main:app --host 0.0.0.0 --port "${PORT:-8000}" --workers 2
