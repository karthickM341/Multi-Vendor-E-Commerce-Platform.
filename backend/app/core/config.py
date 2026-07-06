from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application Settings
    Loads all configuration from .env file.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    # ==========================================================
    # Application
    # ==========================================================
    APP_NAME: str = "Multi Vendor E-Commerce Platform"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # ==========================================================
    # Database
    # ==========================================================
    DATABASE_URL: str = Field(
    default="mysql+pymysql://root:admin123@localhost:3306/multivendor_db"
)

    # ==========================================================
    # JWT Authentication
    # ==========================================================
    SECRET_KEY: str = Field(
        default="CHANGE_THIS_SECRET_KEY_IN_PRODUCTION"
    )

    ALGORITHM: str = "HS256"

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # ==========================================================
    # Admin
    # ==========================================================
    ADMIN_EMAIL: str = "admin@example.com"

    ADMIN_PASSWORD: str = "Admin@123"

    # ==========================================================
    # Email
    # ==========================================================
    SMTP_HOST: str = ""
    SMTP_PORT: int = 587
    SMTP_USERNAME: str = ""
    SMTP_PASSWORD: str = ""
    SMTP_FROM: str = ""

    # ==========================================================
    # File Upload
    # ==========================================================
    UPLOAD_DIR: str = "uploads"

    MAX_FILE_SIZE: int = 5 * 1024 * 1024

    # ==========================================================
    # Pagination
    # ==========================================================
    DEFAULT_PAGE_SIZE: int = 10

    MAX_PAGE_SIZE: int = 100

    # ==========================================================
    # CORS
    # ==========================================================
    ALLOWED_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]


@lru_cache
def get_settings() -> Settings:
    """
    Return cached application settings.
    """
    return Settings()


settings = get_settings()