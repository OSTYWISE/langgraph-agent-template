from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol

from app.agents.universal.core.enums import ToolEnum


class ToolExecutionError(RuntimeError):
    """Raised when a tool cannot run for the provided payload."""


@dataclass(frozen=True)
class McpToolSpec:
    """MCP-style tool contract used by the orchestrator."""

    name: ToolEnum
    description: str
    input_schema: dict[str, Any]


class McpTool(Protocol):
    @property
    def spec(self) -> McpToolSpec: ...

    def run(self, payload: dict[str, Any]) -> str: ...
