from __future__ import annotations

from typing import Any, cast

from langgraph.graph import END, START, StateGraph

from app.agents.universal.core.enums import NodeEnum, OrchestratorAction, ToolEnum
from app.agents.universal.core.llm import ChatLlm
from app.agents.universal.core.models import UniversalAgentState
from app.agents.universal.core.orchestrator import UniversalOrchestrator
from app.agents.universal.core.subagents import AnalystSubagent, ComposerSubagent
from app.agents.universal.core.tools.registry import McpToolRegistry
from app.agents.universal.core.utils.tracing import append_trace


class UniversalAgentGraph:
    """LangGraph implementation of a general-purpose universal LLM chatbot."""

    def __init__(self, max_steps: int, llm: ChatLlm) -> None:
        self._max_steps = max_steps
        self._orchestrator = UniversalOrchestrator(llm=llm)
        self._tool_registry = McpToolRegistry()
        self._analyst = AnalystSubagent(llm=llm)
        self._composer = ComposerSubagent(llm=llm)
        self._compiled = self._build_graph().compile()

    def invoke(self, user_message: str) -> UniversalAgentState:
        initial_state: UniversalAgentState = {
            "user_message": user_message,
            "max_steps": self._max_steps,
            "step_count": 0,
            "trace": [],
            "needs_user_input": False,
        }
        raw_state = cast(Any, self._compiled).invoke(cast(dict[str, Any], initial_state))
        return cast(UniversalAgentState, raw_state)

    def _build_graph(self) -> StateGraph[UniversalAgentState]:
        builder = StateGraph(UniversalAgentState)

        builder.add_node(NodeEnum.ORCHESTRATOR.value, self._orchestrator_node)
        builder.add_node(NodeEnum.TOOL.value, self._tool_node)
        builder.add_node(NodeEnum.SUBAGENT_ANALYST.value, self._analyst_node)
        builder.add_node(NodeEnum.SUBAGENT_COMPOSER.value, self._composer_node)
        builder.add_node(NodeEnum.ASK_USER.value, self._ask_user_node)
        builder.add_node(NodeEnum.FINALIZE.value, self._finalize_node)

        builder.add_edge(START, NodeEnum.ORCHESTRATOR.value)
        builder.add_conditional_edges(
            NodeEnum.ORCHESTRATOR.value,
            self._route_from_orchestrator,
            {
                NodeEnum.TOOL.value: NodeEnum.TOOL.value,
                NodeEnum.SUBAGENT_ANALYST.value: NodeEnum.SUBAGENT_ANALYST.value,
                NodeEnum.SUBAGENT_COMPOSER.value: NodeEnum.SUBAGENT_COMPOSER.value,
                NodeEnum.ASK_USER.value: NodeEnum.ASK_USER.value,
                NodeEnum.FINALIZE.value: NodeEnum.FINALIZE.value,
            },
        )
        builder.add_edge(NodeEnum.TOOL.value, NodeEnum.ORCHESTRATOR.value)
        builder.add_edge(NodeEnum.SUBAGENT_ANALYST.value, NodeEnum.FINALIZE.value)
        builder.add_edge(NodeEnum.SUBAGENT_COMPOSER.value, NodeEnum.FINALIZE.value)
        builder.add_edge(NodeEnum.ASK_USER.value, NodeEnum.FINALIZE.value)
        builder.add_edge(NodeEnum.FINALIZE.value, END)

        return builder

    def _orchestrator_node(self, state: UniversalAgentState) -> UniversalAgentState:
        decision = self._orchestrator.decide(state)
        action = decision.action

        sgr_route = "n/a"
        if decision.sgr_plan is not None:
            selected_action = decision.sgr_plan.get("selected_action")
            if isinstance(selected_action, dict):
                sgr_route = str(selected_action.get("route", "n/a"))

        detail = f"action={action.value}; reason={decision.reason}; sgr_route={sgr_route}"
        updated: UniversalAgentState = {
            "orchestrator_action": action,
            "orchestrator_reason": decision.reason,
            "step_count": state.get("step_count", 0) + 1,
            "trace": append_trace(state, NodeEnum.ORCHESTRATOR.value, detail),
        }

        if decision.sgr_plan is not None:
            updated["orchestrator_plan"] = decision.sgr_plan

        if decision.clarification_question:
            updated["clarification_question"] = decision.clarification_question
            updated["needs_user_input"] = True

        if decision.tool_name:
            updated["tool_name"] = decision.tool_name
        if decision.tool_payload is not None:
            updated["tool_payload"] = decision.tool_payload

        return updated

    def _route_from_orchestrator(self, state: UniversalAgentState) -> str:
        action = state.get("orchestrator_action", OrchestratorAction.FINALIZE)
        if isinstance(action, str):
            try:
                action = OrchestratorAction(action)
            except ValueError:
                return NodeEnum.FINALIZE.value

        route_map: dict[OrchestratorAction, str] = {
            OrchestratorAction.USE_TOOL: NodeEnum.TOOL.value,
            OrchestratorAction.SUBAGENT_ANALYST: NodeEnum.SUBAGENT_ANALYST.value,
            OrchestratorAction.SUBAGENT_COMPOSER: NodeEnum.SUBAGENT_COMPOSER.value,
            OrchestratorAction.ASK_USER: NodeEnum.ASK_USER.value,
            OrchestratorAction.FINALIZE: NodeEnum.FINALIZE.value,
        }
        return route_map.get(action, NodeEnum.FINALIZE.value)

    def _tool_node(self, state: UniversalAgentState) -> UniversalAgentState:
        tool_name = state.get("tool_name", ToolEnum.THINK)
        tool_payload = state.get("tool_payload", {})
        tool_result = self._tool_registry.execute(tool_name, tool_payload)
        detail = f"tool={ToolEnum(tool_name).value}; status=ok"
        return {
            "tool_result": tool_result,
            "trace": append_trace(state, NodeEnum.TOOL.value, detail),
        }

    def _analyst_node(self, state: UniversalAgentState) -> UniversalAgentState:
        output = self._analyst.generate(
            user_message=state.get("user_message", ""),
            tool_result=state.get("tool_result"),
        )
        return {
            "subagent_name": "analyst",
            "subagent_output": output,
            "trace": append_trace(
                state,
                NodeEnum.SUBAGENT_ANALYST.value,
                "generated complex-response output",
            ),
        }

    def _composer_node(self, state: UniversalAgentState) -> UniversalAgentState:
        output = self._composer.generate(
            user_message=state.get("user_message", ""),
            tool_result=state.get("tool_result"),
        )
        return {
            "subagent_name": "composer",
            "subagent_output": output,
            "trace": append_trace(
                state,
                NodeEnum.SUBAGENT_COMPOSER.value,
                "generated conversational-response output",
            ),
        }

    def _ask_user_node(self, state: UniversalAgentState) -> UniversalAgentState:
        question = state.get(
            "clarification_question",
            "Could you clarify what you want me to help with?",
        )
        return {
            "final_response": question,
            "route": NodeEnum.ASK_USER.value,
            "needs_user_input": True,
            "trace": append_trace(state, NodeEnum.ASK_USER.value, "requested clarification"),
        }

    def _finalize_node(self, state: UniversalAgentState) -> UniversalAgentState:
        needs_user_input = state.get("needs_user_input", False)

        if needs_user_input:
            response = state.get(
                "final_response",
                state.get("clarification_question", "Could you clarify your request?"),
            )
            route = NodeEnum.ASK_USER.value
        elif state.get("subagent_output"):
            response = state["subagent_output"]
            if state.get("tool_result"):
                route = "tool_then_subagent"
            else:
                route = f"subagent_{state.get('subagent_name', 'unknown')}"
        elif state.get("tool_result"):
            response = state["tool_result"]
            route = "tool_only"
        else:
            response = "I could not generate a response yet. Please try rephrasing your message."
            route = "fallback"

        return {
            "final_response": response,
            "route": route,
            "trace": append_trace(state, NodeEnum.FINALIZE.value, f"route={route}"),
        }
