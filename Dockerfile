# ==============================================================================
# PEACOCK - Smart Wedding Reception Management System
# Full-Stack Unified Dockerfile (Single-Container Production & Railway)
# ==============================================================================

FROM python:3.11-slim

# Prevent Python buffering & pyc bytecode generation
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app \
    PORT=8000

# Install runtime utilities
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    gcc \
    libpq-dev \
    default-libmysqlclient-dev \
    pkg-config \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy dependency specifications and install
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy application code, migrations, seed data, and entrypoint
COPY app/ ./app/
COPY alembic/ ./alembic/
COPY alembic.ini .
COPY scripts/ ./scripts/
COPY media/ ./media/
COPY run.py .
COPY entrypoint.sh .

# Ensure directory permissions
RUN mkdir -p media/venues media/packages media/vendors media/invitations media/payment_receipts && \
    chmod +x entrypoint.sh

# Dynamic application port
EXPOSE 8000

# Healthcheck
HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
    CMD curl -f http://localhost:${PORT}/health || exit 1

ENTRYPOINT ["/bin/sh", "./entrypoint.sh"]
