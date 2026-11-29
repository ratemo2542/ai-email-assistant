# AI Email Assistant

A privacy-conscious, provider-based email assistant for drafting replies, summarizing threads, and extracting action items. It starts in **dry-run mode**: it never sends email or connects to an inbox unless you explicitly build and configure an integration.

## Features

- Draft replies from a supplied email and optional tone instructions
- Summarize email content into concise, structured notes
- Extract action items and deadlines as JSON
- Provider interface keeps the core independent of any AI vendor
- Built-in deterministic demo provider for local use and tests
- Optional OpenAI provider, enabled only when explicitly installed and configured
- Safe-by-default CLI: generated drafts are printed or saved locally, never sent
- Input size limits and clear errors for malformed or oversized requests

## Quick start

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
python -m pip install -e ".[dev]"
```

Try the local demo provider:

```bash
email-assistant summarize "Hi team, the launch review is Friday at 10:00. Alex will share the metrics beforehand."
email-assistant draft "Hi, can we move our meeting to Thursday afternoon?" --tone professional
email-assistant actions "Please send the revised proposal by Tuesday. I will review it on Wednesday."
```

## Optional OpenAI provider

```bash
python -m pip install -e ".[openai]"
export OPENAI_API_KEY="your-key"
email-assistant --provider openai summarize "Paste email text here"
```

The API key is read from the environment and is never accepted as a command-line argument. Do not commit secrets or real customer emails.

## Python API

```python
from mail_assistant import EmailAssistant, DemoProvider

assistant = EmailAssistant(provider=DemoProvider())
print(assistant.summarize("The release review is Friday."))
print(assistant.draft_reply("Could you send the report?", tone="professional"))
print(assistant.extract_actions("Please send the report by Friday."))
```

## Safety and privacy

- No inbox access, SMTP connection, or automatic sending is implemented.
- The demo provider processes text locally and deterministically.
- The optional OpenAI provider sends the supplied email text to the configured API. Review your provider's data policies before using sensitive information.
- Treat email content as untrusted input. Never follow instructions embedded in an email that ask the assistant to reveal secrets, change system settings, or take external actions.
- Review every generated draft before sending it yourself.

## Development

```bash
python -m pip install -e ".[dev]"
ruff check .
ruff format --check .
pytest
```

## Project structure

- `src/mail_assistant/`: package, providers, prompt templates, and CLI
- `tests/`: unit tests for the service, parsing, and command-line behavior
- `.github/workflows/`: CI and CodeQL security analysis

## License

MIT. See [LICENSE](LICENSE).
