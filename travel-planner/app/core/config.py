from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application configuration loaded from environment variables.
    """

    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parent.parent / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
        populate_by_name=True,
    )

    # ------------------------------------------------------------------
    # Application
    # ------------------------------------------------------------------
    app_name: str = Field(
        default="Travel Planner System",
        alias="APP_NAME",
    )

    app_version: str = Field(
        default="0.1.0",
        alias="APP_VERSION",
    )

    app_env: str = Field(
        default="development",
        alias="APP_ENV",
    )

    # ------------------------------------------------------------------
    # API
    # ------------------------------------------------------------------
    host: str = Field(
        default="0.0.0.0",
        alias="HOST",
    )

    port: int = Field(
        default=8000,
        alias="PORT",
    )

    # ------------------------------------------------------------------
    # Logging
    # ------------------------------------------------------------------
    log_level: str = Field(
        default="INFO",
        alias="LOG_LEVEL",
    )

    # ------------------------------------------------------------------
    # Database
    # ------------------------------------------------------------------
    postgres_server: str = Field(
        default="localhost",
        alias="POSTGRES_SERVER",
    )

    postgres_port: int = Field(
        default=5432,
        alias="POSTGRES_PORT",
    )

    postgres_user: str = Field(
        default="postgres",
        alias="POSTGRES_USER",
    )

    postgres_password: str = Field(
        default="postgres",
        alias="POSTGRES_PASSWORD",
    )

    postgres_database: str = Field(
        default="app_db",
        alias="POSTGRES_DATABASE",
    )

    postgres_app_username: str | None = Field(
        default=None,
        alias="POSTGRES_APP_USERNAME",
    )

    postgres_app_password: str | None = Field(
        default=None,
        alias="POSTGRES_APP_PASSWORD",
    )

    postgres_app_database: str | None = Field(
        default=None,
        alias="POSTGRES_APP_DATABASE",
    )

    db_echo: bool | None = Field(
        default=False,
        alias="DB_ECHO",
    )

    @property
    def database_url(self) -> str:
        """
        Build a SQLAlchemy-compatible database URL.
        """
        user = self.postgres_app_username or self.postgres_user
        password = self.postgres_app_password or self.postgres_password
        database = self.postgres_app_database or self.postgres_database
        server = self.postgres_server
        port = self.postgres_port
        return f"postgresql+asyncpg://{user}:{password}@{server}:" f"{port}/{database}"

    # ------------------------------------------------------------------
    # LLM
    # ------------------------------------------------------------------

    groq_api_key: str | None = Field(
        default=None,
        alias="GROQ_API_KEY",
    )
    groq_model: str | None = Field(
        default=None,
        alias="GROQ_MODEL",
    )

    openai_api_key: str | None = Field(
        default=None,
        alias="OPENAI_API_KEY",
    )
    openai_model: str | None = Field(
        default=None,
        alias="OPENAI_MODEL",
    )

    temprature: int | None = Field(
        default=0,
        alias="TEMPERATURE",
    )


@lru_cache
def get_settings() -> Settings:
    """
    Returns a cached Settings instance.
    """
    return Settings()


settings = get_settings()
