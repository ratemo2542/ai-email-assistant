"""Command-line interface."""

import argparse
import sys
from pathlib import Path

from mail_assistant.assistant import EmailAssistant
from mail_assistant.errors import EmailAssistantError
from mail_assistant.providers.demo import DemoProvider


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="email-assistant",
        description="Draft, summarize, and analyze email text. Never sends email.",
    )
    parser.add_argument("--provider", choices=("demo", "openai"), default="demo")
    subparsers = parser.add_subparsers(dest="command", required=True)
    for name, help_text in (
        ("summarize", "Summarize email text"),
        ("draft", "Draft a reply"),
        ("actions", "Extract action items"),
    ):
        command = subparsers.add_parser(name, help=help_text)
        command.add_argument("text", nargs="?", help="Email text; omit to read from stdin")
        command.add_argument("--file", type=Path, help="Read email text from a UTF-8 file")
        command.add_argument("--output", type=Path, help="Write the result to a local file")
        if name == "draft":
            command.add_argument(
                "--tone",
                choices=("professional", "friendly", "concise", "formal"),
                default="professional",
            )
    return parser


def _read_content(args: argparse.Namespace) -> str:
    if args.text is not None and args.file is not None:
        raise EmailAssistantError("Provide text or --file, not both.")
    if args.file is not None:
        return args.file.read_text(encoding="utf-8")
    if args.text is not None:
        return args.text
    return sys.stdin.read()


def main() -> int:
    parser = _parser()
    args = parser.parse_args()
    try:
        content = _read_content(args)
        if args.provider == "openai":
            from mail_assistant.providers.openai_provider import OpenAIProvider

            provider = OpenAIProvider()
        else:
            provider = DemoProvider()
        assistant = EmailAssistant(provider)
        if args.command == "summarize":
            result = assistant.summarize(content)
        elif args.command == "draft":
            result = assistant.draft_reply(content, tone=args.tone)
        else:
            result = assistant.extract_actions(content)
        if args.output:
            args.output.write_text(result + "\n", encoding="utf-8")
        else:
            print(result)
        return 0
    except (EmailAssistantError, OSError, UnicodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
