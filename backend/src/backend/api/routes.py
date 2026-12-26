from typing import Annotated
from fastapi import APIRouter, Depends, Request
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
    ctx = get_context_tools(body.tools)
    result = await service.ask(body.prompt, ctx)
    return AskResponse(answer=result.final_output)
