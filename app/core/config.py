import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent.parent

class Settings(BaseSettings):
    PROJECT_NAME: str = "Peacock – Smart Wedding Reception Management System"
    SECRET_KEY: str = "peacock-secret-key-secure-wedding-system-2026"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours
    
    MYSQL_USER: str = "root"
    MYSQL_PASSWORD: str = "root"
    MYSQL_HOST: str = "127.0.0.1"
    MYSQL_PORT: int = 3306
    MYSQL_DB: str = "peacock_db"
    DATABASE_URL: str = "mysql+pymysql://root:root@127.0.0.1:3306/peacock_db?charset=utf8mb4"
    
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

    model_config = SettingsConfigDict(
        env_file=str(BASE_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()
