from __future__ import annotations

from dataclasses import dataclass

from app.agents.universal.core.graph import UniversalAgentGraph
from app.agents.universal.core.llm import ChatLlm, create_chat_llm
from app.agents.universal.core.models import TraceEvent
from app.core.config import settings


@dataclass(frozen=True)
class UniversalAgentResult:
    response: str
    route: str
    needs_user_input: bool
    used_tool: str | None
    used_subagent: str | None
    trace: list[TraceEvent]


class UniversalAgentService:
    """Application service for executing the universal LangGraph agent."""

    def __init__(self, max_steps: int = 4, llm: ChatLlm | None = None) -> None:
        resolved_llm = llm or create_chat_llm(
            provider=settings.universal_agent_llm_provider,
            model=settings.universal_agent_llm_model,
            temperature=settings.universal_agent_llm_temperature,
            openai_api_key=settings.openai_api_key,
        )
        self._graph = UniversalAgentGraph(max_steps=max_steps, llm=resolved_llm)

    def run(self, user_message: str) -> UniversalAgentResult:
        state = self._graph.invoke(user_message=user_message)
        response = state.get("final_response", "No response generated.")
        tool_name = state.get("tool_name")
        tool_value = tool_name.value if tool_name is not None else None

        return UniversalAgentResult(
            response=response,
            route=state.get("route", "unknown"),
            needs_user_input=state.get("needs_user_input", False),
            used_tool=tool_value if state.get("tool_result") is not None else None,
            used_subagent=state.get("subagent_name"),
            trace=state.get("trace", []),
        )
