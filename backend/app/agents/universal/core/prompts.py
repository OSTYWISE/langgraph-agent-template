from __future__ import annotations

import json

from pydantic import BaseModel

from app.agents.universal.core.enums import OrchestratorAction, ToolEnum
from app.agents.universal.core.models import UniversalAgentState

ORCHESTRATOR_SYSTEM_PROMPT = """
You are the high-level orchestrator of a universal LLM chatbot.

Mission:
- Route every user message to exactly one next action.
- Keep behavior safe, predictable, and concise.
- Think in terms of schema-guided reasoning (cascade, routing, validation cycle).

Rules:
1. If the request is ambiguous or underspecified, ask a clarification question.
2. Use the thinking tool only when intermediate reasoning meaningfully improves quality.
3. Route complex, multi-step, or tradeoff-heavy requests to the analyst subagent.
4. Route standard conversational requests to the composer subagent.
5. Finalize only when a usable answer already exists or step budget is exhausted.

You must return strict JSON that matches the provided schema.
""".strip()

ANALYST_SYSTEM_PROMPT = """
You are the analyst subagent for a general-purpose chatbot.

Write responses for complex requests that benefit from structured reasoning.
Output must be practical and user-facing, not internal chain-of-thought.
Keep it concise and actionable.
""".strip()

COMPOSER_SYSTEM_PROMPT = """
You are the composer subagent for a general-purpose chatbot.

Write direct, friendly, concise responses for normal conversation tasks.
If a brief follow-up question would materially improve relevance, include one.
""".strip()


def build_structured_json_instruction(model_cls: type[BaseModel]) -> str:
    schema_payload = json.dumps(model_cls.model_json_schema(), ensure_ascii=True)
    return (
        "Return only JSON. Do not use markdown fences. "
        f"Your JSON must validate against this schema: {schema_payload}"
    )


def build_orchestrator_user_prompt(state: UniversalAgentState) -> str:
    message = state.get("user_message", "").strip()
    step_count = state.get("step_count", 0)
    max_steps = state.get("max_steps", 4)
    has_tool_result = state.get("tool_result") is not None
    has_subagent_output = state.get("subagent_output") is not None

    return (
        "Conversation state:\n"
        f"- user_message: {message!r}\n"
        f"- step_count: {step_count}\n"
        f"- max_steps: {max_steps}\n"
        f"- has_tool_result: {has_tool_result}\n"
        f"- has_subagent_output: {has_subagent_output}\n\n"
        "Allowed actions:\n"
        f"- {OrchestratorAction.ASK_USER.value}\n"
        f"- {OrchestratorAction.USE_TOOL.value} (tool_name must be {ToolEnum.THINK.value})\n"
        f"- {OrchestratorAction.SUBAGENT_ANALYST.value}\n"
        f"- {OrchestratorAction.SUBAGENT_COMPOSER.value}\n"
        f"- {OrchestratorAction.FINALIZE.value}\n"
    )


def build_analyst_user_prompt(user_message: str, tool_result: str | None) -> str:
    note = tool_result or "none"
    return (
        "User request:\n"
        f"{user_message.strip()}\n\n"
        f"Thinking-tool note: {note}\n"
        "Generate an answer suitable for a chatbot response."
    )


def build_composer_user_prompt(user_message: str, tool_result: str | None) -> str:
    note = tool_result or "none"
    return (
        "User request:\n"
        f"{user_message.strip()}\n\n"
        f"Thinking-tool note: {note}\n"
        "Generate a concise final response for the user."
    )
