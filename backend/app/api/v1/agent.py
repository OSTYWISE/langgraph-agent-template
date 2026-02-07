from functools import lru_cache

from fastapi import APIRouter

from app.agents.universal.agents import UniversalAgentService
from app.core.config import settings
from app.schemas.agent import UniversalAgentRunRequest, UniversalAgentRunResponse

router = APIRouter(prefix="/agent")


@lru_cache(maxsize=1)
def get_universal_agent_service() -> UniversalAgentService:
    return UniversalAgentService(max_steps=settings.universal_agent_max_steps)


@router.post("/run", response_model=UniversalAgentRunResponse)
def run_universal_agent(payload: UniversalAgentRunRequest) -> UniversalAgentRunResponse:
    service = get_universal_agent_service()
    result = service.run(payload.message)

    return UniversalAgentRunResponse(
        response=result.response,
        route=result.route,
        needs_user_input=result.needs_user_input,
        used_tool=result.used_tool,
        used_subagent=result.used_subagent,
        trace=result.trace,
    )
