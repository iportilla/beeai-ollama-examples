"""05 - Multi-agent system: a coordinator hands off to specialists.

Each specialist is a full agent; HandoffTool wraps it so the coordinator
can call it like any other tool.

Run: python examples/05_multi_agent_handoff.py
"""

import asyncio

from beeai_framework.agents.requirement import RequirementAgent
from beeai_framework.agents.requirement.requirements.conditional import ConditionalRequirement
from beeai_framework.errors import FrameworkError
from beeai_framework.middleware.trajectory import GlobalTrajectoryMiddleware
from beeai_framework.tools import Tool
from beeai_framework.tools.handoff import HandoffTool
from beeai_framework.tools.search.wikipedia import WikipediaTool
from beeai_framework.tools.think import ThinkTool
from beeai_framework.tools.weather import OpenMeteoTool

from common import get_llm, today_context


async def main() -> None:
    llm = get_llm()

    knowledge_agent = RequirementAgent(
        llm=llm,
        tools=[ThinkTool(), WikipediaTool()],
        requirements=[ConditionalRequirement(ThinkTool, force_at_step=1)],
        role="Knowledge Specialist",
        instructions="Answer general questions about the world using Wikipedia.",
    )

    weather_agent = RequirementAgent(
        llm=llm,
        tools=[OpenMeteoTool()],
        role="Weather Specialist",
        instructions=["Provide the weather forecast for a given destination.", today_context()],
    )

    coordinator = RequirementAgent(
        name="Coordinator",
        llm=llm,
        tools=[
            ThinkTool(),
            HandoffTool(
                knowledge_agent,
                name="KnowledgeLookup",
                description="Consult the Knowledge Specialist for general questions.",
            ),
            HandoffTool(
                weather_agent,
                name="WeatherLookup",
                description="Consult the Weather Specialist for forecasts.",
            ),
        ],
        requirements=[ConditionalRequirement(ThinkTool, force_at_step=1)],
        middlewares=[GlobalTrajectoryMiddleware(included=[Tool])],
    )

    question = (
        "I'm visiting Bucaramanga, Colombia next week. What weather should I expect, "
        "and what is one interesting fact about the city?"
    )
    print(f"User: {question}\n")

    try:
        response = await coordinator.run(question, expected_output="A helpful, clear answer.", max_iterations=12)
        print("\nAgent:", response.last_message.text)
    except FrameworkError as err:
        print("Error:", err.explain())


if __name__ == "__main__":
    asyncio.run(main())
