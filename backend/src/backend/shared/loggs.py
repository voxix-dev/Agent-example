import logging
import os


def configure_logging() -> None:
    LOG_LEVEL: int | None = getattr(logging, os.getenv("LOG_LEVEL", "INFO").strip().upper(), None)
    if LOG_LEVEL is None or not isinstance(LOG_LEVEL, int):
        raise ValueError(
            f"Invalid LOG_LEVEL={os.getenv('LOG_LEVEL', 'INFO')!r}. Expected DEBUG, INFO, WARNING, ERROR, or CRITICAL."
        )

    logging.basicConfig(level=LOG_LEVEL)
    logging.getLogger("LiteLLM").setLevel(LOG_LEVEL)


logger = logging.getLogger("backend")
