"""Provider contract used by the assistant service."""

from typing import Protocol


class TextProvider(Protocol):
    """Minimal interface implemented by text-generation providers."""

    def generate(self, *, system_prompt: str, user_content: str) -> str:
        """Generate a response for the supplied content."""
