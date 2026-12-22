from typing import Annotated
from fastapi import APIRouter, Depends, Request
from backend.shared.schemas import AskRequest, AskResponse, TOOL_REGISTRY
from backend.agent.service import AgentService
from backend.shared.schemas import RunContext

router = APIRouter()


def get_agent_service(request: Request) -> AgentService:
    return request.app.state.agent_service


@router.post("/ask")
async def ask(
    body: AskRequest,
    service: Annotated[AgentService, Depends(get_agent_service)],
) -> AskResponse:
    ctx = RunContext.from_requested_tool_ids(body.tools)
    result = await service.ask(body.prompt, ctx)
    return AskResponse(answer=result.final_output )
