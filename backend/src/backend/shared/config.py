from dotenv import load_dotenv
from agents import set_tracing_disabled
from .loggs import configure_logging
import sys


def configure() -> None:
    load_dotenv()
    try:
        configure_logging()
    except ValueError as error:
        sys.exit(str(error))
        # fail on invalid error, makes useless traceback, but pref that then moving this to main
    set_tracing_disabled(disabled=True)
