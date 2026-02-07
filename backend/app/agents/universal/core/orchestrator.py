from __future__ import annotations

from app.agents.universal.core.enums import OrchestratorAction, ToolEnum
from app.agents.universal.core.llm import ChatLlm, LlmError
from app.agents.universal.core.models import OrchestratorDecision, UniversalAgentState
from app.agents.universal.core.prompts import (
    ORCHESTRATOR_SYSTEM_PROMPT,
    build_orchestrator_user_prompt,
)
from app.agents.universal.core.sgr import (
    SgrAnalystRoute,
    SgrAskUserRoute,
    SgrComposerRoute,
    SgrFinalizeRoute,
    SgrOrchestratorPlan,
    SgrOrchestratorPlanner,
    SgrToolRoute,
)


class UniversalOrchestrator:
    """ReAct-style orchestrator with LLM-first schema routing and deterministic fallback."""

    def __init__(self, llm: ChatLlm) -> None:
        self._llm = llm
        self._fallback_planner = SgrOrchestratorPlanner()

    def decide(self, state: UniversalAgentState) -> OrchestratorDecision:
        plan = self._plan_with_llm(state) or self._fallback_planner.build_plan(state)
        selected_action = plan.selected_action
        serialized_plan = plan.model_dump(mode="json")

        if isinstance(selected_action, SgrAskUserRoute):
            return OrchestratorDecision(
                action=OrchestratorAction.ASK_USER,
                reason=plan.reasoning_summary,
                clarification_question=selected_action.question,
                sgr_plan=serialized_plan,
            )

        if isinstance(selected_action, SgrToolRoute):
            return OrchestratorDecision(
                action=OrchestratorAction.USE_TOOL,
                reason=plan.reasoning_summary,
                tool_name=ToolEnum.THINK,
                tool_payload={"thought": selected_action.thought},
                sgr_plan=serialized_plan,
            )

        if isinstance(selected_action, SgrAnalystRoute):
            return OrchestratorDecision(
                action=OrchestratorAction.SUBAGENT_ANALYST,
                reason=plan.reasoning_summary,
                sgr_plan=serialized_plan,
            )

        if isinstance(selected_action, SgrComposerRoute):
            return OrchestratorDecision(
                action=OrchestratorAction.SUBAGENT_COMPOSER,
                reason=plan.reasoning_summary,
                sgr_plan=serialized_plan,
            )

        if isinstance(selected_action, SgrFinalizeRoute):
            return OrchestratorDecision(
                action=OrchestratorAction.FINALIZE,
                reason=selected_action.reason,
                sgr_plan=serialized_plan,
            )

        return OrchestratorDecision(
            action=OrchestratorAction.FINALIZE,
            reason="Unable to map SGR route. Returning safe fallback.",
            sgr_plan=serialized_plan,
        )

    def _plan_with_llm(self, state: UniversalAgentState) -> SgrOrchestratorPlan | None:
        try:
            return self._llm.generate_structured(
                system_prompt=ORCHESTRATOR_SYSTEM_PROMPT,
                user_prompt=build_orchestrator_user_prompt(state),
                model_cls=SgrOrchestratorPlan,
            )
        except LlmError:
            return None
