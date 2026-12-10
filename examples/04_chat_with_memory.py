"""04 - Interactive chat that remembers the conversation.

UnconstrainedMemory keeps every message, so follow-up questions work.
Type 'q' to quit.

Run: python examples/04_chat_with_memory.py
"""

import asyncio

from beeai_framework.agents.requirement import RequirementAgent
from beeai_framework.errors import FrameworkError
from beeai_framework.memory import UnconstrainedMemory
from beeai_framework.tools.weather import OpenMeteoTool

from common import get_llm, today_context


async def main() -> None:
    agent = RequirementAgent(
        llm=get_llm(),
        memory=UnconstrainedMemory(),
        tools=[OpenMeteoTool()],
        role="Friendly Assistant",
        instructions=["Keep answers short. Remember what the user told you earlier.", today_context()],
    )

    print("Chat with the agent (type 'q' to quit).")
    print("Try: 'My name is Ana and I live in Longmont.' then 'What's the weather where I live?'\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"q", "quit", "exit"}:
            break
        if not user_input:
            continue
        try:
            response = await agent.run(user_input, max_iterations=8)
            print("Agent:", response.last_message.text, "\n")
        except FrameworkError as err:
            print("Error:", err.explain(), "\n")


if __name__ == "__main__":
    asyncio.run(main())
