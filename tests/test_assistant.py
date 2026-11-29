import pytest

from mail_assistant import DemoProvider, EmailAssistant
from mail_assistant.errors import InputValidationError


@pytest.fixture
def assistant():
    return EmailAssistant(DemoProvider())


def test_summarize_returns_content(assistant):
    result = assistant.summarize("First sentence. Second sentence. Third sentence.")
    assert result == "First sentence. Second sentence."


def test_draft_reply_uses_demo_provider(assistant):
    result = assistant.draft_reply("Can you send the report?")
    assert "Thank you" in result


def test_rejects_empty_content(assistant):
    with pytest.raises(InputValidationError):
        assistant.summarize("  ")


def test_rejects_oversized_content(assistant):
    with pytest.raises(InputValidationError):
        assistant.summarize("x" * 20_001)


def test_rejects_unknown_tone(assistant):
    with pytest.raises(InputValidationError):
        assistant.draft_reply("Hello", tone="aggressive")


def test_extracts_actions(assistant):
    result = assistant.extract_actions("Please send the proposal by Friday.")
    assert "proposal" in result
