from app.agents.universal.core.llm import MockChatLlm, create_chat_llm


def test_create_chat_llm_returns_mock_for_mock_provider() -> None:
    llm = create_chat_llm(
        provider="mock",
        model="gpt-4.1-mini",
        temperature=0.2,
        openai_api_key=None,
    )

    assert isinstance(llm, MockChatLlm)


def test_create_chat_llm_falls_back_to_mock_when_openai_key_missing() -> None:
    llm = create_chat_llm(
        provider="openai",
        model="gpt-4.1-mini",
        temperature=0.2,
        openai_api_key=None,
    )

    assert isinstance(llm, MockChatLlm)
