# ==============================================================================
# PEACOCK - Smart Wedding Reception Management System
# Backend Dockerfile (Optimized for Railway & Production)
# ==============================================================================

FROM python:3.11-slim

# Prevent Python from buffering stdout/stderr and writing .pyc files
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app \
    PORT=8000

# Install system runtime & compilation tools
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    gcc \
    libpq-dev \
    default-libmysqlclient-dev \
    pkg-config \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy dependency specifications first for Docker layer caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy application code, database migrations, and seed scripts
COPY app/ ./app/
COPY alembic/ ./alembic/
COPY alembic.ini .
COPY scripts/ ./scripts/
COPY media/ ./media/
COPY run.py .
COPY backend/entrypoint.sh ./entrypoint.sh

# Ensure required media directories exist and set execution permissions
RUN mkdir -p media/venues media/packages media/vendors media/invitations media/payment_receipts && \
    chmod +x ./entrypoint.sh

# Expose dynamic application port (Railway binds to $PORT)
EXPOSE 8000

# Container healthcheck using Railway /health endpoint
HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
    CMD curl -f http://localhost:${PORT}/health || exit 1

# Start container via entrypoint
ENTRYPOINT ["/bin/sh", "./entrypoint.sh"]
