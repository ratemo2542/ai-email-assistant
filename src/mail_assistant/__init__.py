"""Safe-by-default AI email assistant."""

from mail_assistant.assistant import EmailAssistant
from mail_assistant.providers.demo import DemoProvider

__all__ = ["EmailAssistant", "DemoProvider"]
__version__ = "0.1.0"
