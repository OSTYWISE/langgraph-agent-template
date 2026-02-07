from __future__ import annotations

from enum import StrEnum


class OrchestratorAction(StrEnum):
    ASK_USER = "ask_user"
    USE_TOOL = "use_tool"
    SUBAGENT_ANALYST = "subagent_analyst"
    SUBAGENT_COMPOSER = "subagent_composer"
    FINALIZE = "finalize"


class NodeEnum(StrEnum):
    ORCHESTRATOR = "orchestrator"
    TOOL = "tool"
    SUBAGENT_ANALYST = "subagent_analyst"
    SUBAGENT_COMPOSER = "subagent_composer"
    ASK_USER = "ask_user"
    FINALIZE = "finalize"


class ToolEnum(StrEnum):
    THINK = "think"
