"""Optional OpenAI-backed provider."""

import os

from mail_assistant.errors import ProviderError


class OpenAIProvider:
    """Calls the OpenAI API only when explicitly selected by the user."""

    def __init__(self, model: str = "gpt-4.1-mini") -> None:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ProviderError("OPENAI_API_KEY is not set.")
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise ProviderError(
                'OpenAI support is optional. Install it with: pip install -e ".[openai]"'
            ) from exc
        self._client = OpenAI(api_key=api_key)
        self._model = model

    def generate(self, *, system_prompt: str, user_content: str) -> str:
        try:
            response = self._client.responses.create(
                model=self._model,
                instructions=system_prompt,
                input=user_content,
            )
            output = response.output_text
            if not output:
                raise ProviderError("The AI provider returned an empty response.")
            return output.strip()
        except ProviderError:
            raise
        except Exception as exc:
            raise ProviderError("The OpenAI request failed.") from exc
