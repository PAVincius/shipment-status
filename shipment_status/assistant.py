"""Turn a status result into a friendly reply with Claude."""

import json
import os

MODEL = os.environ.get("CLAUDE_MODEL", "claude-haiku-5-5")
PROMPT = "Rewrite this shipment status as one friendly sentence. Add no facts:\n"


def write_reply(result: dict) -> str:
    """Return Claude's wording, or the plain message when no API key is set."""
    if not os.environ.get("ANTHROPIC_API_KEY"):
        return result["message"]
    from anthropic import Anthropic

    response = Anthropic().messages.create(
        model=MODEL,
        max_tokens=200,
        messages=[{"role": "user", "content": PROMPT + json.dumps(result)}],
    )
    return response.content[0].text
