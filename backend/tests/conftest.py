from __future__ import annotations

import pytest
from app.api.v1.agent import get_universal_agent_service
from app.core.config import settings


@pytest.fixture(autouse=True)
def force_mock_llm_for_tests() -> None:
    original_provider = settings.universal_agent_llm_provider
    original_model = settings.universal_agent_llm_model
    original_temperature = settings.universal_agent_llm_temperature
    original_api_key = settings.openai_api_key

    settings.universal_agent_llm_provider = "mock"
    settings.universal_agent_llm_model = "gpt-4.1-mini"
    settings.universal_agent_llm_temperature = 0.2
    settings.openai_api_key = None
    get_universal_agent_service.cache_clear()

    try:
        yield
    finally:
        settings.universal_agent_llm_provider = original_provider
        settings.universal_agent_llm_model = original_model
        settings.universal_agent_llm_temperature = original_temperature
        settings.openai_api_key = original_api_key
        get_universal_agent_service.cache_clear()
