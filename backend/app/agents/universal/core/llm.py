from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Protocol, TypeVar

from pydantic import BaseModel, ValidationError

from app.agents.universal.core.prompts import build_structured_json_instruction

TModel = TypeVar("TModel", bound=BaseModel)


class LlmError(RuntimeError):
    """Raised when LLM invocation or response parsing fails."""


class ChatLlm(Protocol):
    def generate_text(self, system_prompt: str, user_prompt: str) -> str: ...

    def generate_structured(
        self,
        system_prompt: str,
        user_prompt: str,
        model_cls: type[TModel],
    ) -> TModel: ...


@dataclass(frozen=True)
class MockChatLlm:
    provider: str = "mock"

    def generate_text(self, system_prompt: str, user_prompt: str) -> str:
        del system_prompt
        trimmed = user_prompt.strip()
        return trimmed if trimmed else "I can help with that."

    def generate_structured(
        self,
        system_prompt: str,
        user_prompt: str,
        model_cls: type[TModel],
    ) -> TModel:
        del system_prompt, user_prompt, model_cls
        raise LlmError("Mock LLM does not support structured generation.")


class OpenAIChatLlm:
    provider = "openai"

    def __init__(self, model: str, temperature: float, api_key: str) -> None:
        if not api_key:
            raise LlmError("OPENAI_API_KEY is required when provider is 'openai'.")

        try:
            from openai import BadRequestError, OpenAI, OpenAIError
        except ImportError as exc:
            raise LlmError("openai package is not installed.") from exc

        self._model = model
        self._temperature = temperature
        self._client = OpenAI(api_key=api_key)
        self._bad_request_error_cls: type[Exception] = BadRequestError
        self._openai_error_cls: type[Exception] = OpenAIError

    def generate_text(self, system_prompt: str, user_prompt: str) -> str:
        try:
            response = self._create_response(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                include_temperature=True,
            )
        except Exception as exc:
            if isinstance(exc, self._bad_request_error_cls) and _is_unsupported_temperature_error(
                exc
            ):
                try:
                    response = self._create_response(
                        system_prompt=system_prompt,
                        user_prompt=user_prompt,
                        include_temperature=False,
                    )
                except Exception as retry_exc:
                    if isinstance(retry_exc, self._openai_error_cls):
                        raise LlmError(f"OpenAI request failed: {retry_exc}") from retry_exc
                    raise
            elif isinstance(exc, self._openai_error_cls):
                raise LlmError(f"OpenAI request failed: {exc}") from exc
            else:
                raise

        text = (response.output_text or "").strip()
        if not text:
            raise LlmError("LLM returned empty text output.")
        return text

    def _create_response(
        self,
        system_prompt: str,
        user_prompt: str,
        *,
        include_temperature: bool,
    ) -> Any:
        input_text = f"<system>\n{system_prompt}\n</system>\n\n<user>\n{user_prompt}\n</user>"
        if include_temperature:
            return self._client.responses.create(
                model=self._model,
                temperature=self._temperature,
                input=input_text,
            )

        return self._client.responses.create(
            model=self._model,
            input=input_text,
        )

    def generate_structured(
        self,
        system_prompt: str,
        user_prompt: str,
        model_cls: type[TModel],
    ) -> TModel:
        instruction = build_structured_json_instruction(model_cls)
        raw = self.generate_text(system_prompt, f"{user_prompt}\n\n{instruction}")
        json_payload = _extract_json_object(raw)

        try:
            return model_cls.model_validate_json(json_payload)
        except ValidationError as exc:
            raise LlmError(f"Structured response validation failed: {exc}") from exc


def _extract_json_object(raw: str) -> str:
    stripped = raw.strip()

    if stripped.startswith("{") and stripped.endswith("}"):
        return stripped

    start = stripped.find("{")
    end = stripped.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise LlmError("Unable to locate JSON object in LLM output.")

    candidate = stripped[start : end + 1]

    try:
        json.loads(candidate)
    except json.JSONDecodeError as exc:
        raise LlmError("Extracted JSON object is invalid.") from exc

    return candidate


def _is_unsupported_temperature_error(exc: Exception) -> bool:
    message = str(exc).lower()
    return "temperature" in message and "not supported" in message


def create_chat_llm(
    provider: str,
    model: str,
    temperature: float,
    openai_api_key: str | None,
) -> ChatLlm:
    normalized_provider = provider.strip().lower()

    if normalized_provider == "openai":
        try:
            return OpenAIChatLlm(
                model=model,
                temperature=temperature,
                api_key=openai_api_key or "",
            )
        except LlmError:
            return MockChatLlm()

    return MockChatLlm()
