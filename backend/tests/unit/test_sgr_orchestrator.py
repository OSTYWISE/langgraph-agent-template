from app.agents.universal.core.llm import MockChatLlm
from app.agents.universal.core.models import UniversalAgentState
from app.agents.universal.core.orchestrator import UniversalOrchestrator


def test_sgr_plan_routes_ambiguous_input_to_ask_user() -> None:
    orchestrator = UniversalOrchestrator(llm=MockChatLlm())
    state: UniversalAgentState = {
        "user_message": "hi",
        "step_count": 0,
        "max_steps": 4,
    }

    decision = orchestrator.decide(state)

    assert decision.sgr_plan is not None
    selected_action = decision.sgr_plan["selected_action"]
    assert isinstance(selected_action, dict)
    assert selected_action["route"] == "ask_user"


def test_sgr_plan_routes_reasoning_input_to_thinking_tool() -> None:
    orchestrator = UniversalOrchestrator(llm=MockChatLlm())
    state: UniversalAgentState = {
        "user_message": "Think through architecture tradeoffs for a universal agent",
        "step_count": 0,
        "max_steps": 4,
    }

    decision = orchestrator.decide(state)

    assert decision.sgr_plan is not None
    selected_action = decision.sgr_plan["selected_action"]
    assert isinstance(selected_action, dict)
    assert selected_action["route"] == "use_tool"
    assert selected_action["tool_name"] == "think"
