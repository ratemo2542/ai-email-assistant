"""Domain-specific exceptions."""


class EmailAssistantError(Exception):
    """Base exception for expected application errors."""


class InputValidationError(EmailAssistantError, ValueError):
    """Raised when supplied email content is invalid."""


class ProviderError(EmailAssistantError):
    """Raised when an AI provider cannot complete a request."""
