from pydantic import BaseModel, Field


class UniversalAgentRunRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)


class UniversalAgentTraceEvent(BaseModel):
    node: str
    detail: str


class UniversalAgentRunResponse(BaseModel):
    response: str
    route: str
    needs_user_input: bool
    used_tool: str | None = None
    used_subagent: str | None = None
    trace: list[UniversalAgentTraceEvent]
