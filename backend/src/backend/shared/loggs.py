import logging


def configure_logging() -> None:
    logging.basicConfig(level=logging.DEBUG)
    logging.getLogger("LiteLLM").setLevel(logging.DEBUG)
