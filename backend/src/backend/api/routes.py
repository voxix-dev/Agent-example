from typing import Annotated
from fastapi import APIRouter, Depends, Request
from api.schemas import AskRequest, AskResponse
from agent.service import AgentService

router = APIRouter()


def get_agent_service(request: Request) -> AgentService:
    return request.app.state.agent_service


@router.post("/ask")
async def ask(
    body: AskRequest,
    service: Annotated[AgentService, Depends(get_agent_service)],
) -> AskResponse:
    return AskResponse(answer=await service.ask(body))
