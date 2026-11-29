"""Deterministic local provider for demos and tests."""

import re


class DemoProvider:
    """A no-network provider that demonstrates the package workflow."""

    def generate(self, *, system_prompt: str, user_content: str) -> str:
        task = system_prompt.lower()
        text = " ".join(user_content.split())
        if "summarize" in task:
            sentences = re.split(r"(?<=[.!?])\s+", text)
            return " ".join(sentences[:2])[:600]
        if "draft" in task:
            return (
                "Thank you for your message. I have reviewed the details and will follow up "
                "with the information requested.\n\nBest regards"
            )
        if "action" in task:
            matches = re.findall(
                r"[^.!?]*(?:\bby\s+\w+|\bplease\s+\w+|\bneed to\s+\w+)[^.!?]*[.!?]?",
                text,
                flags=re.IGNORECASE,
            )
            action_items = [f"- {item.strip()}" for item in matches if item.strip()]
            return "\n".join(action_items) or "- No clear action items detected."
        return text[:600]
