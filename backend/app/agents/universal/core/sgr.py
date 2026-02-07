from __future__ import annotations

import re
from typing import Annotated, Literal

from pydantic import BaseModel, Field

from app.agents.universal.core.models import UniversalAgentState


class SgrAskUserRoute(BaseModel):
    route: Literal["ask_user"]
    question: str = Field(min_length=10, max_length=240)


class SgrToolRoute(BaseModel):
    route: Literal["use_tool"]
    tool_name: Literal["think"]
    thought: str = Field(min_length=10, max_length=500)


class SgrAnalystRoute(BaseModel):
    route: Literal["subagent_analyst"]
    objective: str = Field(min_length=1, max_length=4000)


class SgrComposerRoute(BaseModel):
    route: Literal["subagent_composer"]
    objective: str = Field(min_length=1, max_length=4000)


class SgrFinalizeRoute(BaseModel):
    route: Literal["finalize"]
    reason: str = Field(min_length=5, max_length=240)


SgrRouteChoice = Annotated[
    SgrAskUserRoute | SgrToolRoute | SgrAnalystRoute | SgrComposerRoute | SgrFinalizeRoute,
    Field(discriminator="route"),
]


class SgrOrchestratorPlan(BaseModel):
    objective: str = Field(min_length=1, max_length=4000)
    cascade_checkpoints: list[str] = Field(min_length=3, max_length=3)
    constraints: list[str] = Field(min_length=2, max_length=6)
    validation_cycle: list[str] = Field(min_length=2, max_length=4)
    reasoning_summary: str = Field(min_length=10, max_length=500)
    selected_action: SgrRouteChoice


class SgrAnalystOutput(BaseModel):
    intent: str = Field(min_length=1, max_length=4000)
    concise_answer: str = Field(min_length=1, max_length=4000)
    reasoning_outline: list[str] = Field(min_length=2, max_length=4)
    follow_up_question: str | None = None
    react_note: str | None = None


class SgrComposerOutput(BaseModel):
    concise_answer: str = Field(min_length=1, max_length=4000)
    follow_up_question: str | None = None
    react_note: str | None = None


class SgrOrchestratorPlanner:
    """Deterministic fallback planner for routing when LLM output is unavailable."""

    _AMBIGUOUS_PATTERN = re.compile(r"^(help|hi|hello|start|go)$", re.IGNORECASE)

    def build_plan(self, state: UniversalAgentState) -> SgrOrchestratorPlan:
        message = state.get("user_message", "").strip()
        step_count = state.get("step_count", 0)
        max_steps = state.get("max_steps", 4)

        objective = message or "Clarify the user's objective before continuing."
        cascade_checkpoints = [
            "Read the user request and restate the objective.",
            "Evaluate available context and state constraints.",
            "Select exactly one next action.",
        ]
        constraints = [
            f"Do not exceed {max_steps} orchestration steps.",
            "Prefer concise and user-facing outputs.",
            "Ask for clarification when intent is ambiguous.",
        ]

        validation_cycle = [
            "Validate that selected action is safe and useful.",
            "Validate that selected action matches available state.",
        ]

        if state.get("tool_result") is None:
            validation_cycle.append("Consider whether thinking-tool improves response quality.")

        if not message or self._AMBIGUOUS_PATTERN.match(message):
            return SgrOrchestratorPlan(
                objective=objective,
                cascade_checkpoints=cascade_checkpoints,
                constraints=constraints,
                validation_cycle=validation_cycle,
                reasoning_summary="Message is too ambiguous to answer reliably.",
                selected_action=SgrAskUserRoute(
                    route="ask_user",
                    question=(
                        "What exact question should I answer, and what constraints should I apply?"
                    ),
                ),
            )

        if step_count >= max_steps - 1:
            return SgrOrchestratorPlan(
                objective=objective,
                cascade_checkpoints=cascade_checkpoints,
                constraints=constraints,
                validation_cycle=validation_cycle,
                reasoning_summary="Step budget is nearly exhausted; finalize now.",
                selected_action=SgrFinalizeRoute(
                    route="finalize",
                    reason="Step budget reached; return best available response.",
                ),
            )

        if state.get("subagent_output"):
            return SgrOrchestratorPlan(
                objective=objective,
                cascade_checkpoints=cascade_checkpoints,
                constraints=constraints,
                validation_cycle=validation_cycle,
                reasoning_summary="Subagent output exists and can be returned.",
                selected_action=SgrFinalizeRoute(
                    route="finalize",
                    reason="Subagent already produced a valid answer.",
                ),
            )

        if state.get("tool_result") is None and self._needs_thinking_tool(message):
            return SgrOrchestratorPlan(
                objective=objective,
                cascade_checkpoints=cascade_checkpoints,
                constraints=constraints,
                validation_cycle=validation_cycle,
                reasoning_summary="Thinking-tool should improve planning quality.",
                selected_action=SgrToolRoute(
                    route="use_tool",
                    tool_name="think",
                    thought=(
                        "Clarify user intent, constraints, and best response strategy for: "
                        f"{message}"
                    ),
                ),
            )

        if self._looks_complex(message):
            return SgrOrchestratorPlan(
                objective=objective,
                cascade_checkpoints=cascade_checkpoints,
                constraints=constraints,
                validation_cycle=validation_cycle,
                reasoning_summary="Complex request should be handled by analyst subagent.",
                selected_action=SgrAnalystRoute(route="subagent_analyst", objective=message),
            )

        return SgrOrchestratorPlan(
            objective=objective,
            cascade_checkpoints=cascade_checkpoints,
            constraints=constraints,
            validation_cycle=validation_cycle,
            reasoning_summary="Normal conversational request fits composer subagent.",
            selected_action=SgrComposerRoute(route="subagent_composer", objective=message),
        )

    @staticmethod
    def _needs_thinking_tool(message: str) -> bool:
        keywords = ("think", "reason", "analyze", "tradeoff", "strategy", "plan", "compare")
        normalized = message.lower()
        return any(keyword in normalized for keyword in keywords)

    @staticmethod
    def _looks_complex(message: str) -> bool:
        normalized = message.lower()
        complexity_keywords = (
            "step by step",
            "root cause",
            "tradeoff",
            "compare",
            "architecture",
            "debug",
            "investigate",
        )
        return len(normalized) > 180 or any(
            keyword in normalized for keyword in complexity_keywords
        )
