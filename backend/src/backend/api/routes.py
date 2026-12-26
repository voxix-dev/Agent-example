from typing import Annotated
from fastapi import APIRouter, Depends, Request, HTTPException, status
from backend.shared.schemas import AskRequest, AskResponse
from backend.agent.service import AgentService
from backend.shared.schemas import RunContext
from backend.agent.tools import get_context_tools

router = APIRouter()


def get_agent_service(request: Request) -> AgentService:
    return request.app.state.agent_service


@router.post("/ask")
async def ask(
    body: AskRequest,
    service: Annotated[AgentService, Depends(get_agent_service)],
) -> AskResponse:
    try:
        ctx = get_context_tools(body.tools)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Invalid input")

    result = await service.ask(body.prompt, ctx)
    return AskResponse(answer=result.final_output)
