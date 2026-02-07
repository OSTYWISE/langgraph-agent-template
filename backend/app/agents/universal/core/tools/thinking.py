from __future__ import annotations

from typing import Any

from app.agents.universal.core.enums import ToolEnum
from app.agents.universal.core.tools.base import McpToolSpec, ToolExecutionError


class ClaudeThinkingTool:
    """Default thinking tool inspired by Claude's documented think-tool pattern."""

    _SPEC = McpToolSpec(
        name=ToolEnum.THINK,
        description=(
            "Use this tool to externalize intermediate reasoning before selecting an "
            "execution path. Input should be a short thought statement."
        ),
        input_schema={
            "type": "object",
            "properties": {
                "thought": {
                    "type": "string",
                    "description": "Short internal thought used to improve planning quality.",
                }
            },
            "required": ["thought"],
        },
    )

    @property
    def spec(self) -> McpToolSpec:
        return self._SPEC

    def run(self, payload: dict[str, Any]) -> str:
        thought = str(payload.get("thought", "")).strip()
        if not thought:
            raise ToolExecutionError("The think tool requires a non-empty 'thought' value.")
        return f"Thought captured: {thought}"
