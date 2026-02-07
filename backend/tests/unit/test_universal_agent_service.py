from app.agents.universal.agents import UniversalAgentService


def test_universal_agent_asks_for_clarification_when_message_is_ambiguous() -> None:
    service = UniversalAgentService(max_steps=4)

    result = service.run("help")

    assert result.needs_user_input is True
    assert result.route == "ask_user"
    assert result.used_subagent is None


def test_universal_agent_uses_thinking_tool_before_subagent_when_reasoning_is_needed() -> None:
    service = UniversalAgentService(max_steps=4)

    result = service.run("Think through architecture for an MCP-ready agent template")

    assert result.needs_user_input is False
    assert result.route == "tool_then_subagent"
    assert result.used_tool == "think"
    assert result.used_subagent == "analyst"


def test_universal_agent_routes_to_composer_for_general_drafting() -> None:
    service = UniversalAgentService(max_steps=4)

    result = service.run("Write a short launch announcement for my new AI product")

    assert result.route == "subagent_composer"
    assert result.used_subagent == "composer"
