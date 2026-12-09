"""01 - Talk to an Ollama model directly (no agent yet).

Run: python examples/01_chat.py
"""

import asyncio

from beeai_framework.backend import SystemMessage, UserMessage
from beeai_framework.errors import FrameworkError

from common import get_llm


async def main() -> None:
    llm = get_llm()
    print(f"Using model: {llm.model_id}\n")

    messages = [
        SystemMessage("You are a concise teaching assistant."),
        UserMessage("Explain what an AI agent is in three sentences."),
    ]

    try:
        output = await llm.run(messages)
        print(output.get_text_content())
    except FrameworkError as err:
        print("Error:", err.explain())


if __name__ == "__main__":
    asyncio.run(main())
