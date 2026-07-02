from pathlib import Path

from app.config import settings
from app.logging import get_logger

logger = get_logger(__name__)


def validate_configuration() -> None:
    """
    Validate application configuration during startup.

    Raises:
        RuntimeError: If a required configuration is invalid.
    """

    # ---------------------------------------------------------
    # OpenAI API Key
    # ---------------------------------------------------------

    if not settings.OPENAI_API_KEY.strip():
        raise RuntimeError(
            "OPENAI_API_KEY is missing."
        )

    # ---------------------------------------------------------
    # Upload Folder
    # ---------------------------------------------------------

    upload_path = Path(settings.UPLOAD_FOLDER)

    upload_path.mkdir(
        parents=True,
        exist_ok=True,
    )


    # ---------------------------------------------------------
    # Startup Summary
    # ---------------------------------------------------------

    logger.info("Configuration validated successfully.")
    logger.info("Database      : %s", settings.DATABASE_URL)
    logger.info("LLM Model     : %s", settings.LLM_MODEL)
    logger.info("Upload Folder : %s", settings.UPLOAD_FOLDER)


