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

from common import get_llm


async def main() -> None:
    agent = RequirementAgent(
        llm=get_llm(),
        tools=[ThinkTool(), OpenMeteoTool()],
        requirements=[ConditionalRequirement(ThinkTool, force_at_step=1)],
        role="Travel Assistant",
        instructions="Help users plan outings. Use live weather data when it matters.",
        middlewares=[GlobalTrajectoryMiddleware(included=[Tool])],  # print each tool call
    )

    question = "Is this weekend good for a hike near Boulder, Colorado?"
    print(f"User: {question}\n")

    try:
        response = await agent.run(question)
        print("\nAgent:", response.last_message.text)
    except FrameworkError as err:
        print("Error:", err.explain())


if __name__ == "__main__":
    asyncio.run(main())
