"""02 - A RequirementAgent with built-in tools.

The ConditionalRequirement forces the agent to use ThinkTool on its first
step, a deterministic rule layered on top of LLM reasoning.

Run: python examples/02_agent_with_tools.py
"""

import asyncio

from beeai_framework.agents.requirement import RequirementAgent
from beeai_framework.agents.requirement.requirements.conditional import ConditionalRequirement
from beeai_framework.errors import FrameworkError
from beeai_framework.middleware.trajectory import GlobalTrajectoryMiddleware
from beeai_framework.tools import Tool
from beeai_framework.tools.think import ThinkTool
from beeai_framework.tools.weather import OpenMeteoTool

from common import get_llm, today_context


async def main() -> None:
    # Configure the agent with an LLM, the tools it can use, and a requirement
    # that makes it think before its first response.
    agent = RequirementAgent(
        llm=get_llm(),
        tools=[ThinkTool(), OpenMeteoTool()],
        requirements=[ConditionalRequirement(ThinkTool, force_at_step=1)],
        role="Travel Assistant",
        instructions=["Help users plan outings. Use live weather data when it matters.", today_context()],
        # Log tool calls so the example shows how the agent reaches its answer.
        middlewares=[GlobalTrajectoryMiddleware(included=[Tool])],
    )

    # This request requires both weather lookup and travel reasoning.
    question = "Is this weekend good for a hike near Boulder, Colorado?"
    print(f"User: {question}\n")

    try:
        # The agent may call ThinkTool and OpenMeteoTool before producing a result.
        response = await agent.run(question, max_iterations=8)
        print("\nAgent:", response.last_message.text)
    except FrameworkError as err:
        # BeeAI framework errors include a human-readable explanation.
        print("Error:", err.explain())


if __name__ == "__main__":
    asyncio.run(main())
