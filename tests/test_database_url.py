from app.core.config import Settings, normalize_database_url


def test_normalize_render_postgres_url():
    assert normalize_database_url("postgres://user:pass@host/db") == (
        "postgresql+psycopg://user:pass@host/db"
    )


def test_normalize_postgresql_url():
    assert normalize_database_url("postgresql://user:pass@host/db") == (
        "postgresql+psycopg://user:pass@host/db"
    )


def test_settings_normalizes_render_database_url():
    settings = Settings(
        _env_file=None,
        DATABASE_URL="postgres://user:pass@host/db",
    )

    assert settings.DATABASE_URL == "postgresql+psycopg://user:pass@host/db"


def test_preserve_other_database_urls():
    url = "mysql+pymysql://user:pass@host/db?charset=utf8mb4"
    assert normalize_database_url(url) == url


def test_health_check_uses_database(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
