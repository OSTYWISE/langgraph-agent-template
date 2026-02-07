from __future__ import annotations

from app.agents.universal.core.llm import ChatLlm, LlmError
from app.agents.universal.core.prompts import (
    ANALYST_SYSTEM_PROMPT,
    COMPOSER_SYSTEM_PROMPT,
    build_analyst_user_prompt,
    build_composer_user_prompt,
)
from app.agents.universal.core.sgr import SgrAnalystOutput, SgrComposerOutput


class AnalystSubagent:
    """Handles complex requests using structured output from the configured LLM."""

    def __init__(self, llm: ChatLlm) -> None:
        self._llm = llm

    def generate(self, user_message: str, tool_result: str | None) -> str:
        result = self._generate_with_llm(user_message, tool_result) or self._fallback_output(
            user_message, tool_result
        )

        response_lines = [result.concise_answer.strip()]
        if result.follow_up_question:
            response_lines.append(result.follow_up_question.strip())
        return "\n\n".join(line for line in response_lines if line)

    def _generate_with_llm(
        self,
        user_message: str,
        tool_result: str | None,
    ) -> SgrAnalystOutput | None:
        try:
            return self._llm.generate_structured(
                system_prompt=ANALYST_SYSTEM_PROMPT,
                user_prompt=build_analyst_user_prompt(user_message, tool_result),
                model_cls=SgrAnalystOutput,
            )
        except LlmError:
            return None

    @staticmethod
    def _fallback_output(user_message: str, tool_result: str | None) -> SgrAnalystOutput:
        intent = user_message.strip() or "Answer the user clearly and safely."
        note = f" Context note: {tool_result}" if tool_result else ""
        return SgrAnalystOutput(
            intent=intent,
            concise_answer=(f"Here is a structured answer to your request: {intent}.{note}"),
            reasoning_outline=[
                "Identify the user intent and constraints.",
                "Provide a clear, direct response and optional next step.",
            ],
            follow_up_question=None,
            react_note=tool_result,
        )


class ComposerSubagent:
    """Handles standard conversational requests using structured LLM output."""

    def __init__(self, llm: ChatLlm) -> None:
        self._llm = llm

    def generate(self, user_message: str, tool_result: str | None) -> str:
        result = self._generate_with_llm(user_message, tool_result) or self._fallback_output(
            user_message, tool_result
        )

        response_lines = [result.concise_answer.strip()]
        if result.follow_up_question:
            response_lines.append(result.follow_up_question.strip())
        return "\n\n".join(line for line in response_lines if line)

    def _generate_with_llm(
        self,
        user_message: str,
        tool_result: str | None,
    ) -> SgrComposerOutput | None:
        try:
            return self._llm.generate_structured(
                system_prompt=COMPOSER_SYSTEM_PROMPT,
                user_prompt=build_composer_user_prompt(user_message, tool_result),
                model_cls=SgrComposerOutput,
            )
        except LlmError:
            return None

    @staticmethod
    def _fallback_output(user_message: str, tool_result: str | None) -> SgrComposerOutput:
        message = user_message.strip() or "How can I help you today?"
        note = f" {tool_result}" if tool_result else ""
        return SgrComposerOutput(
            concise_answer=f"I can help with: {message}.{note}".strip(),
            follow_up_question=None,
            react_note=tool_result,
        )
