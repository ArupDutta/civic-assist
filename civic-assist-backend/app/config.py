try:
    # pydantic v2+ exposes settings in pydantic_settings; use when available
    from pydantic_settings import BaseSettings, SettingsConfigDict
except Exception:
    # Fallback for environments/linters where pydantic_settings isn't available
    from pydantic import BaseSettings

    # Minimal substitute allowing SettingsConfigDict usage as a plain dict
    SettingsConfigDict = dict
from pydantic import Field

class Settings(BaseSettings):
    """
    Application configuration loaded from environment variables.
    """

    # Database
    DATABASE_URL: str = "sqlite:///./civic_assist.db"

    # File Upload
    UPLOAD_FOLDER: str = "uploads"

    # LLM
    OPENAI_API_KEY: str
    LLM_MODEL: str = "gpt-4.1-mini"

    # Default category
    DEFAULT_CATEGORY: str = "Other"
    

    ALLOWED_ORIGINS: list[str] = Field(
    default=["http://localhost:5173"]
)

    # Load environment variables from .env
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()

