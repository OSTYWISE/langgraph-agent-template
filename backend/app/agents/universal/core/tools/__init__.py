"""Tool contracts and implementations for universal-agent runtime."""

from app.agents.universal.core.tools.base import McpTool, McpToolSpec, ToolExecutionError
from app.agents.universal.core.tools.registry import McpToolRegistry
from app.agents.universal.core.tools.thinking import ClaudeThinkingTool

__all__ = ["ClaudeThinkingTool", "McpTool", "McpToolRegistry", "McpToolSpec", "ToolExecutionError"]
