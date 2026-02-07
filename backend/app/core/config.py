from typing import Annotated, Literal

from pydantic import field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    app_name: str = "LangGraph Universal Agent API"
    app_version: str = "0.1.0"
    environment: str = "local"
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/langgraph_agent"
    cors_origins: Annotated[list[str], NoDecode] = ["http://localhost:3000"]
    universal_agent_max_steps: int = 4
    universal_agent_llm_provider: Literal["mock", "openai"] = "mock"
    universal_agent_llm_model: str = "gpt-4.1-mini"
    universal_agent_llm_temperature: float = 0.2
    openai_api_key: str | None = None

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, value: str | list[str]) -> list[str]:
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value

    @field_validator("universal_agent_max_steps")
    @classmethod
    def validate_max_steps(cls, value: int) -> int:
        if value < 2:
            raise ValueError("universal_agent_max_steps must be >= 2")
        return value

    @field_validator("universal_agent_llm_temperature")
    @classmethod
    def validate_temperature(cls, value: float) -> float:
        if value < 0 or value > 2:
            raise ValueError("universal_agent_llm_temperature must be between 0 and 2")
        return value


settings = Settings()
