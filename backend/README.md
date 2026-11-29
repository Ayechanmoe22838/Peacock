# Backend Architecture – PEACOCK

As specified in `implementation.md` (Section 16: Project Architecture), the backend application is structured under `app/`:

- `app/main.py`: Main FastAPI entrypoint, middleware, routers, static/media mounts.
- `app/core/`: Application settings, database session factory, security, RBAC guards, and Fernet encryption.
- `app/models/`: 22 normalized SQLAlchemy ORM models.
- `app/schemas/`: Pydantic validation schemas.
- `app/routers/`: Modular HTTP route controllers (`auth`, `public`, `customer`, `admin`).
- `app/services/`: Reusable business logic services (`booking_service`, `payment_service`, `budget_service`, `report_service`, `encryption_service`, `notification_service`).
- `alembic/`: Database migrations.
- `tests/`: Automated pytest test suite.

To run the backend server:
```bash
uvicorn app.main:app --reload
```
