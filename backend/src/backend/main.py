from contextlib import asynccontextmanager
from fastapi import FastAPI
from utils.logs import configure_logging


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    load_dotenv()
    configure_logging()
    app.state.agent_service = build_agent_service()
    yield


app = FastAPI(lifespan=lifespan)
