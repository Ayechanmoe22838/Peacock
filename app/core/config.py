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
    
    MYSQL_USER: str = "root"
    MYSQL_PASSWORD: str = "COOVgRGDSdAfutaZCPXuBABaohETRQis"
    MYSQL_HOST: str = "mysql.railway.internal"
    MYSQL_PORT: int = 3306
    MYSQL_DB: str = "railway"
    DATABASE_URL: str = "mysql://root:COOVgRGDSdAfutaZCPXuBABaohETRQis@mysql.railway.internal:3306/railway"
    LOCAL_DATABASE_URL: str = "mysql+pymysql://root:root@127.0.0.1:3306/peacock_db?charset=utf8mb4"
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
        import socket

        # Dynamic port detection for Railway and Docker
        if "PORT" in os.environ:
            try:
                self.PORT = int(os.environ["PORT"])
            except ValueError:
                pass

        # Dynamic Database URL detection: supports Railway MySQL and PostgreSQL variables
        raw_url = (
            os.environ.get("DATABASE_URL")
            or os.environ.get("MYSQL_URL")
            or os.environ.get("POSTGRES_URL")
            or os.environ.get("DATABASE_PUBLIC_URL")
            or os.environ.get("DATABASE_PRIVATE_URL")
            or self.DATABASE_URL
        )

        # Check if individual Railway MySQL variables are present
        if not raw_url and os.environ.get("MYSQLHOST"):
            host = os.environ.get("MYSQLHOST", self.MYSQL_HOST)
            port = os.environ.get("MYSQLPORT", str(self.MYSQL_PORT))
            user = os.environ.get("MYSQLUSER", self.MYSQL_USER)
            password = os.environ.get("MYSQLPASSWORD", self.MYSQL_PASSWORD)
            database = os.environ.get("MYSQLDATABASE", self.MYSQL_DB)
            raw_url = f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}"

        # If Railway private domain mysql.railway.internal is specified but unreachable locally,
        # fallback to local database ONLY when running locally outside Railway/Docker
        is_railway = any(k.startswith("RAILWAY_") for k in os.environ) or os.environ.get("PORT") is not None
        if not is_railway and "mysql.railway.internal" in raw_url:
            try:
                # Use getaddrinfo to support IPv4 and IPv6 resolution
                socket.getaddrinfo("mysql.railway.internal", 3306)
            except Exception:
                raw_url = os.environ.get("LOCAL_DATABASE_URL") or self.LOCAL_DATABASE_URL

        # Railway / Heroku often supply 'postgres://' which SQLAlchemy 1.4+ / 2.0 requires as 'postgresql://'
        if raw_url.startswith("postgres://"):
            raw_url = "postgresql://" + raw_url[len("postgres://"):]

        # For MySQL driver normalization (SQLAlchemy requires 'mysql+pymysql://')
        if raw_url.startswith("mysql://"):
            raw_url = "mysql+pymysql://" + raw_url[len("mysql://"):]
        elif raw_url.startswith("mysql2://"):
            raw_url = "mysql+pymysql://" + raw_url[len("mysql2://"):]

        # Charset parameter is MySQL-specific; strip if present on PostgreSQL, ensure present on MySQL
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
