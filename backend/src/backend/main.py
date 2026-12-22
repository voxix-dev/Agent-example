from contextlib import asynccontextmanager
from fastapi import FastAPI
from collections.abc import AsyncGenerator
from dotenv import load_dotenv
from .shared.loggs import configure_logging
from agents import set_tracing_disabled
from .agent.service import AgentService
from .api.routes import router


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    load_dotenv()
    configure_logging()
    set_tracing_disabled(disabled=True)
    app.state.agent_service = AgentService()
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(router)
