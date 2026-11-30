import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from app.core.config import settings
from app.core.database import SessionLocal
from app.core.encryption import encrypt_data
from app.core.security import get_password_hash
from app.models import User


def create_admin() -> None:
    if len(settings.ADMIN_PASSWORD) < 12 or settings.ADMIN_PASSWORD == "AdminPassword123!":
        raise ValueError("Set a unique ADMIN_PASSWORD of at least 12 characters.")
    if not settings.ADMIN_EMAIL.strip():
        raise ValueError("Set ADMIN_EMAIL before creating the administrator.")
    if not settings.ADMIN_PHONE.strip():
        raise ValueError("Set ADMIN_PHONE before creating the administrator.")

    db = SessionLocal()
    try:
        if db.query(User).filter_by(email=settings.ADMIN_EMAIL).first():
            raise RuntimeError(
                f"An account for {settings.ADMIN_EMAIL} already exists; no changes were made."
            )

        db.add(
            User(
                full_name=settings.ADMIN_NAME,
                email=settings.ADMIN_EMAIL,
                phone=encrypt_data(settings.ADMIN_PHONE.strip()),
                password_hash=get_password_hash(settings.ADMIN_PASSWORD),
                role="admin",
                is_active=True,
            )
        )
        db.commit()
        print(f"Administrator account created for {settings.ADMIN_EMAIL}.")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    create_admin()
