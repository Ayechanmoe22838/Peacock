import os
from pathlib import Path
from typing import Any
from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent.parent

class Settings(BaseSettings):
    PROJECT_NAME: str = "Peacock – Smart Wedding Reception Management System"
    SECRET_KEY: str = "peacock-secret-key-secure-wedding-system-2026"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours
    
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "root"
    POSTGRES_HOST: str = "127.0.0.1"
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = "peacock_db"
    DATABASE_URL: str = "postgresql://postgres:root@127.0.0.1:5432/peacock_db"
    PORT: int = 8000
    
    BASE_DIR: Path = BASE_DIR
    UPLOAD_DIR: Path = BASE_DIR / "media"
    
    CURRENCY_CODE: str = "MMK"
    CURRENCY_SYMBOL: str = "Ks"
    
    ADMIN_EMAIL: str = "admin@peacock.com"
    ADMIN_PASSWORD: str = "AdminPassword123!"
    ADMIN_NAME: str = "Peacock Administrator"
    
    # Official KPay account details for customer payment display
    KPAY_PHONE: str = "09450012345"
    KPAY_NAME: str = "PEACOCK WEDDING SERVICES"
    KPAY_QR_IMAGE: str = "/static/images/kpay_qr.png"

    @model_validator(mode="after")
    def compute_database_url_and_port(self) -> "Settings":
        import re

        # Dynamic port detection for Railway and Docker
        if "PORT" in os.environ:
            try:
                self.PORT = int(os.environ["PORT"])
            except ValueError:
                pass

        # Dynamic Database URL detection: supports Railway PostgreSQL plugin variables
        raw_url = (
            os.environ.get("DATABASE_URL")
            or os.environ.get("POSTGRES_URL")
            or os.environ.get("DATABASE_PUBLIC_URL")
            or os.environ.get("DATABASE_PRIVATE_URL")
            or self.DATABASE_URL
        )

        # Check if Railway individual PostgreSQL env vars are present
        if not raw_url or raw_url == "postgresql://postgres:root@127.0.0.1:5432/peacock_db":
            if os.environ.get("PGHOST"):
                host = os.environ.get("PGHOST", self.POSTGRES_HOST)
                port = os.environ.get("PGPORT", str(self.POSTGRES_PORT))
                user = os.environ.get("PGUSER", self.POSTGRES_USER)
                password = os.environ.get("PGPASSWORD", self.POSTGRES_PASSWORD)
                database = os.environ.get("PGDATABASE", self.POSTGRES_DB)
                raw_url = f"postgresql://{user}:{password}@{host}:{port}/{database}"

        # Railway / Heroku often supply 'postgres://' which SQLAlchemy 1.4+ / 2.0 requires as 'postgresql://'
        if raw_url.startswith("postgres://"):
            raw_url = "postgresql://" + raw_url[len("postgres://"):]

        # For MySQL compatibility fallback
        if raw_url.startswith("mysql://"):
            raw_url = "mysql+pymysql://" + raw_url[len("mysql://"):]
        elif raw_url.startswith("mysql2://"):
            raw_url = "mysql+pymysql://" + raw_url[len("mysql2://"):]

        # Charset parameter is MySQL-specific; strip if present on PostgreSQL
        if "postgresql" in raw_url:
            raw_url = re.sub(r'[\?&]charset=[^&]+', '', raw_url)
            if raw_url.endswith("?"):
                raw_url = raw_url[:-1]
        elif "mysql" in raw_url and "charset=" not in raw_url:
            raw_url += ("&" if "?" in raw_url else "?") + "charset=utf8mb4"

        self.DATABASE_URL = raw_url
        return self

    model_config = SettingsConfigDict(
        env_file=str(BASE_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()
