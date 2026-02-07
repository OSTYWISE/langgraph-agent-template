from __future__ import annotations

from dataclasses import dataclass
from typing import Any, TypedDict

from app.agents.universal.core.enums import OrchestratorAction, ToolEnum


class TraceEvent(TypedDict):
    node: str
    detail: str


class UniversalAgentState(TypedDict, total=False):
    user_message: str
    max_steps: int
    step_count: int
    orchestrator_action: OrchestratorAction
    orchestrator_reason: str
    orchestrator_plan: dict[str, Any]
    clarification_question: str
    tool_name: ToolEnum
    tool_payload: dict[str, Any]
    tool_result: str
    subagent_name: str
    subagent_output: str
    final_response: str
    needs_user_input: bool
    route: str
    trace: list[TraceEvent]


@dataclass(frozen=True)
class OrchestratorDecision:
    action: OrchestratorAction
    reason: str
    clarification_question: str | None = None
    tool_name: ToolEnum | None = None
    tool_payload: dict[str, str] | None = None
    sgr_plan: dict[str, Any] | None = None
