from contextlib import asynccontextmanager
from fastapi import FastAPI
from collections.abc import AsyncGenerator
from .shared.loggs import configure_logging
from agents import set_tracing_disabled
from .agent.service import AgentService
from .api.routes import router
from .shared.config import configure


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    configure()
    app.state.agent_service = AgentService()
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(router)
