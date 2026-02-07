from __future__ import annotations

from typing import Any

from app.agents.universal.core.enums import ToolEnum
from app.agents.universal.core.tools.base import McpTool, McpToolSpec, ToolExecutionError
from app.agents.universal.core.tools.thinking import ClaudeThinkingTool


class McpToolRegistry:
    """Minimal MCP tool gateway used by the universal agent graph."""

    def __init__(self, tools: list[McpTool] | None = None) -> None:
        resolved_tools = tools or [ClaudeThinkingTool()]
        self._tools: dict[ToolEnum, McpTool] = {tool.spec.name: tool for tool in resolved_tools}

    def list_tools(self) -> list[McpToolSpec]:
        return [tool.spec for tool in self._tools.values()]

    def execute(self, tool_name: ToolEnum | str, payload: dict[str, Any]) -> str:
        normalized_tool = self._normalize_tool_name(tool_name)
        tool = self._tools.get(normalized_tool)
        if tool is None:
            available = ", ".join(sorted(item.value for item in self._tools.keys()))
            raise ToolExecutionError(
                f"Tool '{normalized_tool.value}' is not registered. Available tools: {available}"
            )
        return tool.run(payload)

    @staticmethod
    def _normalize_tool_name(tool_name: ToolEnum | str) -> ToolEnum:
        if isinstance(tool_name, ToolEnum):
            return tool_name
        try:
            return ToolEnum(tool_name)
        except ValueError as exc:
            raise ToolExecutionError(f"Tool '{tool_name}' is not recognized by ToolEnum.") from exc
