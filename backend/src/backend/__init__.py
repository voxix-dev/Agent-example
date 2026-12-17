import asyncio

from .main import app


def main() -> None:
    asyncio.run(app())
