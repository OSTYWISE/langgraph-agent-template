from __future__ import annotations

from app.agents.universal.core.models import TraceEvent, UniversalAgentState


def append_trace(state: UniversalAgentState, node: str, detail: str) -> list[TraceEvent]:
    trace = list(state.get("trace", []))
    trace.append({"node": node, "detail": detail})
    return trace
